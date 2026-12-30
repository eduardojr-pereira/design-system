/* Responsibility: Exercise contact controller with deterministic DOM and transport doubles.
 * Boundaries: No external network, credentials, real CAPTCHA, mail or browser acceptance. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const code = fs.readFileSync(path.join(__dirname,'../scripts/contact.js'),'utf8');
function fixture({ready=true, origin='https://eduardojr-pereira.github.io', response={ok:true,code:'MESSAGE_ACCEPTED'}, http=200, verification=true, removalFails=false, transportFailure=null}={}) {
  let sent=0, rendered=0, removed=0, parsed=0;
  const names=['name','email','subject','message'];
  const inputs=names.map((name,i)=>({id:'landing-'+name,dataset:{contactField:name},value:['Test','test@example.com','Subject','Synthetic'][i],maxLength:[120,254,160,4000][i],validity:{},events:{},addEventListener(k,fn){this.events[k]=fn;},setAttribute(){},removeAttribute(){},focus(){this.focused=true;}}));
  const errors=Object.fromEntries(inputs.map(i=>[i.id+'-error',{}]));
  const fields={disabled:true}, status={}, send={dataset:{state:'idle'},inert:false}, challenge={hidden:true,replaceChildren(){this.cleared=true;}};
  const form={dataset:{contactReady:String(ready),contactOrigin:'https://eduardojr-pereira.github.io',contactEndpoint:'https://example.invalid/contact',contactSiteKey:'fixture'},querySelectorAll:()=>inputs,querySelector:s=>({'[data-landing-form-fields]':fields,'[data-landing-form-status]':status,'[data-ui-send]':send,'[data-contact-verification]':challenge}[s]),addEventListener(k,fn){this[k]=fn;},reset(){inputs.forEach(i=>i.value='');}};
  const UI={actions:{setSendState(n,s,o){if(s==='success')assert.equal(o.confirmed,true);n.dataset.state=s;}},i18n:{bind(n,t,k){n.text=k;},clear(n){n.text='';},current:()=> 'en'},theme:{current:()=> 'light'}};
  const window={turnstile:{render(n,o){rendered++;assert.equal(o.action,'contact');assert.equal(send.inert,true);assert.equal(challenge.hidden,false);assert.equal(send.dataset.state,'pending');queueMicrotask(()=>verification?o.callback('synthetic-token'):o['error-callback']());return 'widget';},remove(){removed++;if(removalFails)throw new Error('fixture removal failure');}}};
  const context={window,UI,location:{origin},document:{querySelectorAll:()=>[form],getElementById:id=>errors[id]},setTimeout,clearTimeout,AbortController,fetch:async(url,opts)=>{sent++;assert.equal(send.inert,false);assert.equal(challenge.hidden,true);assert.equal(send.dataset.state,'pending');assert.equal(opts.credentials,'omit');assert.equal(opts.redirect,'error');assert.equal(JSON.parse(opts.body).token,'synthetic-token');if(transportFailure==='network')throw new Error('fixture network failure');return {status:http,json:async()=>{parsed++;if(transportFailure==='json'||transportFailure==='empty')throw new SyntaxError(transportFailure==='empty'?'fixture empty body':'fixture invalid JSON');return response;}};}};
  vm.runInNewContext(code,context);
  assert.equal(fields.disabled,false);
  return {inputs,form,status,send,challenge,submit:()=>form.submit({preventDefault(){}}),calls:()=>({sent,rendered,removed}),parses:()=>parsed};
}
(async()=>{
  let f=fixture({ready:false});await f.submit();assert.equal(f.calls().sent,0);assert.match(f.status.text,/valid$/);
  f=fixture({origin:'http://localhost:8000'});await f.submit();assert.equal(f.calls().rendered,0);assert.match(f.status.text,/unavailable$/);
  f=fixture();f.inputs[1].value='invalid';await f.submit();assert.equal(f.inputs[1].focused,true);assert.equal(f.calls().sent,0);
  f=fixture({verification:false});await f.submit();assert.equal(f.send.dataset.state,'error');assert.equal(f.calls().sent,0);assert.equal(f.inputs[0].value,'Test');assert.equal(f.challenge.hidden,true);assert.equal(f.send.inert,false);
  f=fixture({http:503,response:{ok:false,code:'SERVICE_DISABLED'}});await f.submit();assert.equal(f.send.dataset.state,'error');assert.equal(f.inputs[0].value,'Test');assert.equal(f.calls().sent,1);assert.equal(f.inputs[0].readOnly,false);
  f=fixture({response:{ok:true,code:'WRONG'}});await f.submit();assert.equal(f.send.dataset.state,'error');assert.equal(f.inputs[0].value,'Test');
  f=fixture();await Promise.all([f.submit(),f.submit()]);assert.equal(f.calls().sent,1);assert.equal(f.send.dataset.state,'success');assert.equal(f.status.text,'shared.send.feedback');assert.equal(f.inputs[0].value,'');f.inputs[0].events.input();assert.equal(f.send.dataset.state,'idle');assert.equal(f.status.text,'');
  f=fixture({removalFails:true});await f.submit();assert.equal(f.challenge.hidden,true);assert.equal(f.challenge.cleared,true);assert.equal(f.send.inert,false);assert.equal(f.calls().sent,0);assert.match(f.status.text,/verificationFailed$/);assert.equal(f.inputs[0].readOnly,false);
  f=fixture({http:429,response:{ok:false,code:'RATE_LIMITED'}});await f.submit();assert.match(f.status.text,/rateLimited$/);assert.equal(f.inputs[0].value,'Test');
  f=fixture({http:403,response:{ok:false,code:'VERIFICATION_FAILED'}});await f.submit();assert.match(f.status.text,/verificationFailed$/);
  f=fixture({http:503,response:{ok:false,code:'SERVICE_UNAVAILABLE'}});await f.submit();assert.match(f.status.text,/transportFailed$/);
  // Malformed and absent JSON share the rejected parser path; distinguish with explicit fixtures.
  for(const [http,transportFailure,response,expected,parses] of [
    [429,null,{ok:false,code:'RATE_LIMITED'},'rateLimited',0],
    [429,'json',null,'rateLimited',0],
    [429,'empty',null,'rateLimited',0],
    [200,'network',null,'transportFailed',0],
    [200,'json',null,'transportFailed',1]
  ]) {
    f=fixture({http,transportFailure,response});const before=f.inputs.map(i=>i.value);
    await f.submit();assert.equal(f.send.dataset.state,'error');assert.match(f.status.text,new RegExp(expected+'$'));
    assert.deepEqual(f.inputs.map(i=>i.value),before);assert.ok(f.inputs.every(i=>i.readOnly===false));
    assert.equal(f.calls().sent,1);assert.equal(f.parses(),parses);
  }
  console.log('CONTACT_RUNTIME_MOCK_PASS: 16 scenarios');
})().catch(e=>{console.error(e);process.exitCode=1;});
