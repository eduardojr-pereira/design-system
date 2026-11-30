// Responsibility: exercise contact service contracts with local synthetic mocks.
// Boundaries: no external network, real credentials, deployment or email.
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const {createHmac} = require('node:crypto');
const root = path.join(__dirname,'../services/contact');
const workerSource = fs.readFileSync(path.join(root,'cloudflare/worker.js'),'utf8');
const appSource = fs.readFileSync(path.join(root,'apps-script/Code.gs'),'utf8');
const secret = 'a'.repeat(64), origin = 'https://eduardojr-pereira.github.io';
const contact = {name:'Synthetic',email:'test@example.com',subject:'Test',message:'Synthetic only'};
const endpoint = 'https://script.google.com/macros/s/mock/exec';
function app({enabled=true,disableOnLock=false,quota=100}={}) {
  const props = new Map([['CONTACT_SHARED_SECRET',secret],['CONTACT_RECIPIENT','recipient@example.com'],['CONTACT_ENABLED',String(enabled)]]);
  const sent=[];
  const service={getProperty:k=>props.get(k)??null,getProperties:()=>Object.fromEntries(props),deleteProperty:k=>props.delete(k),setProperties:o=>Object.entries(o).forEach(([k,v])=>props.set(k,v))};
  const ctx=vm.createContext({PropertiesService:{getScriptProperties:()=>service},LockService:{getScriptLock:()=>({tryLock:()=>{if(disableOnLock)props.set('CONTACT_ENABLED','false');return true},releaseLock(){}})},Utilities:{Charset:{UTF_8:'UTF-8'},computeHmacSha256Signature:(v,k)=>Array.from(createHmac('sha256',k).update(v).digest()),formatDate:()=> '2026-11-30'},MailApp:{getRemainingDailyQuota:()=>quota,sendEmail:o=>sent.push(o)},ContentService:{MimeType:{JSON:'json'},createTextOutput:s=>({setMimeType:()=>s})}});
  vm.runInContext(appSource,ctx);
  return {sent,props,post:e=>JSON.parse(ctx.doPost({postData:{contents:JSON.stringify(e),type:'application/json'}}))};
}
function envelope(over={}) {const e={version:1,timestamp:Date.now(),nonce:'1'.repeat(32),payload:JSON.stringify(contact),...over};e.signature=createHmac('sha256',secret).update(['v1',String(e.timestamp),e.nonce,e.payload].join('\n')).digest('hex');return e}
async function worker({verification={success:true,hostname:'eduardojr-pereira.github.io',action:'contact'},rate=true,backend=app(),redirect=false}={}) {
 const calls=[];const fetchMock=async(url,opts)=>{calls.push({url,opts});if(url==='https://challenges.cloudflare.com/turnstile/v0/siteverify')return Response.json(verification);if(url===endpoint){const result=backend.post(JSON.parse(opts.body));if(redirect)return new Response(null,{status:302,headers:{Location:'https://example.com/blocked'}});return Response.json(result)}throw Error('Unexpected destination')};
 const ctx=vm.createContext({fetch:fetchMock,Request,Response,Headers,URL,URLSearchParams,TextDecoder,TextEncoder,AbortSignal,TypeError,crypto:globalThis.crypto});
 vm.runInContext(workerSource.replace('export default {','globalThis.handler = {'),ctx);
 const env={TURNSTILE_SECRET_KEY:'synthetic',CONTACT_SHARED_SECRET:secret,CONTACT_MAIL_ENDPOINT:endpoint,CONTACT_RATE_LIMITER:{limit:async()=>({success:rate})}};
 return {calls,backend,run:async({body=JSON.stringify({...contact,token:'synthetic'}),method='POST',requestOrigin=origin,url='/contact',headers={},override={}}={})=>{const r=await ctx.handler.fetch(new Request('https://worker.example'+url,{method,headers:{Origin:requestOrigin,'CF-Connecting-IP':'192.0.2.1','Content-Type':'application/json',...headers},...(method==='POST'?{body}: {})}),{...env,...override});return [r.status,r.status===204?null:(await r.json()).code]}};
}
test('worker routes and origin',async()=>{const w=await worker();assert.deepEqual(await w.run({url:'/'}),[404,'NOT_FOUND']);assert.deepEqual(await w.run({requestOrigin:'https://example.com'}),[403,'ORIGIN_NOT_ALLOWED']);assert.deepEqual(await w.run({method:'GET'}),[405,'METHOD_NOT_ALLOWED']);assert.deepEqual(await w.run({method:'OPTIONS'}),[204,null]);assert.equal(w.calls.length,0)});
test('worker configuration and rate',async()=>{const w=await worker({rate:false});assert.deepEqual(await w.run(),[429,'RATE_LIMITED']);assert.deepEqual(await w.run({override:{TURNSTILE_SECRET_KEY:' '}}),[503,'SERVICE_UNAVAILABLE']);assert.equal(w.calls.length,0)});
test('worker malformed input and UTF-8',async()=>{const w=await worker();for(const body of ['{',new Uint8Array([0xff])])assert.deepEqual(await w.run({body}),[400,'INVALID_REQUEST']);assert.deepEqual(await w.run({body:'x'.repeat(32769)}),[413,'PAYLOAD_TOO_LARGE']);assert.deepEqual(await w.run({body:'{}'}),[400,'INVALID_PAYLOAD']);assert.deepEqual(await w.run({headers:{'Content-Type':'text/plain'}}),[415,'INVALID_CONTENT_TYPE']);assert.equal(w.calls.length,0)});
test('Turnstile diagnostics not exposed',async()=>{for(const code of ['invalid-input-secret','internal-error','unknown']){const w=await worker({verification:{success:false,'error-codes':[code]}});assert.deepEqual(await w.run(),[503,'SERVICE_UNAVAILABLE']);assert.equal(w.calls.length,1)}});
test('Turnstile invalid token, host and action',async()=>{for(const verification of [{success:false,'error-codes':['invalid-input-response']},{success:true,hostname:'wrong.example',action:'contact'},{success:true,hostname:'eduardojr-pereira.github.io',action:'wrong'}]){const w=await worker({verification});assert.deepEqual(await w.run(),[403,'VERIFICATION_FAILED']);assert.equal(w.calls.length,1)}});
test('signed synthetic end-to-end and reply-to',async()=>{const w=await worker();assert.deepEqual(await w.run(),[200,'MESSAGE_ACCEPTED']);assert.equal(w.backend.sent.length,1);assert.equal(w.backend.sent[0].replyTo,contact.email);assert.equal(w.calls.length,2)});
test('unexpected redirect never followed',async()=>{const w=await worker({redirect:true});assert.deepEqual(await w.run(),[503,'SERVICE_UNAVAILABLE']);assert.equal(w.calls.length,2)});
test('disabled and disabled while acquiring lock',()=>{for(const opts of [{enabled:false},{disableOnLock:true}]){const a=app(opts);assert.equal(a.post(envelope()).code,'SERVICE_DISABLED');assert.equal(a.sent.length,0)}});
test('exact envelope and authentication',()=>{const a=app();assert.equal(a.post({...envelope(),extra:true}).code,'INVALID_REQUEST');assert.equal(a.post({...envelope(),signature:'0'.repeat(64)}).code,'UNAUTHORIZED');assert.equal(a.post(envelope({timestamp:Date.now()-121000})).code,'EXPIRED_REQUEST');assert.equal(a.post(envelope({payload:JSON.stringify({...contact,email:'invalid'})})).code,'INVALID_PAYLOAD');assert.equal(a.sent.length,0)});
test('replay and quota reservation',()=>{const a=app();const e=envelope();assert.equal(a.post(e).code,'MESSAGE_ACCEPTED');assert.equal(a.post(e).code,'DUPLICATE_REQUEST');assert.equal(a.sent.length,1);assert.equal(a.props.get('contact_quota_count'),'1');assert.equal(app({quota:0}).post(e).code,'QUOTA_EXCEEDED');a.props.set('contact_quota_count','80');assert.equal(a.post(envelope({nonce:'2'.repeat(32)})).code,'QUOTA_EXCEEDED')});
test('expired nonce cleanup and no contact fields stored',()=>{const a=app();a.props.set('contact_nonce_old','1');assert.equal(a.post(envelope()).code,'MESSAGE_ACCEPTED');assert.equal(a.props.has('contact_nonce_old'),false);assert.equal([...a.props.values()].includes(contact.message),false)});
test('field limits agree across services',()=>{for(const [k,n] of Object.entries({name:120,email:254,subject:160,message:4000})){const re=new RegExp('\\b'+k+': '+n+'\\b');assert.match(workerSource,re);assert.match(appSource,re)}});
