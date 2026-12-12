// Filled with a digest of the complete Laboratory bundle by the release builder.
// If serving the source directly for local development, change this token between
// standalone snapshots or clear the local worker and caches.
const REVISION = "LAB_BUILD_REVISION";
const SCOPE = new URL(self.registration.scope);
const CACHE_PREFIX = "cartan-upgrade-lab:" + encodeURIComponent(SCOPE.href) + ":";
const CACHE = CACHE_PREFIX + REVISION;

const SHELL = new URL("./", SCOPE).href;
const SHELL_FILE = new URL("./index.html", SCOPE).href;
const PRECACHE = [
  "./",
  "./lab.css",
  "./lab.mjs",
  "./model.mjs",
  "./case-data.mjs",
  "./pwa.mjs",
  "./manifest.webmanifest",
  "./icons/icon-192.png",
  "./icons/icon-512.png",
  "./icons/maskable-512.png",
  "./icons/apple-touch-icon.png"
].map((asset) => new URL(asset, SCOPE).href);
const STATIC_ASSETS = new Set(PRECACHE.slice(1));

self.addEventListener("install", (event) => {
  // addAll is atomic: do not claim this document if any essential file fails.
  // Avoid mixing fresh runtime files with a previous version's HTTP cache.
  event.waitUntil(caches.open(CACHE).then((cache) =>
    cache.addAll(PRECACHE.map((url) => new Request(url, {
      cache: "reload", mode: "same-origin", credentials: "same-origin",
      redirect: "error",
    })))
  ));
  // Intentionally do not skip waiting. Open walkthroughs keep their revision.
});

self.addEventListener("activate", (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter((key) =>
      key.startsWith(CACHE_PREFIX) && key !== CACHE
    ).map((key) => caches.delete(key)));
    await self.clients.claim();
  })());
});

self.addEventListener("fetch", (event) => {
  const request = event.request;
  if (request.method !== "GET" || request.headers.has("Range")) return;
  const url = new URL(request.url);
  // Only the named, same-origin bundle is handled. Never cache unrelated
  // routes/assets, source links, or requests made by the rest of the site.
  if (url.origin !== SCOPE.origin) return;
  let key;
  if (request.mode === "navigate") {
    const page = new URL(url.href);
    page.search = "";
    page.hash = "";
    if (page.href !== SHELL && page.href !== SHELL_FILE) return;
    // The original document URL, including its checkpoint parameters, stays in
    // place. It is the application's source of truth when replaying offline.
    key = SHELL;
  } else if (STATIC_ASSETS.has(url.href)) {
    key = url.href;
  } else {
    return;
  }
  event.respondWith(caches.open(CACHE).then(async (cache) =>
    (await cache.match(key)) ?? fetch(request)
  ));
});
