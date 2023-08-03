/* Минимальный SW — чтобы Chrome считал страницу installable вместе с manifest */
self.addEventListener('install', (event) => {
  event.waitUntil(caches.open('manifest-lab-v1').then((c) => c.addAll(['/', '/app.js', '/manifest.webmanifest'])));
});

self.addEventListener('fetch', (event) => {
  event.respondWith(fetch(event.request).catch(() => caches.match(event.request)));
});