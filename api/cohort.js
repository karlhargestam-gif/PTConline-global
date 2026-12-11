/**
 * Cohort registration for a mission school.
 *
 * Uses the same Resend setup as api/apply.js (PTC_APPLY_EMAIL_API_KEY and
 * PTC_APPLY_EMAIL_FROM). PTC_APPLY_TEST_MODE, when 1/true/on/yes, sends only
 * to khargestam@pcg.org. Otherwise the notice goes to wm@pcg.org with
 * khargestam@pcg.org copied.
 *
 * There is no cohort database. The join code is an HMAC of the cohort
 * details (PTC_COHORT_SECRET, or PTC_APPLY_IP_SALT when that is unset).
 * The email to staff is the record. Without a From address and API key
 * this handler does not send.
 */

const crypto = require("crypto");

const COURSES = new Set([
  "missiology",
  "acts",
  "ethics",
  "formation",
  "level2",
  "mentoring",
  "orality",
  "practicum",
]);
const START = {
  missiology: "/courses/missiology/semester/",
  acts: "/courses/acts/",
  ethics: "/courses/ethics/",
  formation: "/courses/formation/",
  level2: "/courses/level2/",
  mentoring: "/courses/mentoring/",
  orality: "/courses/orality/",
  practicum: "/courses/practicum/",
};
const RATE_WINDOW_MS = 10 * 60 * 1000;
const RATE_MAX = 5;
const recent = new Map();
const OFFICE = ["wm@pcg.org"];
const COPY = ["khargestam@pcg.org"];

function clean(value, max) {
  if (typeof value !== "string") return "";
  return value.replace(/\s+/g, " ").trim().slice(0, max);
}

function validEmail(value) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value) && value.length <= 200;
}

function bareEmail(value) {
  const text = clean(typeof value === "string" ? value : "", 200);
  if (!text || /[<>,;\s]/.test(text) || !validEmail(text)) return "";
  return text;
}

function secret() {
  return clean(process.env.PTC_COHORT_SECRET, 200) || clean(process.env.PTC_APPLY_IP_SALT, 200);
}

function testMode() {
  const raw = process.env.PTC_APPLY_TEST_MODE;
  if (raw == null || String(raw).trim() === "") return false;
  return ["1", "true", "on", "yes"].includes(String(raw).trim().toLowerCase());
}

function mailReady() {
  return Boolean(process.env.PTC_APPLY_EMAIL_API_KEY && bareEmail(process.env.PTC_APPLY_EMAIL_FROM));
}

function b64url(value) {
  return Buffer.from(value).toString("base64url");
}

function sign(payload) {
  const key = secret();
  if (!key) return "";
  const body = b64url(JSON.stringify(payload));
  const sig = crypto.createHmac("sha256", key).update(body).digest("base64url");
  return `${body}.${sig}`;
}

function verify(token) {
  const key = secret();
  if (!key || typeof token !== "string") return null;
  const parts = token.split(".");
  if (parts.length !== 2 || !parts[0] || !parts[1]) return null;
  const expected = crypto.createHmac("sha256", key).update(parts[0]).digest("base64url");
  const left = Buffer.from(parts[1]);
  const right = Buffer.from(expected);
  if (left.length !== right.length || !crypto.timingSafeEqual(left, right)) return null;
  try {
    const payload = JSON.parse(Buffer.from(parts[0], "base64url").toString("utf8"));
    if (!payload || payload.v !== 1 || !COURSES.has(payload.course) || !payload.id || !payload.name) return null;
    return payload;
  } catch (err) {
    return null;
  }
}

function clientHash(req) {
  const forwarded = String((req.headers && (req.headers["x-forwarded-for"] || req.headers["x-real-ip"])) || "");
  const ip = forwarded.split(",")[0].trim() || "unknown";
  const salt = process.env.PTC_APPLY_IP_SALT || "ptc-cohort";
  return crypto.createHash("sha256").update(salt + "\n" + ip).digest("hex").slice(0, 16);
}

function rateLimited(hash) {
  const now = Date.now();
  const times = (recent.get(hash) || []).filter((time) => now - time <= RATE_WINDOW_MS);
  times.push(now);
  recent.set(hash, times);
  return times.length > RATE_MAX;
}

function prefix(lang) {
  if (lang === "es") return "/es";
  if (lang === "pt") return "/pt";
  return "";
}

function joinPath(lang, token) {
  return `${prefix(lang)}/start-a-mission-school/join/?c=${encodeURIComponent(token)}`;
}

function courseStart(lang, course) {
  const path = START[course] || START.missiology;
  if (course === "missiology" && lang !== "en") return `${path}?lang=${lang}`;
  return `${prefix(lang)}${path}`;
}

async function sendMail(subject, text, test) {
  const to = test ? COPY : OFFICE;
  const cc = test ? [] : COPY;
  const body = {
    from: bareEmail(process.env.PTC_APPLY_EMAIL_FROM),
    to,
    subject: subject.slice(0, 180),
    text,
  };
  if (cc.length) body.cc = cc;
  const response = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: {
      authorization: `Bearer ${process.env.PTC_APPLY_EMAIL_API_KEY}`,
      "content-type": "application/json",
    },
    body: JSON.stringify(body),
    signal: AbortSignal.timeout(8000),
  });
  if (!response.ok) {
    const detail = await response.text();
    console.error(JSON.stringify({ fn: "cohort", stage: "resend", status: response.status, error: detail.slice(0, 180) }));
    return false;
  }
  return true;
}

function readBody(req) {
  if (req.body && typeof req.body === "object" && !Buffer.isBuffer(req.body)) return Promise.resolve(req.body);
  return new Promise((resolve, reject) => {
    const chunks = [];
    req.on("data", (chunk) => chunks.push(chunk));
    req.on("end", () => {
      const text = Buffer.concat(chunks).toString("utf8");
      try {
        resolve(text ? JSON.parse(text) : {});
      } catch (err) {
        reject(err);
      }
    });
    req.on("error", reject);
  });
}

function createCohort(data) {
  if (clean(data.company, 200)) return { error: "spam" };
  const leader = clean(data.leader, 120);
  const email = clean(data.email, 200);
  const phone = clean(data.phone, 40);
  const church = clean(data.church, 200);
  const city = clean(data.city, 80);
  const country = clean(data.country, 80);
  const course = clean(data.course, 40);
  const name = clean(data.name, 120);
  const start = clean(data.start, 20);
  const size = Number(clean(String(data.size == null ? "" : data.size), 4));
  const lang = clean(data.lang, 5);
  const consent = data.consent === true || data.consent === "yes";
  if (!leader || !validEmail(email) || !church || !city || !country || !COURSES.has(course) || !name) {
    return { error: "invalid" };
  }
  if (!/^\d{4}-\d{2}-\d{2}$/.test(start) || !Number.isInteger(size) || size < 1 || size > 500 || !consent) {
    return { error: "invalid" };
  }
  const safeLang = lang === "es" || lang === "pt" ? lang : "en";
  const payload = {
    v: 1,
    id: crypto.randomBytes(6).toString("hex"),
    course,
    name,
    leader,
    church,
    city,
    country,
    start,
    size,
  };
  const token = sign(payload);
  if (!token) return { error: "unconfigured" };
  return { value: { ...payload, email, phone, lang: safeLang, token } };
}

function lines(record, kind, member) {
  const rows = [
    `Kind: ${kind}`,
    `Cohort: ${record.name}`,
    `Course: ${record.course}`,
    `Leader: ${record.leader}`,
    `Church: ${record.church}`,
    `City: ${record.city}`,
    `Country: ${record.country}`,
    `Start: ${record.start}`,
    `Expected size: ${record.size}`,
    `Leader email: ${record.email || ""}`,
    `Leader phone: ${record.phone || ""}`,
  ];
  if (member) {
    rows.push(`Member: ${member.name}`);
    rows.push(`Member email: ${member.email}`);
  }
  rows.push(`Join path: ${joinPath(record.lang || "en", record.token || "")}`);
  return rows.join("\n");
}

module.exports = async function handler(req, res) {
  if (req.method !== "POST") {
    res.statusCode = 405;
    res.setHeader("allow", "POST");
    res.end("Method not allowed");
    return;
  }
  let data;
  try {
    data = await readBody(req);
  } catch (err) {
    res.statusCode = 400;
    res.end(JSON.stringify({ ok: false, mode: "invalid" }));
    return;
  }
  if (rateLimited(clientHash(req))) {
    res.statusCode = 429;
    res.end(JSON.stringify({ ok: false, mode: "busy" }));
    return;
  }
  const action = clean(data.action, 20);
  const test = testMode();
  if (action === "create") {
    const created = createCohort(data);
    if (created.error) {
      res.statusCode = created.error === "spam" ? 400 : 400;
      res.setHeader("content-type", "application/json");
      res.end(JSON.stringify({ ok: false, mode: created.error }));
      return;
    }
    const record = created.value;
    const path = joinPath(record.lang, record.token);
    const text = lines(record, "New cohort", null);
    if (!mailReady()) {
      console.log(JSON.stringify({ fn: "cohort", mode: "dry-run", course: record.course, id: record.id }));
      res.setHeader("content-type", "application/json");
      res.end(JSON.stringify({ ok: true, mode: "dry-run", joinPath: path, code: record.id, courseStart: courseStart(record.lang, record.course) }));
      return;
    }
    const subject = `${test ? "[test] " : ""}PTC cohort: ${record.name}`;
    const sent = await sendMail(subject, text, test);
    res.setHeader("content-type", "application/json");
    if (!sent) {
      res.statusCode = 502;
      res.end(JSON.stringify({ ok: false, mode: "send-failed" }));
      return;
    }
    res.end(JSON.stringify({
      ok: true,
      mode: test ? "test" : "sent",
      joinPath: path,
      code: record.id,
      courseStart: courseStart(record.lang, record.course),
    }));
    return;
  }
  if (action === "join") {
    const token = typeof data.code === "string" ? data.code.trim() : "";
    const payload = verify(token);
    const memberName = clean(data.memberName, 120);
    const memberEmail = clean(data.memberEmail, 200);
    if (clean(data.company, 200)) {
      res.statusCode = 400;
      res.setHeader("content-type", "application/json");
      res.end(JSON.stringify({ ok: false, mode: "spam" }));
      return;
    }
    if (!payload || !memberName || !validEmail(memberEmail)) {
      res.statusCode = 400;
      res.setHeader("content-type", "application/json");
      res.end(JSON.stringify({ ok: false, mode: "invalid" }));
      return;
    }
    const lang = clean(data.lang, 5);
    const safeLang = lang === "es" || lang === "pt" ? lang : "en";
    const text = lines({ ...payload, token, lang: safeLang, email: "", phone: "" }, "Member join", { name: memberName, email: memberEmail });
    if (!mailReady()) {
      console.log(JSON.stringify({ fn: "cohort", mode: "dry-run", action: "join", id: payload.id }));
      res.setHeader("content-type", "application/json");
      res.end(JSON.stringify({
        ok: true,
        mode: "dry-run",
        cohortId: payload.id,
        cohortName: payload.name,
        course: payload.course,
        courseStart: courseStart(safeLang, payload.course),
      }));
      return;
    }
    const subject = `${test ? "[test] " : ""}PTC cohort join: ${payload.name}`;
    const sent = await sendMail(subject, text, test);
    res.setHeader("content-type", "application/json");
    if (!sent) {
      res.statusCode = 502;
      res.end(JSON.stringify({ ok: false, mode: "send-failed" }));
      return;
    }
    res.end(JSON.stringify({
      ok: true,
      mode: test ? "test" : "sent",
      cohortId: payload.id,
      cohortName: payload.name,
      course: payload.course,
      courseStart: courseStart(safeLang, payload.course),
    }));
    return;
  }
  res.statusCode = 400;
  res.setHeader("content-type", "application/json");
  res.end(JSON.stringify({ ok: false, mode: "invalid" }));
};
