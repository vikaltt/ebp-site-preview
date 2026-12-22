// Manuals and players share large embedded assets between editions.
(() => {
  const url = new URL(location.href);
  const second = url.searchParams.get('v') === '2';
  const actions = document.querySelector('.pub-actions, .topbar-actions');
  if (second) {
    for (const a of document.links) {
      const path = a.getAttribute('href') || '';
      if (/^(\.\.\/)+products\//.test(path)) a.href = path.replace('products/', 'v2/products/');
      if (path === '../../index.html') a.href = '../../new.html';
    }
    const style = document.createElement('style');
    style.textContent = `@media screen {
      body .pub-header,body.theme-light .topbar,body .topbar {background:#081e46;color:white;border-bottom:2px solid #ff963f}
      .pub-header .pub-title,.topbar .topbar-title,.pub-header .pub-kicker,.topbar .topbar-doc {color:white}
      .pub-header .pub-btn-dl {background:#ff963f;color:#081e46}
      body .topbar .topbar-actions .top-btn,.pub-header .pub-btn-back {background:#0c2959;color:white;border:1px solid #547298}
    }`;
    document.head.append(style);
  }
  if (actions && window.top === window) {
    const link = document.createElement('a');
    if (second) url.searchParams.delete('v');
    else url.searchParams.set('v','2');
    link.href = url.href;
    link.textContent = second ? 'Версия 1' : 'Версия 2';
    link.className = actions.matches('.pub-actions') ? 'pub-btn pub-btn-back' : 'top-btn';
    link.addEventListener('click', () => {url.hash = location.hash; link.href = url.href;});
    actions.append(link);
  }
  const layout = document.createElement('style');
  layout.textContent = `
    @media screen and (max-width:1200px) { .topbar .brand-pill {display:none} }
    @media screen and (max-width:850px) {
      .topbar {padding:0 8px;gap:6px}
      .topbar .topbar-title,.topbar .topbar-left img {display:none}
      .topbar .topbar-left {flex:none}
      .topbar .topbar-actions {gap:4px}
      .topbar .topbar-actions .top-btn {font-size:12px;padding:7px 6px;text-decoration:none}
      .topbar .topbar-actions button.top-btn {font-size:0}
      .topbar #themeBtn::after {content:"◐";font-size:16px}
      .topbar #printBtn::after {content:"PDF";font-size:12px}
    }
    @media screen and (max-width:520px) {
      .pub-header .pub-header-inner {gap:4px;padding-inline:6px}
      .pub-header .pub-logo {width:68px;height:auto}
      .pub-header .pub-btn {font-size:12px;padding:7px 6px}
      .pub-header .pub-actions {gap:4px}
      .topbar .topbar-actions a:first-child {font-size:0}
      .topbar .topbar-actions a:first-child::after {content:"← К прибору";font-size:12px}
    }`;
  document.head.append(layout);
})();
