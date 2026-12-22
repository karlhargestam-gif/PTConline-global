/* Offline cache for course pages in every language folder. Network first, then the saved copy. */
var CACHE = "ptc-step-courses-v2";
var PRECACHE = [
  "/assets/js/qrcode.js",
  "/assets/js/cert-marks.js",
  "/assets/js/step-engine.js",
  "/assets/js/step-player.js",
  "/assets/js/course-start.js",
  "/assets/js/verify.js",
  "/assets/css/tokens.css",
  "/assets/css/base.css",
  "/assets/css/step-player.css",
  "/assets/css/course.css",
  "/assets/css/fonts.css",
  "/assets/data/step-guide.json",
  "/assets/brand/guide.svg",
  "/assets/brand/pcg-icon-white.png",
  "/assets/brand/ptc-lockup.png"
];

function wanted(path) {
  return path.indexOf("/courses/") !== -1
    || path.indexOf("/minister-studies/") !== -1
    || path.indexOf("/assets/js/") === 0
    || path.indexOf("/assets/css/") === 0
    || path.indexOf("/assets/data/step-") === 0
    || path.indexOf("/assets/brand/") === 0
    || path.indexOf("/assets/fonts/") === 0
    || path.indexOf("/assets/syllabi/") === 0
    || path.indexOf("/assets/resources/") === 0
    || path.indexOf("/assets/subtitles/") === 0;
}

self.addEventListener("install", function (event) {
  event.waitUntil(caches.open(CACHE).then(function (cache) {
    return cache.addAll(PRECACHE);
  }));
  self.skipWaiting();
});

self.addEventListener("activate", function (event) {
  event.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (key) { return key !== CACHE; }).map(function (key) {
      return caches.delete(key);
    }));
  }).then(function () { return self.clients.claim(); }));
});

self.addEventListener("message", function (event) {
  var data = event.data || {};
  if (data.type !== "cache-urls" || !data.urls) return;
  event.waitUntil(caches.open(CACHE).then(function (cache) {
    return Promise.all(data.urls.map(function (url) {
      return fetch(url).then(function (response) {
        if (response && response.ok) return cache.put(url, response);
      }).catch(function () {});
    }));
  }));
});

self.addEventListener("fetch", function (event) {
  var url = new URL(event.request.url);
  if (url.origin !== self.location.origin || event.request.method !== "GET") return;
  if (!wanted(url.pathname)) return;
  event.respondWith(fetch(event.request).then(function (response) {
    if (response && response.ok) {
      var copy = response.clone();
      caches.open(CACHE).then(function (cache) { cache.put(event.request, copy); });
    }
    return response;
  }).catch(function () {
    return caches.match(event.request);
  }));
});
