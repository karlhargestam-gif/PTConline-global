/**
 * LMS UX regression guard.
 * Fails when course start, PDF reading, mobile player, US lock, or overflow regress.
 *
 * Run: node scripts/lms_ux_check.mjs
 * Optional: PTC_BASE=http://127.0.0.1:8765
 */
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { setTimeout as delay } from "node:timers/promises";

const require = createRequire(import.meta.url);
const { chromium } = require("playwright");

const ROOT = new URL("..", import.meta.url).pathname;
const BASE = process.env.PTC_BASE || "http://127.0.0.1:8765";
const failures = [];

function fail(name, detail) {
  failures.push(detail ? `${name}: ${detail}` : name);
  console.error("FAIL", name, detail || "");
}

function pass(name) {
  console.log("ok", name);
}

async function waitForServer(url, tries = 40) {
  for (let i = 0; i < tries; i += 1) {
    try {
      const res = await fetch(url);
      if (res.ok || res.status === 404) return;
    } catch (err) {}
    await delay(250);
  }
  throw new Error("static server did not start");
}

function startServer() {
  if (process.env.PTC_BASE) return null;
  const child = spawn("python3", ["-m", "http.server", "8765"], {
    cwd: ROOT,
    stdio: "ignore",
  });
  return child;
}

async function withPage(browser, viewport, fn, options = {}) {
  const context = await browser.newContext({
    viewport,
    hasTouch: viewport.width < 800,
    isMobile: viewport.width < 800,
    userAgent: options.userAgent,
  });
  if (options.cookies) await context.addCookies(options.cookies);
  const page = await context.newPage();
  const errors = [];
  page.on("pageerror", (err) => errors.push(String(err)));
  try {
    await fn(page, errors);
  } finally {
    await context.close();
  }
  return errors;
}

async function overflow(page) {
  return page.evaluate(() => ({
    scroll: document.documentElement.scrollWidth,
    inner: window.innerWidth,
  }));
}

async function startBox(page) {
  return page.evaluate(() => {
    const start = document.querySelector(".start-course, #step-start");
    if (!start) return null;
    const style = getComputedStyle(start);
    if (style.display === "none" || style.visibility === "hidden") return null;
    const rect = start.getBoundingClientRect();
    const shares = [...document.querySelectorAll("[data-share], [data-port='open']")]
      .filter((el) => {
        const s = getComputedStyle(el);
        return s.display !== "none" && s.visibility !== "hidden" && el.getClientRects().length;
      })
      .map((el) => el.getBoundingClientRect().top);
    return {
      top: rect.top,
      text: (start.textContent || "").trim(),
      shareAbove: shares.some((top) => top + 1 < rect.top),
    };
  });
}

const START_PATHS = [
  "/courses/missiology/",
  "/courses/missiology/semester/",
  "/courses/orality/",
  "/courses/acts/",
  "/courses/formation/",
  "/courses/mentoring/",
  "/courses/practicum/",
  "/courses/level2/",
];

const OVERFLOW_PATHS = START_PATHS.concat([
  "/minister-studies/exhorter/nearer-to-god/",
]);

function scanWrongCoreSize(dir, hits = []) {
  for (const name of readdirSync(dir)) {
    if (name === ".git" || name === "node_modules" || name === "design") continue;
    const path = join(dir, name);
    const stat = statSync(path);
    if (stat.isDirectory()) scanWrongCoreSize(path, hits);
    else if (/\.(html|json|js|css|txt|md)$/.test(name) && !path.endsWith("lms_ux_check.mjs")) {
      const text = readFileSync(path, "utf8");
      if (text.includes("8.7 MB")) hits.push(path);
    }
  }
  return hits;
}

const wrongSize = scanWrongCoreSize(ROOT);
if (wrongSize.length) fail("8.7 MB still published", wrongSize.slice(0, 8).join(", "));
else pass("Core size label is not 8.7 MB");

const server = startServer();
if (server) await waitForServer(BASE + "/");

const chromePath = existsSync("/usr/bin/google-chrome")
  ? "/usr/bin/google-chrome"
  : undefined;
const browser = await chromium.launch({
  executablePath: chromePath,
  args: ["--no-sandbox"],
  headless: true,
});

try {
  for (const viewport of [
    { width: 390, height: 844 },
    { width: 360, height: 800 },
    { width: 1440, height: 900 },
  ]) {
    await withPage(browser, viewport, async (page, errors) => {
      for (const path of OVERFLOW_PATHS) {
        await page.goto(BASE + path, { waitUntil: "load" });
        const size = await overflow(page);
        if (size.scroll > size.inner) {
          fail(`overflow ${path} @${viewport.width}`, `${size.scroll} > ${size.inner}`);
        } else {
          pass(`overflow ${path} @${viewport.width}`);
        }
      }
      if (errors.length) fail(`pageerror @${viewport.width}`, errors.join(" | "));
    });
  }

  await withPage(browser, { width: 390, height: 844 }, async (page) => {
    for (const path of START_PATHS) {
      await page.goto(BASE + path, { waitUntil: "networkidle" });
      await page.waitForTimeout(400);
      const box = await startBox(page);
      if (!box) fail(`start missing ${path}`);
      else if (box.top > 520) fail(`start below fold ${path}`, `y=${Math.round(box.top)}`);
      else if (box.shareAbove) fail(`share above start ${path}`);
      else pass(`start ${path} y=${Math.round(box.top)}`);
    }
  });

  await withPage(browser, { width: 1440, height: 900 }, async (page) => {
    for (const path of START_PATHS) {
      await page.goto(BASE + path, { waitUntil: "networkidle" });
      await page.waitForTimeout(300);
      const box = await startBox(page);
      if (!box) fail(`desktop start missing ${path}`);
      else if (box.top > 900) fail(`desktop start below fold ${path}`, `y=${Math.round(box.top)}`);
      else if (box.shareAbove) fail(`desktop share above start ${path}`);
      else pass(`desktop start ${path}`);
    }
  });

  await withPage(browser, { width: 390, height: 844 }, async (page) => {
    await page.goto(BASE + "/courses/missiology/", { waitUntil: "networkidle" });
    await page.locator("a.start-course").first().click();
    await page.waitForURL("**/courses/missiology/semester/**");
    await page.waitForSelector("#step-stage:not([hidden])", { timeout: 8000 });
    const stageHidden = await page.locator("#step-stage").evaluate((el) => el.hidden);
    const pane = await page.locator("#step-pane h2").innerText().catch(() => "");
    const landingVisible = await page.locator("#course-landing").isVisible().catch(() => false);
    if (stageHidden) fail("missiology start still on landing");
    else if (!pane.trim()) fail("missiology start did not open a step");
    else if (landingVisible) fail("double start screen still visible");
    else pass("missiology start opens a playable step");
  });

  await withPage(browser, { width: 390, height: 844 }, async (page) => {
    await page.addInitScript(() => {
      localStorage.setItem(
        "ptc-step-player-v1",
        JSON.stringify({
          courses: { missiology: { done: [0, 1, 2, 3, 4, 5], place: 6, answers: {}, quizzes: {} } },
        })
      );
    });
    await page.goto(BASE + "/courses/missiology/semester/#step-6", { waitUntil: "networkidle" });
    await page.waitForSelector("#step-pane .step-pdf-card, #step-pane .step-resource", { timeout: 8000 });
    const html = await page.locator("#step-pane").innerHTML();
    if (html.includes("8.7 MB")) fail("8.7 MB still present on missiology PDF step");
    const pdf = await page.evaluate(async () => {
      const pane = document.getElementById("step-pane");
      const hiddenFrames = [...pane.querySelectorAll("iframe[hidden]")].map((el) => el.getBoundingClientRect().height);
      const hiddenButtons = [...pane.querySelectorAll("button[hidden], .button[hidden]")].filter((el) => {
        const s = getComputedStyle(el);
        return s.display !== "none" && el.getClientRects().length && el.getBoundingClientRect().height > 0;
      });
      const res = await fetch("/assets/resources/the-core.pdf", { method: "HEAD" });
      return {
        hiddenFrames,
        hiddenButtons: hiddenButtons.length,
        pdfOk: res.ok,
        open: !!pane.querySelector('a[href*="the-core.pdf"]'),
        size: (pane.textContent || "").includes("2.1 MB"),
      };
    });
    if (pdf.hiddenFrames.some((h) => h > 0)) fail("hidden PDF iframe has height", pdf.hiddenFrames.join(","));
    if (pdf.hiddenButtons) fail("hidden button is visible");
    if (!pdf.pdfOk) fail("the-core.pdf missing");
    if (!pdf.open) fail("Open PDF link missing on Core step");
    else pass("missiology Core PDF step");
  });

  await withPage(browser, { width: 1440, height: 900 }, async (page) => {
    await page.addInitScript(() => {
      localStorage.setItem(
        "ptc-step-player-v1",
        JSON.stringify({
          courses: { missiology: { done: [0, 1, 2, 3, 4, 5], place: 6, answers: {}, quizzes: {} } },
        })
      );
    });
    await page.goto(BASE + "/courses/missiology/semester/#step-6", { waitUntil: "networkidle" });
    await page.waitForSelector("#step-pane .step-pdf-card, #step-pane .step-resource", { timeout: 8000 });
    const html = await page.locator("#step-pane").innerHTML();
    if (html.includes("8.7 MB")) fail("8.7 MB present on desktop PDF step");
    const pdfOk = await page.evaluate(async () => (await fetch("/assets/resources/the-core.pdf", { method: "HEAD" })).ok);
    if (!pdfOk) fail("the-core.pdf missing on desktop");
    const hidden = await page.evaluate(() =>
      [...document.querySelectorAll("#step-pane iframe[hidden]")].some((el) => el.getBoundingClientRect().height > 0)
    );
    const open = await page.locator('#step-pane a[href*="the-core.pdf"]').count();
    if (hidden) fail("desktop hidden iframe has height");
    else if (!open) fail("desktop Open PDF missing");
    else pass("desktop Core PDF step");
  });

  await withPage(browser, { width: 390, height: 844 }, async (page) => {
    await page.addInitScript(() => {
      localStorage.setItem(
        "ptc-step-player-v1",
        JSON.stringify({
          courses: { orality: { done: [0, 1, 2], place: 3, answers: {}, quizzes: {} } },
        })
      );
    });
    await page.goto(BASE + "/courses/orality/#step-3", { waitUntil: "networkidle" });
    await page.waitForSelector("#step-pane .step-pdf-card, #step-pane .step-resource", { timeout: 8000 });
    const html = await page.locator("#step-pane").innerHTML();
    if (html.includes("8.7 MB")) fail("8.7 MB present on orality PDF step");
    const hidden = await page.evaluate(() =>
      [...document.querySelectorAll("#step-pane iframe[hidden]")].some((el) => el.getBoundingClientRect().height > 0)
    );
    const open = await page.locator('#step-pane a[href*="the-core.pdf"]').count();
    if (hidden) fail("orality hidden iframe has height");
    else if (!open) fail("orality Open PDF missing");
    else pass("orality Core PDF step");
  });

  await withPage(browser, { width: 390, height: 844 }, async (page) => {
    await page.addInitScript(() => {
      localStorage.setItem(
        "ptc-step-player-v1",
        JSON.stringify({
          courses: {
            missiology: {
              done: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
              place: 13,
              answers: {},
              quizzes: {},
            },
          },
        })
      );
    });
    await page.goto(BASE + "/courses/missiology/semester/#step-13", { waitUntil: "networkidle" });
    await page.waitForSelector(".step-choice", { timeout: 8000 });
    const metrics = await page.evaluate(() => {
      const footer = document.querySelector(".step-footer");
      const choices = [...document.querySelectorAll(".step-choice")];
      const footerBox = footer.getBoundingClientRect();
      const overlap = choices.some((choice) => {
        const box = choice.getBoundingClientRect();
        return box.bottom > footerBox.top + 1 && box.top < footerBox.bottom - 1;
      });
      return { height: footerBox.height, overlap, choices: choices.length };
    });
    if (metrics.height > 130) fail("mobile footer too tall", String(Math.round(metrics.height)));
    if (metrics.overlap) fail("footer overlaps quiz choices");
    if (metrics.choices < 4) fail("quiz choices missing", String(metrics.choices));
    else pass(`quiz footer ${Math.round(metrics.height)}px`);
  });

  await withPage(browser, { width: 360, height: 800 }, async (page) => {
    await page.goto(BASE + "/courses/missiology/semester/#step-0", { waitUntil: "networkidle" });
    await page.waitForSelector("#step-stage:not([hidden])", { timeout: 8000 });
    const height = await page.locator(".step-footer").evaluate((el) => el.getBoundingClientRect().height);
    if (height > 130) fail("360 footer too tall", String(Math.round(height)));
    else pass(`360 footer ${Math.round(height)}px`);
  });

  await withPage(browser, { width: 390, height: 844 }, async (page) => {
    await page.goto(BASE + "/courses/missiology/semester/#step-0", { waitUntil: "networkidle" });
    await page.waitForSelector("#step-outline-toggle", { timeout: 8000 });
    await page.locator("#step-outline-toggle").click();
    await page.waitForTimeout(200);
    const closes = await page.evaluate(() =>
      [...document.querySelectorAll("button, a")].filter((el) => {
        const text = (el.textContent || "").trim().toLowerCase();
        if (!text.includes("close outline")) return false;
        const s = getComputedStyle(el);
        return s.display !== "none" && s.visibility !== "hidden" && el.getClientRects().length;
      }).length
    );
    if (closes > 1) fail("duplicate Close outline", String(closes));
    else pass("single Close outline");
  });

  await withPage(
    browser,
    { width: 390, height: 844 },
    async (page) => {
      await page.goto(BASE + "/minister-studies/exhorter/nearer-to-god/", { waitUntil: "networkidle" });
      await page.waitForTimeout(300);
      const locked = await page.evaluate(() => {
        const notice = [...document.querySelectorAll(".ms-us-gate")].find((el) =>
          (el.textContent || "").includes("In the United States, this course is taken on the Pentecostal Church of God site.")
        );
        const link = document.querySelector('.ms-us-gate a[href*="pcg.org"]');
        const noticeBox = notice ? notice.getBoundingClientRect() : null;
        const linkBox = link ? link.getBoundingClientRect() : null;
        const progress = document.querySelector(".course-landing .step-progress");
        const progressVisible = progress && getComputedStyle(progress).display !== "none" && progress.getClientRects().length;
        return {
          noticeTop: noticeBox ? noticeBox.top : 9999,
          linkTop: linkBox ? linkBox.top : 9999,
          noticeVisible: !!(notice && noticeBox && noticeBox.height > 0),
          linkVisible: !!(link && linkBox && linkBox.height > 0),
          progressVisible: !!progressVisible,
        };
      });
      if (!locked.noticeVisible || locked.noticeTop > 520) fail("US notice not above fold", JSON.stringify(locked));
      if (!locked.linkVisible || locked.linkTop > 520) fail("pcg.org CTA not above fold", JSON.stringify(locked));
      if (locked.progressVisible) fail("locked US page still shows progress");
      else pass("US lock notice and CTA");
    },
    { cookies: [{ name: "ptc_country", value: "US", url: BASE }] }
  );

  await withPage(
    browser,
    { width: 390, height: 844 },
    async (page) => {
      await page.goto(BASE + "/minister-studies/exhorter/nearer-to-god/?lang=nv", { waitUntil: "networkidle" });
      await page.waitForTimeout(400);
      const box = await startBox(page);
      if (!box) fail("Navajo US course did not unlock Start");
      else pass("Navajo US course unlocked");
    },
    { cookies: [{ name: "ptc_country", value: "US", url: BASE }] }
  );
} finally {
  await browser.close();
  if (server) server.kill("SIGTERM");
}

if (failures.length) {
  console.error("LMS UX check failed:\n" + failures.join("\n"));
  process.exit(1);
}
console.log("LMS UX check passed");
