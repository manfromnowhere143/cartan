import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
import test from "node:test";
import vm from "node:vm";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const dir = fileURLToPath(new URL("../upgrade-lab/", import.meta.url));
const source = readFileSync(join(dir, "sw.js"), "utf8").replace("LAB_BUILD_REVISION", "revision-01");
const origin = "https://cartan.example";
const scope = origin + "/laboratory/upgrade/";

function setup({ root = scope, rejectInstall = false } = {}) {
  const handlers = new Map();
  const cachesByKey = new Map();
  const stats = { fetched: [], claimed: 0, skipped: 0, installed: [] };
  const sandbox = {
    self: {
      registration: { scope: root },
      addEventListener(type, cb) { handlers.set(type, cb); },
      clients: { async claim() { stats.claimed++; } },
      skipWaiting() { stats.skipped++; },
    },
    URL,
    Request,
    async fetch(request) { stats.fetched.push(request.url); return "network"; },
    caches: {
      async open(key) {
        if (!cachesByKey.has(key)) cachesByKey.set(key, new Map());
        const cache = cachesByKey.get(key);
        return {
          async addAll(requests) {
            if (rejectInstall) throw new Error("missing asset");
            for (const request of requests) {
              assert.equal(request.cache, "reload");
              assert.equal(request.redirect, "error");
              assert.ok(request.url.startsWith(root));
              cache.set(request.url, "cached:" + request.url);
              stats.installed.push(request.url);
            }
          },
          async match(url) { return cache.get(url); },
        };
      },
      async keys() { return Array.from(cachesByKey.keys()); },
      async delete(key) { return cachesByKey.delete(key); },
    },
  };
  vm.runInNewContext(source, sandbox);
  const lifecycle = (name) => {
    let work;
    handlers.get(name)({ waitUntil(v) { work = v; } });
    return work;
  };
  const request = (url, { mode = "navigate", method = "GET", range } = {}) => {
    let response;
    handlers.get("fetch")({
      request: { url, mode, method, headers: new Headers(range ? { Range: range } : {}) },
      respondWith(v) { response = v; },
    });
    return response;
  };
  return { cachesByKey, lifecycle, request, stats };
}

test("standalone manifest resolves to the Laboratory scope and has correctly sized PNGs", () => {
  const manifest = JSON.parse(readFileSync(join(dir, "manifest.webmanifest"), "utf8"));
  const manifestURL = new URL("manifest.webmanifest", scope);
  for (const field of ["scope", "start_url"]) {
    assert.equal(new URL(manifest[field], manifestURL).href, scope);
  }
  // Unlike start_url and scope, a manifest id resolves from the start URL origin.
  assert.equal(new URL(manifest.id, new URL(manifest.start_url, manifestURL).origin).href, scope);
  assert.equal(manifest.display, "standalone");
  assert.deepEqual(manifest.icons.map(({ sizes, purpose }) => [sizes, purpose]), [
    ["192x192", "any"], ["512x512", "any"], ["512x512", "maskable"]
  ]);
  for (const icon of [...manifest.icons, { src: "./icons/apple-touch-icon.png", sizes: "180x180" }]) {
    const png = readFileSync(join(dir, icon.src));
    assert.equal(png.subarray(1,4).toString(), "PNG");
    assert.equal(png.readUInt32BE(16) + "x" + png.readUInt32BE(20), icon.sizes);
  }
});

test("atomically warms the complete local bundle and claims without skipping old tabs", async () => {
  const worker = setup();
  await worker.lifecycle("install");
  assert.equal(worker.stats.installed.length, 11);
  for (const asset of ["", "lab.css", "lab.mjs", "model.mjs", "case-data.mjs", "pwa.mjs"]) {
    assert.ok(worker.stats.installed.includes(scope + asset));
  }
  assert.equal(worker.stats.skipped, 0);
  assert.equal(worker.stats.claimed, 0);
  await worker.lifecycle("activate");
  assert.equal(worker.stats.claimed, 1);
  const broken = setup({ rejectInstall: true });
  await assert.rejects(broken.lifecycle("install"), /missing asset/);
  assert.equal(broken.stats.claimed, 0);
  assert.equal(broken.stats.installed.length, 0);
});

test("offline shell serves checkpoint deep links and same revision assets without networking", async () => {
  const worker = setup();
  await worker.lifecycle("install");
  assert.equal(await worker.request(scope + "?stage=commission&assessment=uncertain"), "cached:" + scope);
  assert.equal(await worker.request(scope + "index.html?stage=abort"), "cached:" + scope);
  assert.equal(await worker.request(scope + "lab.mjs", { mode: "same-origin" }), "cached:" + scope + "lab.mjs");
  assert.deepEqual(worker.stats.fetched, []);
});

test("does not intercept unrelated routes, guessed assets, POSTs or partial media requests", async () => {
  const worker = setup();
  await worker.lifecycle("install");
  for (const url of [origin + "/", origin + "/laboratory/", scope + "other/", "https://github.com/", scope + "lab.css?x=y", origin + "/assets/a.mp4"]) {
    assert.equal(worker.request(url), undefined);
  }
  assert.equal(worker.request(scope, { method: "POST" }), undefined);
  assert.equal(worker.request(scope + "lab.css", { mode: "same-origin", range: "bytes=0-100" }), undefined);
  assert.equal(worker.request(scope + "lab.css"), undefined); // navigation to arbitrary asset
  assert.deepEqual(worker.stats.fetched, []);
});

test("cleans only earlier revisions in the exact Laboratory scope", async () => {
  const worker = setup();
  await worker.lifecycle("install");
  const current = Array.from(worker.cachesByKey.keys())[0];
  const old = current.replace("revision-01", "revision-00");
  worker.cachesByKey.set(old, new Map());
  worker.cachesByKey.set("unrelated-project", new Map());
  worker.cachesByKey.set("cartan-upgrade-lab:" + encodeURIComponent(origin + "/laboratory/") + ":revision-00", new Map());
  await worker.lifecycle("activate");
  assert.ok(worker.cachesByKey.has(current));
  assert.ok(!worker.cachesByKey.has(old));
  assert.ok(worker.cachesByKey.has("unrelated-project"));
  assert.equal(worker.cachesByKey.size, 3);
});
