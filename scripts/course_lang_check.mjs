/**
 * Swedish on the mission-school page must still be Swedish inside the course.
 * Run: node scripts/course_lang_check.mjs
 */
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const BASE = process.env.PTC_BASE || "http://127.0.0.1:8765";
const failures = [];

function check(name, ok, detail) {
  if (!ok) failures.push(name + (detail ? ": " + detail : ""));
  else console.log("ok", name);
}

const browser = await chromium.launch({
  executablePath: "/usr/bin/google-chrome",
  args: ["--no-sandbox"],
  headless: true,
});
const context = await browser.newContext({
  viewport: { width: 390, height: 844 },
  hasTouch: true,
  isMobile: true,
});
const page = await context.newPage();

await page.goto(BASE + "/sv/courses/missiology/", { waitUntil: "load" });
const start = page.locator('a.button[href*="semester"]');
const startHref = await start.getAttribute("href");
check("Swedish course link keeps lang", startHref && startHref.indexOf("lang=sv") !== -1, startHref);
await start.click();
await page.waitForURL("**/semester/**");
await page.locator(".lesson-lang-note").waitFor();
const note = await page.locator(".lesson-lang-note").innerText();
check("URL keeps Swedish", page.url().indexOf("lang=sv") !== -1, page.url());
check("note is Swedish", note.indexOf("Lektionerna på den här sidan är på engelska") !== -1, note);
check("back link is Swedish", note.indexOf("Tillbaka till kurssidan") !== -1, note);
check("language button stays Swedish", (await page.locator(".lang-current").innerText()) === "Svenska");
check("nav stays Swedish", (await page.locator('[data-chrome="courses"]').innerText()) === "Kurser");
const back = await page.locator(".lesson-lang-note a").getAttribute("href");
check("back link returns to the Swedish course page", back === "/sv/courses/missiology/", back);

await page.screenshot({ path: "/opt/cursor/artifacts/sv-course-phone.png", fullPage: false });

await context.clearCookies();
await page.goto(BASE + "/sv/start-a-mission-school/", { waitUntil: "load" });
const missionHref = await page.locator('a[href*="pcgmission.org"]').first().getAttribute("href");
check("mission link carries lang", missionHref && missionHref.indexOf("lang=sv") !== -1, missionHref);

await page.evaluate(() => localStorage.setItem("ptc-lang", "sv"));
await page.goto(BASE + "/courses/missiology/semester/", { waitUntil: "load" });
await page.locator(".lesson-lang-note").waitFor();
check("saved choice is read", page.url().indexOf("lang=sv") !== -1, page.url());

await browser.close();
if (failures.length) {
  console.error("FAILURES\n" + failures.join("\n"));
  process.exit(1);
}
console.log("course language checks passed");
