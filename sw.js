/**
 * PWA Service Worker - Thư viện Game Mầm Non & Tiểu Học
 * Tự động lưu Cache offline 100% cho 120 Games + Assets
 */

const CACHE_NAME = 'mam-non-games-v1';

// Danh sách các tài nguyên tĩnh cơ bản cần Pre-cache khi vừa cài đặt PWA
const PRECACHE_ASSETS = [
  './',
  './index.html',
  './manifest.json',
  './game_tranh_xa_bo_song.html',
  './games/index.html',
  './games/README.md',
  './games/01_an_toan/index.html',
  './games/02_moi_truong/index.html',
  './games/03_suc_khoe/index.html',
  './games/04_ky_nang_song/index.html',
  './games/05_toan_vui/index.html',
  './games/06_tieng_viet/index.html',
  'https://fonts.googleapis.com/css2?family=Nunito:wght@700;800;900&display=swap'
];

// 1. Cài đặt Service Worker & Pre-cache tài nguyên
self.addEventListener('install', (event) => {
  console.log('[ServiceWorker] Installing & Pre-caching Core Assets...');
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      return cache.addAll(PRECACHE_ASSETS).catch((err) => {
        console.warn('[ServiceWorker] Some assets failed to precache:', err);
      });
    }).then(() => self.skipWaiting())
  );
});

// 2. Kích hoạt & Dọn dẹp cache cũ
self.addEventListener('activate', (event) => {
  console.log('[ServiceWorker] Activated!');
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames.map((cache) => {
          if (cache !== CACHE_NAME) {
            console.log('[ServiceWorker] Removing old cache:', cache);
            return caches.delete(cache);
          }
        })
      );
    }).then(() => self.clients.claim())
  );
});

// 3. Xử lý yêu cầu Fetch (Stale-While-Revalidate + Dynamic Cache for 120 Games)
self.addEventListener('fetch', (event) => {
  // Chỉ xử lý các yêu cầu GET HTTP/HTTPS
  if (event.request.method !== 'GET' || !event.request.url.startsWith('http')) return;

  event.respondWith(
    caches.match(event.request).then((cachedResponse) => {
      // Gọi mạng song song để cập nhật cache ngầm (Stale-While-Revalidate)
      const fetchPromise = fetch(event.request).then((networkResponse) => {
        if (networkResponse && networkResponse.status === 200) {
          const responseToCache = networkResponse.clone();
          caches.open(CACHE_NAME).then((cache) => {
            cache.put(event.request, responseToCache);
          });
        }
        return networkResponse;
      }).catch((err) => {
        console.log('[ServiceWorker] Network offline, fallback to cache for:', event.request.url);
        return cachedResponse;
      });

      // Trả về từ Cache ngay nếu có, nếu không thì chờ Network
      return cachedResponse || fetchPromise;
    })
  );
});
