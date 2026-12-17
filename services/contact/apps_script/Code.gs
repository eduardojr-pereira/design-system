/**
 * Responsibility:
 * Authenticate and process contact requests from the authorized Worker.
 *
 * Boundaries:
 * No browser interaction, public credentials, personal data logging,
 * mailbox reading, attachments or message database.
 */

const CONTACT_POLICY = Object.freeze({
  maxRequestLength: 32768,
  maxAgeMs: 120000,
  maxDailyMessages: 80,
  limits: Object.freeze({
    name: 120,
    email: 254,
    subject: 160,
    message: 4000
  })
});

function doGet() {
  return respond_({
    ok: false,
    code: 'METHOD_NOT_ALLOWED'
  });
}

function doPost(e) {
  try {
    const raw = e && e.postData && e.postData.contents;

    if (
      typeof raw !== 'string' ||
      raw.length > CONTACT_POLICY.maxRequestLength
    ) {
      return fail_('INVALID_REQUEST');
    }

    if (!/^application\/json(?:;|$)/i.test(e.postData.type || '')) {
      return fail_('INVALID_CONTENT_TYPE');
    }

    let request;

    try {
      request = JSON.parse(raw);
    } catch (_) {
      return fail_('INVALID_REQUEST');
    }

    if (!validEnvelope_(request)) {
      return fail_('INVALID_REQUEST');
    }

    const props = PropertiesService.getScriptProperties();
    const secret = props.getProperty('CONTACT_SHARED_SECRET');
    const recipient = props.getProperty('CONTACT_RECIPIENT');

    if (
      !secret ||
      !/^[a-f0-9]{64}$/i.test(secret) ||
      !validEmail_(recipient)
    ) {
      return fail_('SERVICE_UNAVAILABLE');
    }

    const signedContent = [
      'v1',
      String(request.timestamp),
      request.nonce,
      request.payload
    ].join('\n');

    const expectedSignature = signature_(
      signedContent,
      secret
    );

    if (!equalSignature_(expectedSignature, request.signature)) {
      return fail_('UNAUTHORIZED');
    }

    if (
      Math.abs(Date.now() - request.timestamp) >
      CONTACT_POLICY.maxAgeMs
    ) {
      return fail_('EXPIRED_REQUEST');
    }

    let payload;

    try {
      payload = JSON.parse(request.payload);
    } catch (_) {
      return fail_('INVALID_PAYLOAD');
    }

    const contact = validateContact_(payload);

    if (!contact) {
      return fail_('INVALID_PAYLOAD');
    }

    // Keep delivery disabled until security tests are approved.
    if (props.getProperty('CONTACT_ENABLED') !== 'true') {
      return fail_('SERVICE_DISABLED');
    }

    const lock = LockService.getScriptLock();

    if (!lock.tryLock(3000)) {
      return fail_('SERVICE_BUSY');
    }

    try {
      if (props.getProperty('CONTACT_ENABLED') !== 'true') {
        return fail_('SERVICE_DISABLED');
      }

      const now = Date.now();

      if (
        Math.abs(now - request.timestamp) >
        CONTACT_POLICY.maxAgeMs
      ) {
        return fail_('EXPIRED_REQUEST');
      }

      const nonceKey = 'contact_nonce_' + request.nonce;

      if (props.getProperty(nonceKey) !== null) {
        return fail_('DUPLICATE_REQUEST');
      }

      // Remove expired replay-protection metadata on eligible requests.
      // Without subsequent requests, expired nonces remain until cleanup.
      const stored = props.getProperties();

      Object.keys(stored).forEach(function (key) {
        if (
          key.startsWith('contact_nonce_') &&
          Number(stored[key]) < now
        ) {
          props.deleteProperty(key);
        }
      });

      const day = Utilities.formatDate(
        new Date(now),
        'America/Sao_Paulo',
        'yyyy-MM-dd'
      );

      const savedDay = props.getProperty('contact_quota_day');

      let count = 0;

      if (savedDay === day) {
        const savedCount = props.getProperty('contact_quota_count');

        if (typeof savedCount !== 'string' || !/^(0|[1-9][0-9]*)$/.test(savedCount)) {
          return fail_('SERVICE_UNAVAILABLE');
        }

        count = Number(savedCount);
      }

      if (!Number.isSafeInteger(count) || count < 0) {
        return fail_('SERVICE_UNAVAILABLE');
      }

      if (
        count >= CONTACT_POLICY.maxDailyMessages ||
        MailApp.getRemainingDailyQuota() < 1
      ) {
        return fail_('QUOTA_EXCEEDED');
      }

      // Reserve nonce and quota before attempting delivery.
      // No personal data is persisted in script properties.
      const reservation = {
        contact_quota_day: day,
        contact_quota_count: String(count + 1)
      };

      reservation[nonceKey] = String(
        request.timestamp + CONTACT_POLICY.maxAgeMs
      );

      props.setProperties(reservation, false);

      const body = [
        'New portfolio contact message',
        '',
        'Name: ' + contact.name,
        'Email: ' + contact.email,
        'Subject: ' + contact.subject,
        '',
        'Message:',
        contact.message
      ].join('\n');

      MailApp.sendEmail({
        to: recipient,
        subject: '[EP Portfolio] ' + contact.subject,
        body: body,
        replyTo: contact.email,
        name: 'EP Portfolio Contact'
      });

      return respond_({
        ok: true,
        code: 'MESSAGE_ACCEPTED'
      });

    } finally {
      lock.releaseLock();
    }

  } catch (_) {
    // Never expose internal errors or personal data.
    return fail_('SERVICE_UNAVAILABLE');
  }
}

function validEnvelope_(request) {
  return Boolean(
    request &&
    typeof request === 'object' &&
    !Array.isArray(request) &&
    Object.keys(request).length === 5 &&
    ['version', 'timestamp', 'nonce', 'payload', 'signature'].every(function (key) {
      return Object.prototype.hasOwnProperty.call(request, key);
    }) &&
    request.version === 1 &&
    Number.isSafeInteger(request.timestamp) &&
    typeof request.nonce === 'string' &&
    /^[a-f0-9]{32}$/.test(request.nonce) &&
    typeof request.payload === 'string' &&
    request.payload.length <= 24000 &&
    typeof request.signature === 'string' &&
    /^[a-f0-9]{64}$/.test(request.signature)
  );
}

function validateContact_(payload) {
  if (
    !payload ||
    typeof payload !== 'object' ||
    Array.isArray(payload)
  ) {
    return null;
  }

  const fields = ['name', 'email', 'subject', 'message'];

  if (
    Object.keys(payload).length !== fields.length ||
    !fields.every(function (field) {
      return Object.prototype.hasOwnProperty.call(payload, field);
    })
  ) {
    return null;
  }

  const contact = {};

  for (const field of fields) {
    if (
      typeof payload[field] !== 'string' ||
      payload[field].length > CONTACT_POLICY.limits[field]
    ) {
      return null;
    }

    const value = payload[field].trim();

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

  if (!validEmail_(contact.email)) {
    return null;
  }

  return contact;
}

function validEmail_(value) {
  return (
    typeof value === 'string' &&
    value.length <= CONTACT_POLICY.limits.email &&
    /^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$/.test(value)
  );
}

function signature_(content, secret) {
  const bytes = Utilities.computeHmacSha256Signature(
    content,
    secret,
    Utilities.Charset.UTF_8
  );

  return bytes.map(function (byte) {
    return ('0' + (byte & 255).toString(16)).slice(-2);
  }).join('');
}

function equalSignature_(expected, received) {
  if (
    typeof received !== 'string' ||
    expected.length !== received.length
  ) {
    return false;
  }

  let difference = 0;

  for (let i = 0; i < expected.length; i++) {
    difference |=
      expected.charCodeAt(i) ^ received.charCodeAt(i);
  }

  return difference === 0;
}

function fail_(code) {
  return respond_({
    ok: false,
    code: code
  });
}

function respond_(data) {
  return ContentService
    .createTextOutput(JSON.stringify(data))
    .setMimeType(ContentService.MimeType.JSON);
}
