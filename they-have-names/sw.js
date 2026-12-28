/* They Have Names sem internet: a página vem da rede quando dá, e do cache quando não dá */
const CACHE = 'thn-v3';
const ARQ = ['./', 'en/', 'fonte.woff2', 'conquistas-1.png', 'arvore-1.png', 'icone.png', 'icone-192.png', 'icone-512.png', 'manifest.webmanifest', 'en/manifest.webmanifest'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ARQ)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k.startsWith('thn-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  const guarda = r => { if (r.ok) { const c = r.clone(); e.waitUntil(caches.open(CACHE).then(k => k.put(e.request, c))); } return r; };
  if (e.request.mode === 'navigate') {
    /* sem resposta em 4 segundos, abre a cópia guardada */
    const rede = fetch(e.request).then(guarda);
    const lento = new Promise(ok => setTimeout(ok, 4000)).then(() => caches.match(e.request, { ignoreSearch: true }));
    e.respondWith(Promise.race([rede, lento.then(r => r || rede)])
      .catch(() => caches.match(e.request, { ignoreSearch: true }))
      .then(r => r || caches.match(u.pathname.includes('/en') ? 'en/' : './')));
    rede.catch(() => {});
  } else {
    e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(guarda)));
  }
});
