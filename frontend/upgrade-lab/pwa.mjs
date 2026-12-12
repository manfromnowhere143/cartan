// Optional progressive enhancement. The walkthrough itself does not wait for it.
if (window.isSecureContext && "serviceWorker" in navigator && /^https?:$/.test(location.protocol)) {
  const worker = new URL("./sw.js", import.meta.url);
  const scope = new URL("./", worker);
  const status = document.querySelector("[data-pwa-status]");
  const isLocalController = () => navigator.serviceWorker.controller?.scriptURL === worker.href;
  const show = (copy) => { if (status) status.textContent = copy; };
  const update = () => { if (isLocalController()) show("Saved for offline"); };
  navigator.serviceWorker.addEventListener("controllerchange", update);
  update();
  navigator.serviceWorker.register(worker.href, {
    scope: scope.href,
    updateViaCache: "none",
  }).then((registration) => {
    update();
    const watch = (installing) => {
      installing?.addEventListener("statechange", () => {
        if (installing.state === "redundant" && !isLocalController()) {
          show("Offline not saved");
        }
      });
    };
    watch(registration.installing);
    registration.addEventListener("updatefound", () => watch(registration.installing));
  }).catch(() => { if (!isLocalController()) show("Offline not saved"); });
}
