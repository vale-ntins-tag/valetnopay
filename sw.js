// ValetNoPay service worker. bundle.py stamps the VERSION below with a hash
// of the published index.html on every build, so each release gets a fresh cache.
// Navigations are network-first: updates arrive normally online, and the
// cached app shell is only a fallback when the network fails. Visitor data
// lives in localStorage, which service worker updates never touch.
const VERSION = '3808536e6280';
const CACHE = 'valetnopay-' + VERSION;
const SHELL = './index.html';

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE).then((cache) => cache.addAll([SHELL])).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith('valetnopay-') && k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  if (req.mode === 'navigate') {
    const support = new URL('./support.html', self.registration.scope);
    // Keep the help page separate from the offline map; its language is chosen in the browser.
    const page = url.pathname === support.pathname ? support.href : SHELL;
    event.respondWith(
      fetch(req)
        .then((res) => {
          if (res.ok) {
            const copy = res.clone();
            caches.open(CACHE).then((cache) => cache.put(page, copy));
          }
          return res;
        })
        .catch(() => caches.match(page).then((hit) => hit || Response.error()))
    );
    return;
  }
  event.respondWith(caches.match(req).then((hit) => hit || fetch(req)));
});
