(() => {
  const one = selector => document.querySelector(selector);
  const menu = one('.eb-menu');
  function toggleMenu(open) {
    menu.setAttribute('aria-expanded', String(open));
    one('.eb-nav').classList.toggle('vh-open', open);
  }
  menu.addEventListener('click', () => toggleMenu(menu.getAttribute('aria-expanded') !== 'true'));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') toggleMenu(false); });

  const search = one('#doc-search');
  if (search) {
    const categories = one('#doc-category');
    const groups = [['vektor','iskra'],['iva-n','iva-n-2','iva-n-3','puls-v','puls-n','radius','kombi'],['dal','dal-2'],['sprut']];
    const normalize = text => text.toLowerCase().replaceAll('ё','е').replace(/[^a-zа-я0-9]/g,'');
    const entries = Array.from(document.querySelectorAll('.library-table tbody tr'), row => {
      const name = row.querySelector('.lib-device-cell');
      const id = name.pathname.split('/').pop().replace('.html','');
      const group = 1 + groups.findIndex(items => items.includes(id));
      return {row, group, text: normalize(name.innerText + id + categories.options[group].text)};
    });
    function filter() {
      let count = 0;
      for (const item of entries) {
        item.row.hidden = !!(categories.selectedIndex && categories.selectedIndex !== item.group) ||
          !item.text.includes(normalize(search.value));
        if (!item.row.hidden) count++;
      }
      one('#doc-count').textContent = count ? 'Найдено ' + count + ' из ' + entries.length : 'Нет совпадений';
      one('.library-table-wrap').hidden = !count;
    }
    search.addEventListener('input', filter);
    categories.addEventListener('change', filter);
    one('#doc-reset').onclick = () => {search.value='';categories.selectedIndex=0;filter();search.focus();};
    window.addEventListener('pageshow',filter);
  }
  const tabs = one('.city-tabs');
  if (tabs) {
    const label = document.createElement('label');
    label.className='city-picker';
    label.textContent='Город представителя';
    const select = document.createElement('select');
    select.add(new Option('Выберите город',''));
    const buttons = Array.from(tabs.querySelectorAll('button'));
    for (const btn of buttons) select.add(new Option(btn.textContent,btn.dataset.cityFilter));
    label.append(select);
    tabs.before(label);
    tabs.hidden=true;
    function pick() {
      for (const card of document.querySelectorAll('[data-rep-city]')) {
        card.hidden = select.value !== 'all' && select.value !== card.dataset.repCity;
      }
    }
    select.addEventListener('change',pick);
    pick();
    window.addEventListener('pageshow',pick);
  }
  if (!document.body.dataset.model) return;
  const mobile = matchMedia('(max-width:760px)');
  const folds = [];
  function fold(nodes, title) {
    const d=document.createElement('details');
    const summary=document.createElement('summary');
    summary.textContent=title;
    d.className='fold';
    nodes[0].before(d);
    d.append(summary,...nodes);
    folds.push(d);
  }
  const [intro,specs]=document.querySelectorAll('#description .card');
  const parts=Array.from(intro.children);
  const split=parts.findIndex((node,i)=>i>0 && node.matches('h3'));
  fold(parts.slice(0,split),'Назначение и принцип работы');
  fold(parts.slice(split),'Ключевые достоинства');
  fold([...specs.children],'Технические характеристики');
  const docs=one('#downloads, #training-hub');
  fold([...docs.firstElementChild.children],docs.id==='downloads'?'Документация':'Документы, видео и руководства');
  const gallery=one('#gallery .container');
  fold([gallery.querySelector('.section-head'),gallery.querySelector('.gallery-grid')],'Фотографии и сертификаты');
  gallery.querySelector('.gallery-grid').tabIndex=0;
  const bar=one('.model-actions').cloneNode(true);
  bar.className='sticky-actions';
  bar.lastElementChild.remove();
  bar.lastElementChild.className='btn btn-outline';
  bar.lastElementChild.textContent='Документация';
  document.body.append(bar);
  function layout() {
    folds.forEach((d,i)=>d.open=!mobile.matches || i===0);
  }
  layout();
  mobile.addEventListener('change',layout);
  window.addEventListener('beforeprint',()=>folds.forEach(d=>d.open=true));
  window.addEventListener('afterprint',layout);
  function jump(hash, resetTab) {
    const video=hash==='#video';
    const target=video?docs:document.getElementById(hash.slice(1));
    if(!target)return;
    const d=target.querySelector('.fold');
    if(!d)return;
    d.open=true;
    if(video)one('[data-hub-tab="video"]')?.click();
    else if(target===docs && resetTab)one('[data-hub-tab="downloads"]')?.click();
    requestAnimationFrame(()=>target.scrollIntoView({block:'start'}));
  }
  document.addEventListener('click',e=>{
    const a=e.target.closest('a[href^="#"]');
    if(!a)return;
    e.preventDefault();
    const hash=a.hasAttribute('data-open-hub-tab')?'#video':a.hash;
    if(location.hash!==hash)history.pushState(null,'',hash);
    jump(hash,true);
  });
  window.addEventListener('hashchange',()=>jump(location.hash,true));
  jump(location.hash,true);
})();
