/* 별지도 PWA 서비스 워커
 * mobile/ 범위 안의 파일만 캐시합니다. (루트의 astro_data.js와 CDN은 네트워크 사용)
 * index.html은 네트워크 우선, 나머지는 캐시 우선으로 두어 업데이트가 막히지 않게 합니다.
 */
const CACHE = 'starmap-mobile-v12';

const ASSETS = [
    './',
    './index.html',
    './manifest.json',
    './assets/andromeda.jpg',
    './assets/triangulum.jpg',
    './assets/lmc.jpg',
    './assets/smc.jpg',
    './icons/icon-192.png',
    './icons/icon-512.png',
    './icons/apple-touch-icon-180.png'
];

self.addEventListener('install', (event) => {
    event.waitUntil(
        caches.open(CACHE)
            .then((cache) => cache.addAll(ASSETS).catch(() => undefined))
            .then(() => self.skipWaiting())
    );
});

self.addEventListener('activate', (event) => {
    event.waitUntil(
        caches.keys()
            .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
            .then(() => self.clients.claim())
    );
});

self.addEventListener('fetch', (event) => {
    const req = event.request;
    if (req.method !== 'GET') return;

    const url = new URL(req.url);
    if (url.origin !== self.location.origin) return; // three.js CDN 등은 그대로

    if (req.mode === 'navigate') {
        event.respondWith(
            fetch(req)
                .then((res) => {
                    const copy = res.clone();
                    caches.open(CACHE).then((c) => c.put(req, copy));
                    return res;
                })
                .catch(() => caches.match('./index.html'))
        );
        return;
    }

    event.respondWith(
        caches.match(req).then((hit) => hit || fetch(req).then((res) => {
            if (res.ok) {
                const copy = res.clone();
                caches.open(CACHE).then((c) => c.put(req, copy));
            }
            return res;
        }))
    );
});
