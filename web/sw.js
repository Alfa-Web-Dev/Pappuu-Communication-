/* App-shell cache. Only same-origin GET requests are handled; API calls (cross-origin) are never cached. */
var VERSION = 'pc-v1';
var SHELL = ['./', 'index.html', 'css/tokens.css', 'css/site.css', 'js/config.js', 'js/app.js', 'icons/icon.svg', 'manifest.webmanifest'];
self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(VERSION).then(function (c) { return c.addAll(SHELL); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k !== VERSION; }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.clients.claim(); }));
});
self.addEventListener('fetch', function (e) {
  var req = e.request, url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== self.location.origin) return;
  var fresh = /services\.json$/.test(url.pathname);
  e.respondWith(fresh
    ? fetch(req).then(function (r) { var cp = r.clone(); caches.open(VERSION).then(function (c) { c.put(req, cp); }); return r; }).catch(function () { return caches.match(req); })
    : caches.match(req).then(function (hit) { return hit || fetch(req); }));
});
