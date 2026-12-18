var CACHE = "ptc-ms-steps-v4";
var PRECACHE = [
  "/assets/js/cert-marks.js",
  "/assets/js/step-engine.js",
  "/assets/js/step-player.js",
  "/assets/css/step-player.css",
  "/assets/data/step-courses/nearer-to-god.json",
  "/assets/data/step-courses/missionary-development-path.json",
  "/assets/data/step-courses/forerunner-weeks-1-5.json",
  "/assets/data/step-courses/forerunner-weeks-6-9.json",
  "/assets/data/step-courses/forerunner-weeks-10-12.json",
  "/assets/data/step-courses/forerunner-book-reviews.json",
  "/assets/data/step-guide.json"
];

self.addEventListener("install", function (event) {
  event.waitUntil(caches.open(CACHE).then(function (cache) {
    return cache.addAll(PRECACHE);
  }));
});

self.addEventListener("fetch", function (event) {
  var url = new URL(event.request.url);
  if (url.origin !== self.location.origin || event.request.method !== "GET") return;
  if (url.pathname.indexOf("/minister-studies/") !== 0 && url.pathname.indexOf("/assets/") !== 0) return;
  event.respondWith(fetch(event.request).then(function (response) {
    var copy = response.clone();
    caches.open(CACHE).then(function (cache) { cache.put(event.request, copy); });
    return response;
  }).catch(function () {
    return caches.match(event.request);
  }));
});
