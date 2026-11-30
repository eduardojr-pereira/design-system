/**
 * Responsibility:
 * Validate contact submissions and authenticate requests
 * to the authorized mail service.
 *
 * Boundaries:
 * No personal data persistence, application logging,
 * mailbox access, public credentials or email delivery.
 */

const POLICY = Object.freeze({
  origin: 'https://eduardojr-pereira.github.io',
  hostname: 'eduardojr-pereira.github.io',
  action: 'contact',
  maxBodyBytes: 32768,
  limits: Object.freeze({
    name: 120,
    email: 254,
    subject: 160,
    message: 4000
  })
});

export default {
  async fetch(request, env) {
    const origin = request.headers.get('Origin');
    const url = new URL(request.url);

    try {
      if (url.pathname !== '/contact') {
        return respond(404, 'NOT_FOUND', origin);
      }

      if (origin !== POLICY.origin) {
        return respond(403, 'ORIGIN_NOT_ALLOWED');
      }

      if (request.method === 'OPTIONS') {
        return new Response(null, {
          status: 204,
          headers: responseHeaders(origin)
        });
      }

      if (request.method !== 'POST') {
        return respond(405, 'METHOD_NOT_ALLOWED', origin);
      }

      if (!configured(env)) {
        return respond(503, 'SERVICE_UNAVAILABLE', origin);
      }

      const ip = request.headers.get('CF-Connecting-IP');

      if (!ip) {
        return respond(403, 'INVALID_REQUEST', origin);
      }

      const rateKey = await sign(
        'rate-limit:v1:' + ip,
        env.CONTACT_SHARED_SECRET
      );

      const rate = await env.CONTACT_RATE_LIMITER.limit({
        key: rateKey
      });

      if (!rate.success) {
        return respond(429, 'RATE_LIMITED', origin);
      }

      const contentType =
        request.headers.get('Content-Type') || '';

      if (!/^application\/json(?:;|$)/i.test(contentType)) {
        return respond(415, 'INVALID_CONTENT_TYPE', origin);
      }

      let raw;
      try {
        raw = await readLimited(request);
      } catch (error) {
        if (error instanceof TypeError) {
          return respond(400, 'INVALID_REQUEST', origin);
        }
        throw error;
      }

      if (raw === null) {
        return respond(413, 'PAYLOAD_TOO_LARGE', origin);
      }

      let data;

      try {
        data = JSON.parse(raw);
      } catch (_) {
        return respond(400, 'INVALID_REQUEST', origin);
      }

      const contact = validateContact(data);

      if (!contact) {
        return respond(400, 'INVALID_PAYLOAD', origin);
      }

      const verification = await verifyTurnstile(
        data.token,
        env.TURNSTILE_SECRET_KEY
      );

      if (verification.error) {
        return respond(503, 'SERVICE_UNAVAILABLE', origin);
      }

      if (
        verification.success !== true ||
        verification.hostname !== POLICY.hostname ||
        verification.action !== POLICY.action
      ) {
        return respond(403, 'VERIFICATION_FAILED', origin);
      }

      const timestamp = Date.now();
      const nonce = randomHex(16);
      const payload = JSON.stringify(contact);

      const signedContent = [
        'v1',
        String(timestamp),
        nonce,
        payload
      ].join('\n');

      const signature = await sign(
        signedContent,
        env.CONTACT_SHARED_SECRET
      );

      const envelope = {
        version: 1,
        timestamp,
        nonce,
        payload,
        signature
      };

      const result = await forwardMessage(
        env.CONTACT_MAIL_ENDPOINT,
        envelope
      );

      if (
        result &&
        result.ok === true &&
        result.code === 'MESSAGE_ACCEPTED'
      ) {
        return respond(200, 'MESSAGE_ACCEPTED', origin);
      }

      if (
        result &&
        result.code === 'QUOTA_EXCEEDED'
      ) {
        return respond(429, 'QUOTA_EXCEEDED', origin);
      }

      if (
        result &&
        result.code === 'SERVICE_DISABLED'
      ) {
        return respond(503, 'SERVICE_DISABLED', origin);
      }

      return respond(503, 'SERVICE_UNAVAILABLE', origin);

    } catch (_) {
      return respond(503, 'SERVICE_UNAVAILABLE', origin);
    }
  }
};

function configured(env) {
  return Boolean(
    typeof env.TURNSTILE_SECRET_KEY === 'string' &&
    env.TURNSTILE_SECRET_KEY.trim() &&
    typeof env.CONTACT_RATE_LIMITER?.limit === 'function' &&
    /^[a-f0-9]{64}$/i.test(
      env.CONTACT_SHARED_SECRET || ''
    ) &&
    /^https:\/\/script\.google\.com\/macros\/s\/[A-Za-z0-9_-]+\/exec$/
      .test(env.CONTACT_MAIL_ENDPOINT || '')
  );
}

function responseHeaders(origin) {
  const headers = new Headers({
    'Content-Type': 'application/json; charset=utf-8',
    'Cache-Control': 'no-store',
    'X-Content-Type-Options': 'nosniff',
    'Referrer-Policy': 'no-referrer',
    'Content-Security-Policy': "default-src 'none'",
    'Vary': 'Origin'
  });

  if (origin === POLICY.origin) {
    headers.set('Access-Control-Allow-Origin', origin);
    headers.set('Access-Control-Allow-Methods', 'POST, OPTIONS');
    headers.set('Access-Control-Allow-Headers', 'Content-Type');
    headers.set('Access-Control-Max-Age', '600');
  }

  return headers;
}

function respond(status, code, origin) {
  return new Response(
    JSON.stringify({
      ok: status === 200 && code === 'MESSAGE_ACCEPTED',
      code
    }),
    {
      status,
      headers: responseHeaders(origin)
    }
  );
}

async function readLimited(request) {
  const declared = request.headers.get('Content-Length');

  if (
    declared !== null &&
    (
      !/^\d+$/.test(declared) ||
      Number(declared) > POLICY.maxBodyBytes
    )
  ) {
    return null;
  }

  if (!request.body) {
    return '';
  }

  const reader = request.body.getReader();
  const decoder = new TextDecoder('utf-8', {
    fatal: true
  });

  let total = 0;
  let text = '';

  while (true) {
    const part = await reader.read();

    if (part.done) {
      break;
    }

    total += part.value.byteLength;

    if (total > POLICY.maxBodyBytes) {
      await reader.cancel();
      return null;
    }

    text += decoder.decode(part.value, {
      stream: true
    });
  }

  return text + decoder.decode();
}

function validateContact(data) {
  if (
    !data ||
    typeof data !== 'object' ||
    Array.isArray(data)
  ) {
    return null;
  }

  const fields = ['name', 'email', 'subject', 'message'];

  if (
    Object.keys(data).length !== 5 ||
    !fields.every(
      field => Object.prototype.hasOwnProperty.call(data, field)
    ) ||
    !Object.prototype.hasOwnProperty.call(data, 'token')
  ) {
    return null;
  }

  if (
    typeof data.token !== 'string' ||
    data.token.length === 0 ||
    data.token.length > 2048
  ) {
    return null;
  }

  const contact = {};

  for (const field of fields) {
    if (
      typeof data[field] !== 'string' ||
      data[field].length > POLICY.limits[field]
    ) {
      return null;
    }

    const value = data[field].trim();

    if (!value) {
      return null;
    }

    if (field === 'message') {
      if (/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/.test(value)) {
        return null;
      }
    } else if (/[\x00-\x1F\x7F]/.test(value)) {
      return null;
    }

    contact[field] = value;
  }

  if (
    !/^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$/
      .test(contact.email)
  ) {
    return null;
  }

  return contact;
}

async function verifyTurnstile(token, secret) {
  const body = new URLSearchParams({
    secret: secret.trim(),
    response: token
  });

  let response;

  try {
    response = await fetch(
      'https://challenges.cloudflare.com/turnstile/v0/siteverify',
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded'
        },
        body: body.toString(),
        redirect: 'manual',
        signal: AbortSignal.timeout(10000)
      }
    );
  } catch (_) {
    return { error: true };
  }

  if (response.status >= 300 && response.status < 400) {
    return { error: true };
  }

  let result;

  try {
    result = await response.json();
  } catch (_) {
    return { error: true };
  }

  if (
    !result ||
    typeof result !== 'object' ||
    Array.isArray(result)
  ) {
    return { error: true };
  }

  if (result.success === false) {
    const errors = Array.isArray(result['error-codes'])
      ? result['error-codes']
      : [];

    if (
      errors.includes('invalid-input-secret') ||
      errors.includes('missing-input-secret')
    ) {
      return { error: true };
    }

    if (
      errors.includes('internal-error')
    ) {
      return { error: true };
    }

    if (
      errors.length > 0 &&
      errors.every(code =>
        code === 'invalid-input-response' ||
        code === 'timeout-or-duplicate' ||
        code === 'missing-input-response'
      )
    ) {
      return { success: false };
    }

    return { error: true };
  }

  if (!response.ok || result.success !== true) {
    return { error: true };
  }

  return result;
}

async function sign(content, secret) {
  const encoder = new TextEncoder();

  const key = await crypto.subtle.importKey(
    'raw',
    encoder.encode(secret),
    {
      name: 'HMAC',
      hash: 'SHA-256'
    },
    false,
    ['sign']
  );

  const bytes = await crypto.subtle.sign(
    'HMAC',
    key,
    encoder.encode(content)
  );

  return toHex(new Uint8Array(bytes));
}

function randomHex(size) {
  return toHex(
    crypto.getRandomValues(new Uint8Array(size))
  );
}

function toHex(bytes) {
  return Array.from(
    bytes,
    byte => byte.toString(16).padStart(2, '0')
  ).join('');
}

async function forwardMessage(endpoint, envelope) {
  let response = await fetch(endpoint, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(envelope),
    redirect: 'manual',
    signal: AbortSignal.timeout(20000)
  });

  // Apps Script ContentService returns a one-time redirect.
  // Follow only the expected Google response destination.
  if ([302, 303].includes(response.status)) {
    const location = response.headers.get('Location');

    if (!location) {
      return null;
    }

    const target = new URL(location);

    if (
      target.protocol !== 'https:' ||
      target.hostname !== 'script.googleusercontent.com' ||
      target.port ||
      target.username ||
      target.password
    ) {
      return null;
    }

    response = await fetch(target.toString(), {
      method: 'GET',
      redirect: 'manual',
      signal: AbortSignal.timeout(10000)
    });
  }

  if (!response.ok) {
    return null;
  }

  return await response.json();
}
