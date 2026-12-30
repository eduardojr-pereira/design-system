/*
 * Responsibility: Validate contact input, coordinate Turnstile and submit to the declared transport.
 * Boundaries: No credentials, persistence, logging, visual effects, mail delivery or simulated acceptance.
 */
(() => {
    'use strict';
    const key = name => 'content.landing.contact.' + name;
    const email = /^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$/;
    let loader;
    function loadTurnstile() {
        if (window.turnstile) return Promise.resolve(window.turnstile);
        if (loader) return loader;
        loader = new Promise((resolve, reject) => {
            const script = document.createElement('script');
            const timer = setTimeout(fail, 15000);
            function fail() { clearTimeout(timer); script.remove(); reject(new Error('Verification unavailable')); }
            script.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
            script.async = true;
            script.onload = () => {
                clearTimeout(timer);
                if (window.turnstile?.render) resolve(window.turnstile);
                else fail();
            };
            script.onerror = fail;
            document.head.append(script);
        }).catch(error => { loader = undefined; throw error; });
        return loader;
    }
    function init(form) {
        const inputs = [...form.querySelectorAll('[data-contact-field]')];
        const fields = form.querySelector('[data-landing-form-fields]');
        const status = form.querySelector('[data-landing-form-status]');
        const send = form.querySelector('[data-ui-send]');
        const challenge = form.querySelector('[data-contact-verification]');
        const {contactReady, contactOrigin, contactEndpoint, contactSiteKey} = form.dataset;
        let attempted = false, busy = false;
        const feedback = name => UI.i18n.bind(status, 'text', key(name));
        const state = (name, options) => UI.actions.setSendState(send, name, options);
        const enabled = () => contactReady === 'true' && location.origin === contactOrigin;
        function validate(input) {
            const value = input.value.trim(), field = input.dataset.contactField;
            const error = document.getElementById(input.id + '-error');
            const controls = field === 'message' ? /[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/ : /[\x00-\x1F\x7F]/;
            const reason = !value ? 'required' : input.value.length > input.maxLength ? 'length' :
                controls.test(value) ? 'characters' : field === 'email' && (input.validity.typeMismatch || !email.test(value)) ? 'invalid' : null;
            if (reason) UI.i18n.bind(error, 'text', key(reason)); else UI.i18n.clear(error);
            input.setAttribute('aria-invalid', String(Boolean(reason)));
            return !reason;
        }
        async function verify() {
            const api = await loadTurnstile();
            send.inert = true;
            challenge.hidden = false;
            feedback('verify');
            let widget, timer;
            try {
                return await new Promise((resolve, reject) => {
                    const fail = () => reject(new Error('Verification failed'));
                    timer = setTimeout(fail, 120000);
                    widget = api.render(challenge, {
                        sitekey: contactSiteKey, action: 'contact', size: challenge.clientWidth < 300 ? 'compact' : 'normal',
                        theme: UI.theme.current(), language: UI.i18n.current().toLowerCase(),
                        'response-field': false, retry: 'never',
                        callback: token => typeof token === 'string' && token ? resolve(token) : fail(),
                        'error-callback': fail, 'expired-callback': fail, 'timeout-callback': fail
                    });
                });
            } finally {
                clearTimeout(timer);
                try { if (widget !== undefined) api.remove(widget); }
                catch (_) { challenge.replaceChildren(); throw new Error('Verification cleanup failed'); }
                finally { challenge.hidden = true; send.inert = false; UI.i18n.clear(status); }
            }
        }
        form.addEventListener('submit', async event => {
            event.preventDefault();
            if (busy || send.dataset.state === 'success') return;
            attempted = true;
            UI.i18n.clear(status);
            const invalid = inputs.filter(input => !validate(input));
            if (invalid.length) { state('idle'); invalid[0].focus(); return; }
            if (!enabled()) { state('idle'); feedback(contactReady === 'true' ? 'unavailable' : 'valid'); return; }
            busy = true;
            const data = Object.fromEntries(inputs.map(input => [input.dataset.contactField, input.value.trim()]));
            inputs.forEach(input => { input.readOnly = true; });
            state('pending');
            let timeout;
            let failure = 'verificationFailed';
            try {
                const token = await verify();
                failure = 'transportFailed';
                const controller = new AbortController();
                timeout = setTimeout(() => controller.abort(), 45000);
                const response = await fetch(contactEndpoint, {
                    method: 'POST', headers: {'Content-Type':'application/json'},
                    body: JSON.stringify({...data, token}), credentials: 'omit',
                    cache: 'no-store', redirect: 'error', signal: controller.signal
                });
                if (response.status === 429) {
                    failure = 'rateLimited';
                    throw new Error('Not accepted');
                }
                const result = await response.json();
                if (response.status !== 200 || result?.ok !== true || result.code !== 'MESSAGE_ACCEPTED') {
                    if (response.status === 403 && result?.code === 'VERIFICATION_FAILED') failure = 'verificationFailed';
                    throw new Error('Not accepted');
                }
                form.reset(); attempted = false;
                inputs.forEach(input => { input.removeAttribute('aria-invalid'); UI.i18n.clear(document.getElementById(input.id+'-error')); });
                state('success', {confirmed: true});
                UI.i18n.bind(status, 'text', 'shared.send.feedback');
            } catch (_) {
                state('error');
                feedback(failure);
            } finally {
                clearTimeout(timeout);
                busy = false;
                inputs.forEach(input => { input.readOnly = false; });
            }
        });
        inputs.forEach(input => input.addEventListener('input', () => {
            if (busy) return;
            if (send.dataset.state !== 'idle') state('idle');
            if (attempted) validate(input);
            UI.i18n.clear(status);
        }));
        // Enable only after the submit cancellation handler is installed.
        fields.disabled = false;
    }
    document.querySelectorAll('[data-landing-form]').forEach(init);
})();
