var CACHE = "ptc-missiology-steps-v1";
var PRECACHE = [
  "/courses/missiology/semester/",
  "/assets/js/cert-marks.js",
  "/assets/js/step-engine.js",
  "/assets/js/step-player.js",
  "/assets/css/step-player.css",
  "/assets/data/step-courses/missiology.json",
  "/assets/data/step-guide.json",
  "/assets/brand/guide.svg"
];

self.addEventListener("install", function (event) {
  event.waitUntil(caches.open(CACHE).then(function (cache) {
    return cache.addAll(PRECACHE);
  }));
});

self.addEventListener("fetch", function (event) {
  var url = new URL(event.request.url);
  if (url.origin !== self.location.origin || event.request.method !== "GET") return;
  event.respondWith(fetch(event.request).then(function (response) {
    var copy = response.clone();
    caches.open(CACHE).then(function (cache) { cache.put(event.request, copy); });
    return response;
  }).catch(function () {
    return caches.match(event.request);
  }));
});
