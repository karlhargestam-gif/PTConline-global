/**
 * The header language menu must navigate when a language is tapped.
 * iPad Safari blurs the search field before the click; the menu used to close
 * and swallow that tap. Run: node scripts/lang_picker_check.mjs
 */
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const { chromium, webkit } = require("playwright");
const BASE = process.env.PTC_BASE || "http://127.0.0.1:8765";
const failures = [];

function check(name, ok, detail) {
  if (!ok) failures.push(name + (detail ? ": " + detail : ""));
  else console.log("ok", name);
}

async function openMenu(page) {
  await page.goto(BASE + "/", { waitUntil: "load" });
  await page.locator(".lang-picker-button").tap();
  await page.locator(".lang-menu:not([hidden])").waitFor();
}

async function tapCase(browser, label) {
  const context = await browser.newContext({
    viewport: { width: 1024, height: 768 },
    hasTouch: true,
    isMobile: true,
    userAgent:
      "Mozilla/5.0 (iPad; CPU OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1",
  });
  const page = await context.newPage();
  await openMenu(page);
  const active = await page.evaluate(() => document.activeElement && document.activeElement.className);
  check(label + " does not focus search on open", !String(active).includes("lang-search"), String(active));
  const href = await page.locator('.lang-menu a[hreflang="fr"]').getAttribute("href");
  check(label + " French item is a link", href === "/fr/", href);
  await page.locator('.lang-menu a[hreflang="fr"]').tap();
  await page.waitForURL("**/fr/**");
  check(label + " tap opens French", page.url().includes("/fr/"), page.url());

  await page.goto(BASE + "/", { waitUntil: "load" });
  await page.locator(".lang-picker-button").tap();
  await page.locator(".lang-search").tap();
  await page.locator(".lang-search").fill("port");
  const visible = await page.locator(".lang-menu li:not([hidden]) a").allTextContents();
  check(label + " search keeps Portuguese", visible.some((text) => text.includes("Português")), visible.join("|"));
  await page.locator('.lang-menu a[hreflang="pt"]').tap();
  await page.waitForURL("**/pt/**");
  check(label + " filtered tap opens Portuguese", page.url().includes("/pt/"), page.url());

  await page.goto(BASE + "/", { waitUntil: "load" });
  await page.locator(".lang-picker-button").tap();
  await page.locator(".lang-search").tap();
  await page.locator(".lang-search").fill("espa");
  await page.locator(".lang-search").press("Enter");
  await page.waitForURL("**/es/**");
  check(label + " Enter opens Spanish", page.url().includes("/es/"), page.url());
  await context.close();
}

const webkitBrowser = await webkit.launch({ headless: true });
await tapCase(webkitBrowser, "webkit iPad");
await webkitBrowser.close();

const chrome = await chromium.launch({
  executablePath: "/usr/bin/google-chrome",
  args: ["--no-sandbox"],
  headless: true,
});
await tapCase(chrome, "chromium touch");
await chrome.close();

if (failures.length) {
  console.error("FAILURES\n" + failures.join("\n"));
  process.exit(1);
}
console.log("lang picker checks passed");
