(function () {
  // Keep catalog links on the homepage selected in this tab, including after Back.
  const firstHome = document.querySelector('a[href="index.html"][aria-current="page"]');
  const homeLinks = document.querySelectorAll('a[href="index.html"], a[href="../index.html"]');
  window.addEventListener('pageshow', () => {
    try {
      if (firstHome) {
        sessionStorage.removeItem('ebp.home');
        return;
      }
      const interactive = sessionStorage.getItem('ebp.home') === 'new';
      homeLinks.forEach(link => {
        const page = interactive ? 'new.html' + (link.matches('.brand') ? '' : '#vh-catalog') : 'index.html';
        link.href = link.getAttribute('href').replace(/(index|new)\.html.*$/, page);
      });
    } catch { /* Storage disabled: keep the static links. */ }
  });

  // ===== Mobile nav =====
  const toggle = document.getElementById('mobileToggle');
  const nav = document.getElementById('mainNav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => nav.classList.toggle('open'));
  }

  // ===== Scroll reveal animations =====
  const reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && reveals.length) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('visible');
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.08, rootMargin: '0px 0px -24px 0px' }
    );
    reveals.forEach((el) => {
      const r = el.getBoundingClientRect();
      if (r.top < window.innerHeight + 120) {
        el.classList.add('visible');
      } else {
        io.observe(el);
      }
    });
  } else {
    reveals.forEach((el) => el.classList.add('visible'));
  }

  // ===== Catalog category, voltage, scenario filter & search (index.html) =====
  const filterPills = document.querySelectorAll('[data-cat-filter]');
  const voltPills = document.querySelectorAll('[data-volt-filter]');
  const scenarioPills = document.querySelectorAll('[data-scenario-filter]');
  const catalogCards = document.querySelectorAll('[data-product-cat]');
  const searchInput = document.getElementById('catalogSearch');
  const catalogCount = document.getElementById('catalogCount');
  const catalogResetBtn = document.getElementById('catalogResetBtn');
  const catalogEmpty = document.getElementById('catalogEmpty');
  const catalogEmptyReset = document.getElementById('catalogEmptyReset');
  let activeCat = 'all';
  let activeVolt = 'all';
  let activeScenario = 'all';

  function applyCatalogFilter() {
    const q = (searchInput ? searchInput.value : '').trim().toLowerCase();
    let shown = 0;
    catalogCards.forEach((card) => {
      const cat = card.getAttribute('data-product-cat') || '';
      const volts = (card.getAttribute('data-voltages') || '').split(/\s+/).filter(Boolean);
      const scens = (card.getAttribute('data-scenarios') || '').split(/\s+/).filter(Boolean);
      const text = (card.getAttribute('data-search-text') || card.textContent || '').toLowerCase();
      const okCat = activeCat === 'all' || cat === activeCat;
      const okVolt = activeVolt === 'all' || volts.includes(activeVolt);
      const okScen = activeScenario === 'all' || scens.includes(activeScenario);
      const okText = !q || text.includes(q);
      const visible = okCat && okVolt && okScen && okText;
      card.style.display = visible ? '' : 'none';
      if (visible) shown += 1;
    });
    if (catalogCount) {
      catalogCount.textContent = `Показано: ${shown} из ${catalogCards.length}`;
    }
    const isFiltered = activeCat !== 'all' || activeVolt !== 'all' || activeScenario !== 'all' || !!q;
    if (catalogResetBtn) {
      catalogResetBtn.style.display = isFiltered ? '' : 'none';
    }
    if (catalogEmpty) {
      catalogEmpty.style.display = shown === 0 ? '' : 'none';
    }
  }

  function resetAllCatalogFilters() {
    activeCat = 'all';
    activeVolt = 'all';
    activeScenario = 'all';
    if (searchInput) searchInput.value = '';
    filterPills.forEach((b) => b.classList.toggle('active', b.getAttribute('data-cat-filter') === 'all'));
    voltPills.forEach((b) => b.classList.toggle('active', b.getAttribute('data-volt-filter') === 'all'));
    scenarioPills.forEach((b) => b.classList.toggle('active', b.getAttribute('data-scenario-filter') === 'all'));
    applyCatalogFilter();
  }

  if (filterPills.length) {
    filterPills.forEach((btn) => {
      btn.addEventListener('click', () => {
        filterPills.forEach((b) => b.classList.remove('active'));
        btn.classList.add('active');
        activeCat = btn.getAttribute('data-cat-filter') || 'all';
        applyCatalogFilter();
      });
    });
  }
  if (voltPills.length) {
    voltPills.forEach((btn) => {
      btn.addEventListener('click', () => {
        voltPills.forEach((b) => b.classList.remove('active'));
        btn.classList.add('active');
        activeVolt = btn.getAttribute('data-volt-filter') || 'all';
        applyCatalogFilter();
      });
    });
  }
  if (scenarioPills.length) {
    scenarioPills.forEach((btn) => {
      btn.addEventListener('click', () => {
        scenarioPills.forEach((b) => b.classList.remove('active'));
        btn.classList.add('active');
        activeScenario = btn.getAttribute('data-scenario-filter') || 'all';
        applyCatalogFilter();
      });
    });
  }
  if (searchInput) {
    searchInput.addEventListener('input', applyCatalogFilter);
  }
  if (catalogResetBtn) {
    catalogResetBtn.addEventListener('click', resetAllCatalogFilters);
  }
  if (catalogEmptyReset) {
    catalogEmptyReset.addEventListener('click', resetAllCatalogFilters);
  }

  // ===== Hub tabs (Video / Online Manual / Downloads) =====
  const hubTabs = document.querySelectorAll('[data-hub-tab]');
  const hubPanels = document.querySelectorAll('[data-hub-panel]');
  if (hubTabs.length && hubPanels.length) {
    hubTabs.forEach((btn) => {
      btn.addEventListener('click', () => {
        const id = btn.getAttribute('data-hub-tab');
        hubTabs.forEach((b) => b.classList.toggle('active', b === btn));
        hubPanels.forEach((p) => p.classList.toggle('active', p.getAttribute('data-hub-panel') === id));
      });
    });
  }

  // Quick hero buttons that jump straight to a specific hub tab
  document.querySelectorAll('[data-open-hub-tab]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const id = btn.getAttribute('data-open-hub-tab');
      const targetTab = document.querySelector(`[data-hub-tab="${id}"]`);
      if (targetTab) targetTab.click();
    });
  });

  // ===== Inline Video Playlist Switcher (Vektor & Iskra) =====
  const videoEl = document.getElementById('mainInlineVideo');
  const videoTitleEl = document.getElementById('inlineVideoTitle');
  const videoSubEl = document.getElementById('inlineVideoSub');
  const videoPlayerLink = document.getElementById('inlinePlayerLink');
  const videoDownloadLink = document.getElementById('inlineVideoDownload');
  const playlistItems = document.querySelectorAll('[data-playlist-src]');

  if (videoEl && playlistItems.length) {
    playlistItems.forEach((item) => {
      item.addEventListener('click', () => {
        playlistItems.forEach((it) => it.classList.remove('active'));
        item.classList.add('active');

        const src = item.getAttribute('data-playlist-src');
        const poster = item.getAttribute('data-playlist-poster');
        const title = item.getAttribute('data-playlist-title');
        const sub = item.getAttribute('data-playlist-sub');
        const player = item.getAttribute('data-playlist-player');

        videoEl.pause();
        videoEl.setAttribute('poster', poster || '');
        videoEl.src = src;
        videoEl.load();
        if (videoTitleEl) videoTitleEl.textContent = title || '';
        if (videoSubEl) videoSubEl.textContent = sub || '';
        if (videoPlayerLink && player) videoPlayerLink.href = player;
        if (videoDownloadLink && src) videoDownloadLink.href = src;
      });
    });
  }

  // ===== Embedded Manual Switcher (Vektor: RE / Field Trials) =====
  const manualSwitchBtns = document.querySelectorAll('[data-manual-src]');
  const manualFrame = document.getElementById('manualFrame');
  const manualFullLink = document.getElementById('manualFullLink');
  if (manualSwitchBtns.length && manualFrame) {
    manualSwitchBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        manualSwitchBtns.forEach((b) => b.classList.remove('active'));
        btn.classList.add('active');
        const src = btn.getAttribute('data-manual-src');
        if (src) {
          manualFrame.src = src;
          if (manualFullLink) manualFullLink.href = src;
        }
      });
    });
  }

  // ===== Contacts city filter & copy requisites =====
  const cityBtns = document.querySelectorAll('[data-city-filter]');
  const repCards = document.querySelectorAll('[data-rep-city]');
  if (cityBtns.length && repCards.length) {
    cityBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        cityBtns.forEach((b) => b.classList.remove('active'));
        btn.classList.add('active');
        const city = btn.getAttribute('data-city-filter');
        repCards.forEach((card) => {
          card.style.display = city === 'all' || card.getAttribute('data-rep-city') === city ? '' : 'none';
        });
      });
    });
  }

  const copyReqBtn = document.getElementById('copyReqBtn');
  if (copyReqBtn) {
    copyReqBtn.addEventListener('click', () => {
      const text = copyReqBtn.getAttribute('data-copy-text') || '';
      if (navigator.clipboard && text) {
        navigator.clipboard.writeText(text).then(() => {
          const orig = copyReqBtn.textContent;
          copyReqBtn.textContent = '✓ Реквизиты скопированы';
          setTimeout(() => (copyReqBtn.textContent = orig), 2000);
        });
      }
    });
  }

  // ===== Image Lightbox =====
  const modal = document.getElementById('imgModal');
  const modalTitle = document.getElementById('imgModalTitle');
  const modalBody = document.getElementById('imgModalBody');
  const modalClose = document.getElementById('imgModalClose');

  function closeModal() {
    if (!modal) return;
    modal.classList.remove('open');
    if (modalBody) modalBody.innerHTML = '';
  }

  if (modal && modalClose) {
    modalClose.addEventListener('click', closeModal);
    modal.addEventListener('click', (e) => {
      if (e.target === modal) closeModal();
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && modal.classList.contains('open')) closeModal();
    });
  }

  document.querySelectorAll('[data-lightbox-src]').forEach((card) => {
    card.addEventListener('click', () => {
      if (!modal || !modalBody) return;
      const src = card.getAttribute('data-lightbox-src');
      const title = card.getAttribute('data-lightbox-title') || 'Изображение';
      if (modalTitle) modalTitle.textContent = title;
      modalBody.innerHTML = '';
      const img = document.createElement('img');
      img.src = src;
      img.alt = title;
      modalBody.appendChild(img);
      modal.classList.add('open');
    });
  });

  // ===== Visualization Mode Switcher (On / Off comparison for stakeholders) =====
  const vizSwitcher = document.getElementById('vizSwitcher');
  if (vizSwitcher) {
    const params = new URLSearchParams(window.location.search);
    const urlViz = params.get('viz');
    const noToggle = params.get('notoggle') === '1';
    if (noToggle) {
      vizSwitcher.style.display = 'none';
    }

    const segBtns = vizSwitcher.querySelectorAll('[data-viz-mode]');
    function setVizMode(mode, persist) {
      const isOff = mode === 'off';
      document.body.classList.toggle('viz-off', isOff);
      segBtns.forEach((b) => {
        b.classList.toggle('active', b.getAttribute('data-viz-mode') === (isOff ? 'off' : 'on'));
      });
      if (isOff && (activeVolt !== 'all' || activeScenario !== 'all')) {
        activeVolt = 'all';
        activeScenario = 'all';
        voltPills.forEach((b) => b.classList.toggle('active', b.getAttribute('data-volt-filter') === 'all'));
        scenarioPills.forEach((b) => b.classList.toggle('active', b.getAttribute('data-scenario-filter') === 'all'));
        applyCatalogFilter();
      }
      if (persist) {
        try {
          localStorage.setItem('ebp_viz_mode', isOff ? 'off' : 'on');
        } catch (e) {}
      }
    }

    let initialMode = 'on';
    if (urlViz === '0' || urlViz === 'off') {
      initialMode = 'off';
    } else if (urlViz === '1' || urlViz === 'on') {
      initialMode = 'on';
    } else {
      try {
        const saved = localStorage.getItem('ebp_viz_mode');
        if (saved === 'off' || saved === 'on') initialMode = saved;
      } catch (e) {}
    }
    setVizMode(initialMode, false);

    segBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        const mode = btn.getAttribute('data-viz-mode') || 'on';
        setVizMode(mode, true);
      });
    });
  }

  // ===== Interactive Safety Object Map (12 devices) =====
  const mapDataEl = document.getElementById('safetyMapData');
  if (mapDataEl) {
    let nodesList = [];
    try {
      nodesList = JSON.parse(mapDataEl.textContent || '[]');
    } catch (e) {}
    const bySlug = {};
    nodesList.forEach((item) => {
      bySlug[item.slug] = item;
    });

    const svgNodes = document.querySelectorAll('.map-node[data-map-node]');
    const chipBtns = document.querySelectorAll('.map-chip[data-map-node]');
    const zoneBtns = document.querySelectorAll('.zone-pill[data-zone-filter]');
    const sceneZones = document.querySelectorAll('.scene-zone[data-scene-zone]');

    const inspZone = document.getElementById('inspZone');
    const inspFlag = document.getElementById('inspFlag');
    const inspImg = document.getElementById('inspImg');
    const inspTitle = document.getElementById('inspTitle');
    const inspRole = document.getElementById('inspRole');
    const inspSafety = document.getElementById('inspSafety');
    const inspKpis = document.getElementById('inspKpis');
    const inspHref = document.getElementById('inspHref');
    const inspScrollBtn = document.getElementById('inspScrollBtn');

    function selectNode(slug) {
      const item = bySlug[slug];
      if (!item) return;

      svgNodes.forEach((n) => n.classList.toggle('active', n.getAttribute('data-map-node') === slug));
      chipBtns.forEach((c) => c.classList.toggle('active', c.getAttribute('data-map-node') === slug));

      if (inspZone) inspZone.textContent = item.zoneLabel;
      if (inspFlag) inspFlag.style.display = item.flagship ? '' : 'none';
      if (inspImg) {
        inspImg.src = item.img;
        inspImg.alt = item.name;
      }
      if (inspTitle) inspTitle.textContent = item.name;
      if (inspRole) inspRole.textContent = item.role;
      if (inspSafety) inspSafety.textContent = item.safety;
      if (inspHref) inspHref.href = item.href;
      if (inspScrollBtn) inspScrollBtn.setAttribute('data-scroll-slug', item.slug);
      if (inspKpis && Array.isArray(item.kpis)) {
        inspKpis.innerHTML = item.kpis
          .map((pair) => `<div class="insp-kpi"><span>${pair[0]}</span><strong>${pair[1]}</strong></div>`)
          .join('');
      }
    }

    svgNodes.forEach((nodeEl) => {
      const slug = nodeEl.getAttribute('data-map-node');
      nodeEl.addEventListener('click', () => selectNode(slug));
      nodeEl.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          selectNode(slug);
        }
      });
    });

    chipBtns.forEach((chip) => {
      chip.addEventListener('click', () => {
        const slug = chip.getAttribute('data-map-node');
        selectNode(slug);
      });
    });

    zoneBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        const z = btn.getAttribute('data-zone-filter') || 'all';
        zoneBtns.forEach((b) => b.classList.toggle('active', b === btn));
        sceneZones.forEach((sz) => {
          sz.classList.toggle('dimmed', z !== 'all' && sz.getAttribute('data-scene-zone') !== z);
        });
        svgNodes.forEach((n) => {
          n.classList.toggle('dimmed', z !== 'all' && n.getAttribute('data-map-zone') !== z);
        });
        chipBtns.forEach((c) => {
          c.classList.toggle('dimmed', z !== 'all' && c.getAttribute('data-map-zone') !== z);
        });
        if (z !== 'all') {
          const firstInZone = nodesList.find((item) => item.zone === z);
          if (firstInZone) selectNode(firstInZone.slug);
        }
      });
    });

    if (inspScrollBtn) {
      inspScrollBtn.addEventListener('click', () => {
        const slug = inspScrollBtn.getAttribute('data-scroll-slug');
        if (!slug) return;
        resetAllCatalogFilters();
        const card = document.getElementById('card-' + slug);
        if (card) {
          card.scrollIntoView({ behavior: 'smooth', block: 'center' });
          card.classList.add('card-highlight');
          setTimeout(() => card.classList.remove('card-highlight'), 2200);
        }
      });
    }
  }
})();
