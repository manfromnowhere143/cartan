// The public navigation opens the current case. Old workspace links,
// checkpoint parameters and legacy component routes still work.
for(const anchor of document.querySelectorAll('.site-header nav a,.home-nav a')) {
  const destination = new URL(anchor.href);
  if (destination.origin === location.origin && destination.pathname === '/laboratory/') {
    anchor.href = '/laboratory/upgrade/';
  }
}
