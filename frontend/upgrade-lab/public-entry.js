// The public navigation opens the current case. Old workspace links,
// checkpoint parameters and legacy component routes still work.
for(const anchor of document.querySelectorAll('.site-header nav a,.home-nav a')) {
  const destination = new URL(anchor.href);
  if (destination.origin === location.origin && destination.pathname === '/laboratory/') {
    anchor.href = '/laboratory/upgrade/';
  }
}

// Draw the same two primary destinations on the retained research routes.
// The entrance keeps its original centred navigation. Never move its nodes.
for (const [i, link] of [...document.querySelectorAll('.site-header nav a')].slice(0,2).entries()) {
  const mark = document.querySelectorAll('.home-nav a svg')[i];
  if (mark && !link.querySelector('svg')) link.prepend(mark.cloneNode(true));
}
