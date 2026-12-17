/* Offline cache for step-course pages. Network first, then the saved copy. */
var CACHE = "ptc-step-courses-v1";
var PRECACHE = [
  "/assets/js/cert-marks.js",
  "/assets/js/step-engine.js",
  "/assets/js/step-player.js",
  "/assets/js/course-start.js",
  "/assets/css/step-player.css",
  "/assets/css/course.css",
  "/assets/data/step-guide.json",
  "/assets/data/step-courses/acts.json",
  "/assets/data/step-courses/formation.json",
  "/assets/data/step-courses/orality.json",
  "/assets/data/step-courses/missiology.json",
  "/assets/brand/guide.svg",
  "/courses/acts/",
  "/courses/formation/",
  "/courses/orality/",
  "/courses/missiology/semester/"
];

function wanted(path) {
  return path.indexOf("/courses/") !== -1
    || path.indexOf("/assets/js/step-") === 0
    || path === "/assets/js/course-start.js"
    || path === "/assets/js/cert-marks.js"
    || path === "/assets/css/step-player.css"
    || path === "/assets/css/course.css"
    || path.indexOf("/assets/data/step-") === 0
    || path === "/assets/brand/guide.svg"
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
  event.waitUntil(self.clients.claim());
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
