// Static assets: cache-first. data.json and index.html: network-first, cache fallback when offline.
const CACHE = "jpyswap-v11";
const ASSETS = ["./", "index.html", "data.json", "manifest.webmanifest",
  "icons/apple-touch-icon.png", "icons/icon-192.png", "icons/icon-512.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== location.origin) return;
  const fresh = e.request.mode === "navigate" || url.pathname.endsWith("/data.json") || url.pathname.endsWith("/index.html");
  if (fresh) {
    e.respondWith(fetch(e.request, { cache: "no-store" }).then(r => {
      if (r.ok) { const copy = r.clone(); const key = url.pathname.endsWith("/data.json") ? "data.json" : "index.html";
        caches.open(CACHE).then(c => c.put(key, copy)); }
      return r;
    }).catch(() => caches.match(url.pathname.endsWith("/data.json") ? "data.json" : "index.html")));
  } else {
    e.respondWith(caches.match(e.request).then(c => c || fetch(e.request)));
  }
});
