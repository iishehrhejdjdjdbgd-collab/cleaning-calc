(function () {
  'use strict';

  const params = new URLSearchParams(window.location.search);
  const clientSlug = (params.get('c') || '').trim().replace(/[^a-zA-Z0-9_-]/g, '');
  const isEmbed = params.get('embed') === '1';

  if (isEmbed) {
    document.body.classList.add('is-embed');
  }

  let CONFIG = null;

  const state = {
    mode: 'cleaning',
    cleaningTypeId: 'general',
    frequency: 'once', // once | biweekly | weekly
    propertyId: 'apartment',
    area: 50,
    bathrooms: 1,
    heavyDirt: false,
    cleaningCounters: {},
    cleaningAddons: new Set(),
    dryItems: {},
    dryAddons: new Set(),
    zoneId: 'city',
    timing: 'Ближайшее свободное окно',
    customDate: '',
    comment: ''
  };

  const els = {
    demoBanner: document.getElementById('demoBanner'),
    demoBannerText: document.getElementById('demoBannerText'),
    brandMark: document.getElementById('brandMark'),
    brandName: document.getElementById('brandName'),
    cityBadge: document.getElementById('cityBadge'),
    brandTagline: document.getElementById('brandTagline'),
    headerPhone: document.getElementById('headerPhone'),
    workHours: document.getElementById('workHours'),
    promoStrip: document.getElementById('promoStrip'),
    promoText: document.getElementById('promoText'),
    comboTabBadge: document.getElementById('comboTabBadge'),

    cleaningSection: document.getElementById('cleaningSection'),
    drySection: document.getElementById('drySection'),
    dryStepLabel: document.getElementById('dryStepLabel'),
    logisticsStepLabel: document.getElementById('logisticsStepLabel'),

    cleaningTypesGrid: document.getElementById('cleaningTypesGrid'),
    includesDetails: document.getElementById('includesDetails'),
    includesSummaryTitle: document.getElementById('includesSummaryTitle'),
    includesList: document.getElementById('includesList'),
    frequencyBlock: document.getElementById('frequencyBlock'),
    frequencyPills: document.getElementById('frequencyPills'),
    propertyPills: document.getElementById('propertyPills'),
    areaInput: document.getElementById('areaInput'),
    areaSlider: document.getElementById('areaSlider'),
    extraBathHint: document.getElementById('extraBathHint'),
    bathMinus: document.getElementById('bathMinus'),
    bathPlus: document.getElementById('bathPlus'),
    bathValue: document.getElementById('bathValue'),
    cleaningCountersList: document.getElementById('cleaningCountersList'),
    cleaningAddonsGrid: document.getElementById('cleaningAddonsGrid'),
    heavyDirtCheck: document.getElementById('heavyDirtCheck'),
    heavyDirtHint: document.getElementById('heavyDirtHint'),

    dryItemsList: document.getElementById('dryItemsList'),
    dryAddonsGrid: document.getElementById('dryAddonsGrid'),

    zonesPills: document.getElementById('zonesPills'),
    timingSelect: document.getElementById('timingSelect'),
    customDateCol: document.getElementById('customDateCol'),
    customDateInput: document.getElementById('customDateInput'),
    commentInput: document.getElementById('commentInput'),

    summaryCard: document.getElementById('summaryCard'),
    priceRange: document.getElementById('priceRange'),
    durationBadge: document.getElementById('durationBadge'),
    teamBadge: document.getElementById('teamBadge'),
    minOrderNote: document.getElementById('minOrderNote'),
    comboSavedNote: document.getElementById('comboSavedNote'),
    receiptList: document.getElementById('receiptList'),

    btnWhatsapp: document.getElementById('btnWhatsapp'),
    btnTelegram: document.getElementById('btnTelegram'),
    btnVk: document.getElementById('btnVk'),
    vkHint: document.getElementById('vkHint'),
    btnCopy: document.getElementById('btnCopy'),

    mobilePrice: document.getElementById('mobilePrice'),
    mobileScrollBtn: document.getElementById('mobileScrollBtn'),
    toast: document.getElementById('toast')
  };

  function formatRub(n) {
    return Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '\u00A0') + '\u00A0₽';
  }

  function formatUnit(qty, unit) {
    const abs = Math.abs(qty) % 100;
    const last = abs % 10;
    const forms = {
      'створка': ['створка', 'створки', 'створок'],
      'час': ['час', 'часа', 'часов']
    };
    if (!forms[unit]) return unit;
    if (abs >= 11 && abs <= 19) return forms[unit][2];
    if (last === 1) return forms[unit][0];
    if (last >= 2 && last <= 4) return forms[unit][1];
    return forms[unit][2];
  }

  function roundTo50(n) {
    return Math.round(n / 50) * 50;
  }

  function showToast(text) {
    els.toast.textContent = text;
    els.toast.classList.add('show');
    clearTimeout(showToast._t);
    showToast._t = setTimeout(() => els.toast.classList.remove('show'), 2600);
  }

  function hexToRgb(hex) {
    const clean = (hex || '#0d9488').replace('#', '');
    const full = clean.length === 3 ? clean.split('').map(c => c + c).join('') : clean;
    const num = parseInt(full, 16);
    if (Number.isNaN(num)) return { r: 13, g: 148, b: 136 };
    return { r: (num >> 16) & 255, g: (num >> 8) & 255, b: num & 255 };
  }

  // True WCAG 2.1 relative luminance & contrast ratio
  function srgbToLinear(c) {
    const v = c / 255;
    return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
  }

  function luminance(r, g, b) {
    return 0.2126 * srgbToLinear(r) + 0.7152 * srgbToLinear(g) + 0.0722 * srgbToLinear(b);
  }

  function contrastRatio(rgbA, rgbB) {
    const l1 = luminance(rgbA.r, rgbA.g, rgbA.b);
    const l2 = luminance(rgbB.r, rgbB.g, rgbB.b);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  }

  function scaleRgb(rgb, factor) {
    return {
      r: Math.max(0, Math.min(255, Math.round(rgb.r * factor))),
      g: Math.max(0, Math.min(255, Math.round(rgb.g * factor))),
      b: Math.max(0, Math.min(255, Math.round(rgb.b * factor)))
    };
  }

  function rgbCss(rgb) {
    return `rgb(${rgb.r}, ${rgb.g}, ${rgb.b})`;
  }

  function ensureAccessibleFill(rgb) {
    const white = { r: 255, g: 255, b: 255 };
    const inkDark = { r: 20, g: 20, b: 19 };
    const cw = contrastRatio(rgb, white);
    const cd = contrastRatio(rgb, inkDark);
    if (cd >= 4.6 && cd > cw) {
      return { fill: rgb, hover: scaleRgb(rgb, 0.9), ink: '#141413' };
    }
    let cur = rgb;
    for (let f = 0.92; f >= 0.45 && contrastRatio(cur, white) < 4.7; f -= 0.06) {
      cur = scaleRgb(rgb, f);
    }
    return { fill: cur, hover: scaleRgb(cur, 0.84), ink: '#ffffff' };
  }

  function ensureAccessibleText(rgb, isDarkTheme) {
    const surface = isDarkTheme ? { r: 21, g: 24, b: 30 } : { r: 255, g: 255, b: 255 };
    let cur = rgb;
    if (isDarkTheme) {
      for (let t = 0.12; t <= 0.85 && contrastRatio(cur, surface) < 4.7; t += 0.12) {
        cur = {
          r: Math.round(rgb.r + (255 - rgb.r) * t),
          g: Math.round(rgb.g + (255 - rgb.g) * t),
          b: Math.round(rgb.b + (255 - rgb.b) * t)
        };
      }
    } else {
      for (let f = 0.92; f >= 0.35 && contrastRatio(cur, surface) < 4.7; f -= 0.07) {
        cur = scaleRgb(rgb, f);
      }
    }
    return cur;
  }

  function applyThemeAndBrand(cfg) {
    const isDarkTheme = cfg.theme === 'dark';
    document.body.classList.toggle('theme-dark', isDarkTheme);
    document.body.classList.remove('radius-sharp', 'radius-pill');
    if (cfg.radiusPreset === 'sharp') document.body.classList.add('radius-sharp');
    if (cfg.radiusPreset === 'pill') document.body.classList.add('radius-pill');

    const hex = cfg.accentColor || '#0f766e';
    const rgb = hexToRgb(hex);
    const fillPair = ensureAccessibleFill(rgb);
    const textRgb = ensureAccessibleText(rgb, isDarkTheme);
    const soft = isDarkTheme ? `rgba(${rgb.r}, ${rgb.g}, ${rgb.b}, 0.16)` : `rgba(${rgb.r}, ${rgb.g}, ${rgb.b}, 0.08)`;
    const border = isDarkTheme ? `rgba(${rgb.r}, ${rgb.g}, ${rgb.b}, 0.45)` : `rgba(${rgb.r}, ${rgb.g}, ${rgb.b}, 0.34)`;

    const root = document.documentElement.style;
    root.setProperty('--brand', hex);
    root.setProperty('--brand-fill', rgbCss(fillPair.fill));
    root.setProperty('--brand-fill-hover', rgbCss(fillPair.hover));
    root.setProperty('--brand-text', rgbCss(textRgb));
    root.setProperty('--brand-ink', fillPair.ink);
    root.setProperty('--brand-soft', soft);
    root.setProperty('--brand-border', border);
  }

  function updateSliderFill() {
    const min = parseFloat(els.areaSlider.min) || 15;
    const max = parseFloat(els.areaSlider.max) || 200;
    const val = Math.min(max, Math.max(min, parseFloat(els.areaSlider.value) || 50));
    const pct = ((val - min) / (max - min)) * 100;
    document.documentElement.style.setProperty('--slider-pct', pct.toFixed(1) + '%');
  }

  function getInitials(name) {
    const words = (name || 'КЛ').replace(/[^А-Яа-яA-Za-z0-9\s]/g, '').trim().split(/\s+/).filter(Boolean);
    if (words.length >= 2) return (words[0][0] + words[1][0]).toUpperCase();
    return (words[0] || 'КЛ').slice(0, 2).toUpperCase();
  }

  async function applyGoogleSheetPrices(cfg) {
    if (!cfg.googleSheetCsvUrl) return cfg;
    try {
      const resp = await fetch(cfg.googleSheetCsvUrl, { cache: 'no-store' });
      if (!resp.ok) return cfg;
      const csv = await resp.text();
      const map = {};
      csv.split(/\r?\n/).forEach(line => {
        const parts = line.split(',');
        if (parts.length < 2) return;
        const key = parts[0].trim().replace(/^"|"$/g, '');
        const val = parseFloat(parts[1].trim().replace(/^"|"$/g, '').replace(/\s/g, ''));
        if (key && !Number.isNaN(val)) map[key] = val;
      });

      if (map.minOrder !== undefined) cfg.minOrder = map.minOrder;
      if (map.priceSpreadPercent !== undefined) cfg.priceSpreadPercent = map.priceSpreadPercent;
      if (map.comboDiscountPercent !== undefined) cfg.comboDiscountPercent = map.comboDiscountPercent;
      if (map.extraBathroomPrice !== undefined) cfg.cleaning.extraBathroomPrice = map.extraBathroomPrice;
      if (map.heavyDirtPercent !== undefined) cfg.cleaning.heavyDirtPercent = map.heavyDirtPercent;

      cfg.cleaning.types.forEach(t => {
        if (map[`cleaning_${t.id}_sqm`] !== undefined) t.pricePerSqm = map[`cleaning_${t.id}_sqm`];
        if (map[`cleaning_${t.id}_min`] !== undefined) t.minBase = map[`cleaning_${t.id}_min`];
      });
      cfg.cleaning.counters.forEach(c => {
        if (map[`counter_${c.id}`] !== undefined) c.price = map[`counter_${c.id}`];
      });
      cfg.cleaning.addons.forEach(a => {
        if (map[`addon_${a.id}`] !== undefined) a.price = map[`addon_${a.id}`];
      });
      cfg.dryCleaning.items.forEach(d => {
        if (map[`dry_${d.id}`] !== undefined) d.price = map[`dry_${d.id}`];
      });
      cfg.dryCleaning.addons.forEach(a => {
        if (map[`dry_addon_${a.id}`] !== undefined) a.price = map[`dry_addon_${a.id}`];
      });
      cfg.zones.forEach(z => {
        if (map[`zone_${z.id}`] !== undefined) z.price = map[`zone_${z.id}`];
      });
    } catch (e) {
      // Silent fallback to config.json
    }
    return cfg;
  }

  async function loadConfig() {
    const candidates = clientSlug ? [`clients/${clientSlug}.json`, 'config.json'] : ['config.json'];
    for (const url of candidates) {
      try {
        const res = await fetch(url + '?v=' + Date.now());
        if (res.ok) {
          const data = await res.json();
          return await applyGoogleSheetPrices(data);
        }
      } catch (err) {
        // try next
      }
    }
    throw new Error('Не удалось загрузить конфигурацию калькулятора.');
  }

  function initHeader() {
    document.title = `${CONFIG.brandName} — калькулятор уборки и химчистки`;
    applyThemeAndBrand(CONFIG);

    if (CONFIG.isDemo && !isEmbed) {
      els.demoBanner.classList.remove('hidden');
      const cleanName = String(CONFIG.brandName || '').replace(/[«»"]/g, '');
      const citySuffix = CONFIG.city ? ` (${CONFIG.city})` : '';
      els.demoBannerText.textContent = `Черновик для «${cleanName}»${citySuffix} — в готовой версии эта строка убирается.`;
    } else {
      els.demoBanner.classList.add('hidden');
    }

    if (CONFIG.logoUrl) {
      els.brandMark.innerHTML = `<img src="${CONFIG.logoUrl}" alt="${CONFIG.brandName}" />`;
    } else {
      els.brandMark.textContent = getInitials(CONFIG.brandName);
    }

    els.brandName.textContent = CONFIG.brandName;
    els.cityBadge.textContent = CONFIG.city || '';
    els.cityBadge.classList.toggle('hidden', !CONFIG.city);
    els.brandTagline.textContent = CONFIG.tagline || 'Уборка и химчистка мебели';

    if (CONFIG.phone) {
      const cleanTel = CONFIG.phone.replace(/[^\d+]/g, '');
      els.headerPhone.textContent = CONFIG.phone;
      els.headerPhone.href = `tel:${cleanTel}`;
      els.headerPhone.classList.remove('hidden');
    } else {
      els.headerPhone.classList.add('hidden');
    }

    els.workHours.textContent = CONFIG.workHours || '';

    if (CONFIG.promoText) {
      els.promoText.textContent = CONFIG.promoText;
      els.promoStrip.classList.remove('hidden');
    } else {
      els.promoStrip.classList.add('hidden');
    }

    const comboPct = CONFIG.comboDiscountPercent || 0;
    els.comboTabBadge.textContent = comboPct > 0 ? `Скидка −${comboPct}%` : 'Всё в одном выезде';
    const bathRow = els.bathValue ? els.bathValue.closest('.inline-split') : null;
    if (bathRow) {
      bathRow.classList.toggle('hidden', !CONFIG.cleaning.extraBathroomPrice);
    }
    els.extraBathHint.textContent = `1-й включён, каждый доп. +${formatRub(CONFIG.cleaning.extraBathroomPrice)}`;
    els.heavyDirtHint.textContent = `Требуется доп. химия и время (+${CONFIG.cleaning.heavyDirtPercent}%)`;

    els.btnWhatsapp.classList.toggle('hidden', !CONFIG.whatsapp);
    els.btnTelegram.classList.toggle('hidden', !CONFIG.telegram);
    els.btnVk.classList.toggle('hidden', !CONFIG.vk);
    if (els.vkHint) els.vkHint.classList.toggle('hidden', !CONFIG.vk);

    initLandingMode();
  }

  function initLandingMode() {
    const isLanding = !isEmbed && (CONFIG.layout === 'landing' || params.get('landing') === '1');
    document.body.classList.toggle('is-landing', isLanding);
    const ids = ['landingNav', 'landingHero', 'stepsSection', 'faqSection', 'landingFooter'];
    ids.forEach(id => {
      const el = document.getElementById(id);
      if (el) el.classList.toggle('hidden', !isLanding);
    });
    if (!isLanding) return;

    const initials = getInitials(CONFIG.brandName);
    const lnavMark = document.getElementById('lnavMark');
    if (lnavMark) lnavMark.textContent = initials;
    const lnavName = document.getElementById('lnavName');
    if (lnavName) lnavName.textContent = CONFIG.brandName;
    const lnavCity = document.getElementById('lnavCity');
    if (lnavCity) lnavCity.textContent = CONFIG.city || '';

    const cleanTel = (CONFIG.phone || '').replace(/[^\d+]/g, '');
    ['lnavPhone', 'lfPhone'].forEach(id => {
      const el = document.getElementById(id);
      if (!el) return;
      if (CONFIG.phone) {
        el.textContent = CONFIG.phone;
        el.href = `tel:${cleanTel}`;
        el.classList.remove('hidden');
      } else {
        el.classList.add('hidden');
      }
    });

    const heroBadgeText = document.getElementById('heroBadgeText');
    if (heroBadgeText) heroBadgeText.textContent = CONFIG.promoText || 'Свободные окна — расчёт за 20 секунд';

    const heroTitle = document.getElementById('heroTitle');
    if (heroTitle) {
      const cityPart = CONFIG.city ? ` в г. ${CONFIG.city}` : '';
      heroTitle.textContent = `Профессиональная уборка и химчистка${cityPart} с гарантией`;
    }

    const heroDirectBtn = document.getElementById('heroDirectBtn');
    if (heroDirectBtn) {
      if (CONFIG.vk) {
        const slug = CONFIG.vk.replace(/^https?:\/\/vk\.(com|ru)\//i, '').replace(/^@/, '');
        heroDirectBtn.href = CONFIG.vk.startsWith('http') ? CONFIG.vk : `https://vk.me/${slug}`;
        heroDirectBtn.textContent = 'Написать во ВКонтакте';
      } else if (CONFIG.telegram) {
        const tgPath = String(CONFIG.telegram).replace(/^@/, '');
        heroDirectBtn.href = `https://t.me/${tgPath}`;
        heroDirectBtn.textContent = 'Написать в Telegram';
      } else if (CONFIG.whatsapp) {
        heroDirectBtn.href = `https://wa.me/${String(CONFIG.whatsapp).replace(/\D/g, '')}`;
        heroDirectBtn.textContent = 'Написать в WhatsApp';
      } else {
        heroDirectBtn.href = '#summaryCard';
        heroDirectBtn.removeAttribute('target');
      }
    }

    const lfBrand = document.getElementById('lfBrand');
    if (lfBrand) lfBrand.textContent = CONFIG.city ? `${CONFIG.brandName}, ${CONFIG.city}` : CONFIG.brandName;
    const lfMeta = document.getElementById('lfMeta');
    if (lfMeta) lfMeta.textContent = CONFIG.workHours || 'Ежедневно с 08:00 до 22:00';

    const heroCaption = document.getElementById('heroCaption');
    if (heroCaption && CONFIG.tagline) heroCaption.textContent = CONFIG.tagline;

    // Lenis inertial smooth scrolling on standalone landing (respecting reduced motion)
    const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!prefersReduced && typeof window.Lenis === 'function' && !window._lenisInstance) {
      const lenis = new window.Lenis({ duration: 1.05, smoothWheel: true });
      window._lenisInstance = lenis;
      function raf(time) {
        lenis.raf(time);
        requestAnimationFrame(raf);
      }
      requestAnimationFrame(raf);
    }
  }

  function renderIncludesList() {
    const cType = CONFIG.cleaning.types.find(t => t.id === state.cleaningTypeId) || CONFIG.cleaning.types[0];
    const items = cType && Array.isArray(cType.includes) ? cType.includes : [];
    if (items.length === 0) {
      els.includesDetails.classList.add('hidden');
      return;
    }
    els.includesDetails.classList.remove('hidden');
    els.includesSummaryTitle.textContent = `Что входит в тариф «${cType.name}»`;
    els.includesList.innerHTML = items.map(line => `<li>${line}</li>`).join('');
  }

  function renderCleaningTypes() {
    els.cleaningTypesGrid.innerHTML = '';
    els.cleaningTypesGrid.classList.toggle('is-4', CONFIG.cleaning.types.length === 4);
    CONFIG.cleaning.types.forEach(t => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'type-card' + (state.cleaningTypeId === t.id ? ' active' : '');
      btn.innerHTML = `
        <div class="type-head">
          <span class="type-name">${t.name}</span>
          ${t.badge ? `<span class="type-badge">${t.badge}</span>` : ''}
        </div>
        <div class="type-price">${t.priceLabel || ('от ' + t.pricePerSqm + ' ₽/м²')}</div>
        <div class="type-desc">${t.desc}</div>
      `;
      btn.addEventListener('click', () => {
        state.cleaningTypeId = t.id;
        if (t.id !== 'regular') state.frequency = 'once';
        syncFrequencyUI();
        renderCleaningTypes();
        renderIncludesList();
        updateAll();
      });
      els.cleaningTypesGrid.appendChild(btn);
    });
    renderIncludesList();
    syncFrequencyUI();
  }

  function syncFrequencyUI() {
    const showFreq = state.cleaningTypeId === 'regular';
    els.frequencyBlock.classList.toggle('hidden', !showFreq);
    if (!showFreq) state.frequency = 'once';
    const btnLabels = CONFIG.cleaning.frequencyButtonLabels;
    els.frequencyPills.querySelectorAll('.pill-btn').forEach(btn => {
      if (btnLabels && btnLabels[btn.dataset.freq]) {
        btn.textContent = btnLabels[btn.dataset.freq];
      }
      btn.classList.toggle('active', btn.dataset.freq === state.frequency);
    });
  }

  function renderPropertyPills() {
    els.propertyPills.innerHTML = '';
    CONFIG.cleaning.propertyMultipliers.forEach(p => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'pill-btn' + (state.propertyId === p.id ? ' active' : '');
      btn.textContent = p.name;
      btn.addEventListener('click', () => {
        state.propertyId = p.id;
        renderPropertyPills();
        updateAll();
      });
      els.propertyPills.appendChild(btn);
    });
  }

  function renderCounterList(container, items, stateMap) {
    container.innerHTML = '';
    items.forEach(item => {
      const qty = stateMap[item.id] || 0;
      const row = document.createElement('div');
      row.className = 'counter-row' + (qty > 0 ? ' has-qty' : '');
      row.innerHTML = `
        <div>
          <div class="counter-name">${item.name}</div>
          <div class="counter-price">${formatRub(item.price)} / ${item.unit}</div>
        </div>
        <div class="stepper">
          <button type="button" class="step-btn" data-act="minus" aria-label="Уменьшить">−</button>
          <span class="step-val">${qty}</span>
          <button type="button" class="step-btn" data-act="plus" aria-label="Увеличить">+</button>
        </div>
      `;
      row.querySelector('[data-act="minus"]').addEventListener('click', () => {
        if ((stateMap[item.id] || 0) > 0) {
          stateMap[item.id] = (stateMap[item.id] || 0) - 1;
          renderCounterList(container, items, stateMap);
          updateAll();
        }
      });
      row.querySelector('[data-act="plus"]').addEventListener('click', () => {
        const max = item.max || 20;
        if ((stateMap[item.id] || 0) < max) {
          stateMap[item.id] = (stateMap[item.id] || 0) + 1;
          renderCounterList(container, items, stateMap);
          updateAll();
        }
      });
      container.appendChild(row);
    });
  }

  function renderAddonGrid(container, addons, stateSet) {
    container.innerHTML = '';
    addons.forEach(addon => {
      const checked = stateSet.has(addon.id);
      const label = document.createElement('label');
      label.className = 'addon-card' + (checked ? ' active' : '');
      label.innerHTML = `
        <input type="checkbox" ${checked ? 'checked' : ''} />
        <span class="addon-info">
          <span class="addon-name">${addon.name}</span>
          <span class="addon-price">+${formatRub(addon.price)}</span>
        </span>
      `;
      label.querySelector('input').addEventListener('change', (e) => {
        if (e.target.checked) stateSet.add(addon.id);
        else stateSet.delete(addon.id);
        renderAddonGrid(container, addons, stateSet);
        updateAll();
      });
      container.appendChild(label);
    });
  }

  function renderZones() {
    els.zonesPills.innerHTML = '';
    CONFIG.zones.forEach(z => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'pill-btn' + (state.zoneId === z.id ? ' active' : '');
      btn.textContent = z.price > 0 ? `${z.name} (+${formatRub(z.price)})` : z.name;
      btn.addEventListener('click', () => {
        state.zoneId = z.id;
        renderZones();
        updateAll();
      });
      els.zonesPills.appendChild(btn);
    });
  }

  function syncModeUI() {
    const modeCard = document.getElementById('modeBand');
    if (CONFIG.onlyDry) {
      state.mode = 'dry';
      if (modeCard) modeCard.classList.add('hidden');
      els.cleaningSection.classList.add('hidden');
      els.drySection.classList.remove('hidden');
      els.dryStepLabel.textContent = 'Мебель и ковры для химчистки';
      els.logisticsStepLabel.textContent = 'Выезд и удобное время';
    } else {
      if (modeCard) modeCard.classList.remove('hidden');
      document.querySelectorAll('.mode-tab').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.mode === state.mode);
      });

      const showCleaning = state.mode === 'cleaning' || state.mode === 'combo';
      const showDry = state.mode === 'dry' || state.mode === 'combo';

      els.cleaningSection.classList.toggle('hidden', !showCleaning);
      els.drySection.classList.toggle('hidden', !showDry);

      els.dryStepLabel.textContent = 'Мебель и ковры для химчистки';
      els.logisticsStepLabel.textContent = 'Выезд и удобное время';
    }

    const showDryNow = state.mode === 'dry' || state.mode === 'combo';
    if (showDryNow) {
      const totalDryQty = Object.values(state.dryItems).reduce((a, b) => a + b, 0);
      if (totalDryQty === 0 && CONFIG.dryCleaning.items.length > 0) {
        const defaultItem = CONFIG.dryCleaning.items.find(i => i.id === 'sofa3') || CONFIG.dryCleaning.items[0];
        state.dryItems[defaultItem.id] = 1;
        renderCounterList(els.dryItemsList, CONFIG.dryCleaning.items, state.dryItems);
      }
    }
  }

  function calculate() {
    const lines = [];
    let cleaningSum = 0;
    let drySum = 0;
    let totalHours = 0;

    const includeCleaning = state.mode === 'cleaning' || state.mode === 'combo';
    const includeDry = state.mode === 'dry' || state.mode === 'combo';

    if (includeCleaning) {
      const cType = CONFIG.cleaning.types.find(t => t.id === state.cleaningTypeId) || CONFIG.cleaning.types[0];
      const prop = CONFIG.cleaning.propertyMultipliers.find(p => p.id === state.propertyId) || CONFIG.cleaning.propertyMultipliers[0];

      const rawBase = state.area * cType.pricePerSqm * prop.multiplier;
      let baseCost;
      if (Array.isArray(cType.tiers) && cType.tiers.length > 0 && state.propertyId === 'apartment') {
        const tier = cType.tiers.find(tr => state.area <= tr.maxSqm);
        baseCost = tier ? tier.price : roundTo50(state.area * cType.pricePerSqm);
      } else {
        baseCost = roundTo50(Math.max(cType.minBase || 0, rawBase));
      }
      cleaningSum += baseCost;
      totalHours += Math.max(2.0, state.area * (cType.hoursPerSqm || 0.06) * prop.multiplier);
      lines.push({
        label: `${cType.name} (${prop.name.toLowerCase()}, ${state.area} м²)`,
        price: baseCost
      });

      if (state.bathrooms > 1) {
        const extraCount = state.bathrooms - 1;
        const bathCost = extraCount * CONFIG.cleaning.extraBathroomPrice;
        cleaningSum += bathCost;
        totalHours += extraCount * 0.5;
        lines.push({ label: `Доп. санузел × ${extraCount}`, price: bathCost });
      }

      CONFIG.cleaning.counters.forEach(c => {
        const qty = state.cleaningCounters[c.id] || 0;
        if (qty > 0) {
          const sum = qty * c.price;
          cleaningSum += sum;
          totalHours += qty * (c.hours || 0.3);
          lines.push({ label: `${c.name} (${qty} ${formatUnit(qty, c.unit)})`, price: sum });
        }
      });

      CONFIG.cleaning.addons.forEach(a => {
        if (state.cleaningAddons.has(a.id)) {
          cleaningSum += a.price;
          totalHours += a.hours || 0.5;
          lines.push({ label: a.name, price: a.price });
        }
      });

      if (state.heavyDirt && CONFIG.cleaning.heavyDirtPercent > 0) {
        const extra = roundTo50(cleaningSum * (CONFIG.cleaning.heavyDirtPercent / 100));
        cleaningSum += extra;
        totalHours *= 1.2;
        lines.push({ label: `Сложные загрязнения (+${CONFIG.cleaning.heavyDirtPercent}%)`, price: extra });
      }

      if (state.cleaningTypeId === 'regular' && state.frequency !== 'once') {
        const freqCfg = (CONFIG.cleaning.frequencyDiscounts || { biweekly: 10, weekly: 15 });
        const freqPct = state.frequency === 'weekly' ? (freqCfg.weekly || 15) : (freqCfg.biweekly || 10);
        const freqLabels = CONFIG.cleaning.frequencyLabels || {
          biweekly: `Регулярная (раз в 2 недели, −${freqPct}%)`,
          weekly: `Регулярная (раз в неделю, −${freqPct}%)`
        };
        const freqLabel = state.frequency === 'weekly' ? freqLabels.weekly : freqLabels.biweekly;
        const disc = roundTo50(cleaningSum * (freqPct / 100));
        if (disc > 0) {
          cleaningSum -= disc;
          lines.push({ label: freqLabel, price: -disc, isDiscount: true });
        }
      }
    }

    if (includeDry) {
      CONFIG.dryCleaning.items.forEach(item => {
        const qty = state.dryItems[item.id] || 0;
        if (qty > 0) {
          const sum = qty * item.price;
          drySum += sum;
          totalHours += qty * (item.hours || 0.8);
          lines.push({ label: `Химчистка: ${item.name} (${qty} ${item.unit})`, price: sum });
        }
      });

      CONFIG.dryCleaning.addons.forEach(a => {
        if (state.dryAddons.has(a.id)) {
          drySum += a.price;
          totalHours += a.hours || 0.3;
          lines.push({ label: a.name, price: a.price });
        }
      });
    }

    let subtotal = cleaningSum + drySum;
    let comboSaved = 0;

    if (state.mode === 'combo' && cleaningSum > 0 && drySum > 0 && CONFIG.comboDiscountPercent > 0) {
      comboSaved = roundTo50(subtotal * (CONFIG.comboDiscountPercent / 100));
      subtotal -= comboSaved;
      lines.push({
        label: `Скидка за комбо (−${CONFIG.comboDiscountPercent}%)`,
        price: -comboSaved,
        isDiscount: true
      });
    }

    const zone = CONFIG.zones.find(z => z.id === state.zoneId) || CONFIG.zones[0];
    if (zone && zone.price > 0) {
      subtotal += zone.price;
      lines.push({ label: `Выезд: ${zone.name}`, price: zone.price });
    }

    const minOrder = (zone && zone.minOrder !== undefined) ? zone.minOrder : (CONFIG.minOrder || 0);
    const isMinApplied = subtotal > 0 && subtotal < minOrder && !(state.mode === 'cleaning' && state.cleaningTypeId === 'regular' && CONFIG.cleaning.allowSubBelowMin);
    const effectiveTotal = isMinApplied ? minOrder : subtotal;

    const spreadPct = CONFIG.priceSpreadPercent || 0;
    let minPrice = effectiveTotal;
    let maxPrice = effectiveTotal;
    if (effectiveTotal > 0 && spreadPct > 0) {
      minPrice = effectiveTotal;
      maxPrice = roundTo50(effectiveTotal * (1 + spreadPct / 100));
    }

    let teamSize = 1;
    if (totalHours > 10) teamSize = 3;
    else if (totalHours >= 3.8) teamSize = 2;

    const wallHours = totalHours > 0 ? Math.max(1.5, totalHours / teamSize) : 0;
    const durLow = Math.round(wallHours * 2) / 2;
    const durHigh = durLow + 0.5;

    return {
      lines,
      subtotal,
      effectiveTotal,
      minPrice,
      maxPrice,
      isMinApplied,
      minOrder,
      comboSaved,
      teamSize,
      durLow,
      durHigh,
      zone
    };
  }

  function buildMessageText(calc) {
    const modeNames = {
      cleaning: 'Уборка помещения',
      dry: 'Химчистка мебели / ковров',
      combo: 'Уборка + Химчистка'
    };

    const timingText = state.timing === 'На конкретную дату' && state.customDate
      ? `На дату: ${state.customDate.split('-').reverse().join('.')}`
      : state.timing;

    const fmtPlain = n => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' ₽';

    const priceText = calc.effectiveTotal === 0
      ? 'не выбраны позиции'
      : (calc.maxPrice > calc.minPrice
        ? `${fmtPlain(calc.minPrice)} – ${fmtPlain(calc.maxPrice)}`
        : fmtPlain(calc.minPrice));

    const msgLines = [
      `Здравствуйте! Расчёт с калькулятора «${CONFIG.brandName}»:`,
      `• Услуга: ${modeNames[state.mode]}`,
      ...calc.lines.map(l => `• ${l.label}: ${l.price < 0 ? '−' + fmtPlain(-l.price) : fmtPlain(l.price)}`),
      `• Ориентировочно: ${priceText}${calc.isMinApplied ? ' (минимальный выезд)' : ''}`,
      `• Желаемое время: ${timingText}`
    ];

    if (state.comment.trim()) {
      msgLines.push(`• Комментарий: ${state.comment.trim()}`);
    }

    msgLines.push('Подскажите, пожалуйста, какие есть свободные окна?');
    return msgLines.join('\n');
  }

  function postEmbedHeight() {
    if (!isEmbed || !window.parent || window.parent === window) return;
    const height = document.documentElement.scrollHeight;
    window.parent.postMessage({ type: 'cleaning-calc-height', height }, '*');
  }

  function updateAll() {
    const calc = calculate();

    let priceStr = 'Выберите услуги';
    if (calc.effectiveTotal > 0) {
      priceStr = calc.maxPrice > calc.minPrice
        ? `${formatRub(calc.minPrice)} – ${formatRub(calc.maxPrice)}`
        : formatRub(calc.minPrice);
    }

    els.priceRange.textContent = priceStr;
    els.mobilePrice.textContent = priceStr;

    if (calc.effectiveTotal > 0) {
      const fmtH = v => String(v).replace('.', ',');
      els.durationBadge.textContent = `~${fmtH(calc.durLow)}–${fmtH(calc.durHigh)} ч`;
      els.teamBadge.textContent = calc.teamSize === 1
        ? '1 специалист'
        : `${calc.teamSize} специалиста`;
      els.durationBadge.classList.remove('hidden');
      els.teamBadge.classList.remove('hidden');
    } else {
      els.durationBadge.classList.add('hidden');
      els.teamBadge.classList.add('hidden');
    }

    if (calc.isMinApplied) {
      els.minOrderNote.textContent = `Применён минимальный выезд ${formatRub(calc.minOrder)} (добавьте опции на разницу — будет выгоднее).`;
      els.minOrderNote.classList.remove('hidden');
    } else {
      els.minOrderNote.classList.add('hidden');
    }

    if (calc.comboSaved > 0) {
      els.comboSavedNote.textContent = `Экономия за комбо-заказ: ${formatRub(calc.comboSaved)}`;
      els.comboSavedNote.classList.remove('hidden');
    } else {
      els.comboSavedNote.classList.add('hidden');
    }

    els.receiptList.innerHTML = '';
    if (calc.lines.length === 0) {
      const li = document.createElement('li');
      li.innerHTML = '<span>Выберите параметры слева</span><span>0 ₽</span>';
      els.receiptList.appendChild(li);
    } else {
      calc.lines.forEach(item => {
        const li = document.createElement('li');
        if (item.isDiscount) li.className = 'is-discount';
        const val = item.price < 0 ? `−${formatRub(-item.price)}` : formatRub(item.price);
        li.innerHTML = `<span>${item.label}</span><span>${val}</span>`;
        els.receiptList.appendChild(li);
      });
    }

    const message = buildMessageText(calc);
    const encoded = encodeURIComponent(message);

    if (CONFIG.whatsapp) {
      const waDigits = String(CONFIG.whatsapp).replace(/\D/g, '');
      els.btnWhatsapp.href = `https://wa.me/${waDigits}?text=${encoded}`;
    }

    if (CONFIG.telegram) {
      const tgVal = String(CONFIG.telegram).trim();
      const tgPath = tgVal.startsWith('+')
        ? tgVal
        : tgVal.replace(/^@/, '').replace(/^https?:\/\/t\.me\//i, '');
      els.btnTelegram.href = `https://t.me/${tgPath}?text=${encoded}`;
    }

    els.btnCopy.dataset.message = message;
    els.btnVk.dataset.message = message;

    requestAnimationFrame(postEmbedHeight);
  }

  function bindStaticEvents() {
    document.querySelectorAll('.mode-tab').forEach(btn => {
      btn.addEventListener('click', () => {
        state.mode = btn.dataset.mode;
        syncModeUI();
        updateAll();
      });
    });

    els.frequencyPills.querySelectorAll('.pill-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        state.frequency = btn.dataset.freq;
        syncFrequencyUI();
        updateAll();
      });
    });

    function setArea(val) {
      const clamped = Math.max(15, Math.min(350, parseInt(val, 10) || 15));
      state.area = clamped;
      els.areaInput.value = clamped;
      els.areaSlider.value = Math.min(200, clamped);
      updateSliderFill();
      document.querySelectorAll('.chip').forEach(c => {
        c.classList.toggle('active', parseInt(c.dataset.area, 10) === clamped);
      });
      updateAll();
    }

    els.areaSlider.addEventListener('input', e => setArea(e.target.value));
    els.areaInput.addEventListener('input', e => {
      const v = parseInt(e.target.value, 10);
      if (!Number.isNaN(v) && v >= 15 && v <= 350) {
        state.area = v;
        els.areaSlider.value = Math.min(200, v);
        updateSliderFill();
        document.querySelectorAll('.chip').forEach(c => {
          c.classList.toggle('active', parseInt(c.dataset.area, 10) === v);
        });
        updateAll();
      }
    });
    els.areaInput.addEventListener('blur', e => setArea(e.target.value));

    document.querySelectorAll('.chip').forEach(c => {
      c.addEventListener('click', () => setArea(c.dataset.area));
    });

    els.bathMinus.addEventListener('click', () => {
      if (state.bathrooms > 1) {
        state.bathrooms -= 1;
        els.bathValue.textContent = state.bathrooms;
        updateAll();
      }
    });

    els.bathPlus.addEventListener('click', () => {
      if (state.bathrooms < 5) {
        state.bathrooms += 1;
        els.bathValue.textContent = state.bathrooms;
        updateAll();
      }
    });

    els.heavyDirtCheck.addEventListener('change', e => {
      state.heavyDirt = e.target.checked;
      updateAll();
    });

    els.timingSelect.addEventListener('change', e => {
      state.timing = e.target.value;
      els.customDateCol.classList.toggle('hidden', state.timing !== 'На конкретную дату');
      updateAll();
    });

    els.customDateInput.addEventListener('change', e => {
      state.customDate = e.target.value;
      updateAll();
    });

    els.commentInput.addEventListener('input', e => {
      state.comment = e.target.value;
      updateAll();
    });

    function copySync(text) {
      const ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      let ok = false;
      try { ok = document.execCommand('copy'); } catch (e) {}
      ta.remove();
      if (!ok && navigator.clipboard) {
        navigator.clipboard.writeText(text).catch(() => {});
      }
      return true;
    }

    els.btnCopy.addEventListener('click', () => {
      const msg = els.btnCopy.dataset.message || '';
      copySync(msg);
      showToast('Расчёт скопирован — вставьте в любой чат');
    });

    els.btnVk.addEventListener('click', () => {
      const msg = els.btnVk.dataset.message || '';
      copySync(msg);
      showToast('Расчёт скопирован — в чате ВК нажмите «Вставить»');
      if (CONFIG.vk) {
        const slug = CONFIG.vk.replace(/^https?:\/\/vk\.(com|ru)\//i, '').replace(/^@/, '');
        const url = CONFIG.vk.startsWith('http') ? CONFIG.vk : `https://vk.me/${slug}`;
        window.open(url, '_blank', 'noopener');
      }
    });

    els.mobileScrollBtn.addEventListener('click', () => {
      els.summaryCard.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });

    els.includesDetails.addEventListener('toggle', () => requestAnimationFrame(postEmbedHeight));
    window.addEventListener('resize', postEmbedHeight);
  }

  async function boot() {
    try {
      CONFIG = await loadConfig();
      if (CONFIG.defaultMode && ['cleaning', 'dry', 'combo'].includes(CONFIG.defaultMode)) {
        state.mode = CONFIG.defaultMode;
      }
      if (CONFIG.cleaning && CONFIG.cleaning.types && CONFIG.cleaning.types.length > 0) {
        const preferred = CONFIG.cleaning.types.find(t => t.id === 'general') || CONFIG.cleaning.types[0];
        state.cleaningTypeId = preferred.id;
      }
      if (CONFIG.zones && CONFIG.zones.length > 0) {
        state.zoneId = CONFIG.zones[0].id;
      }

      const today = new Date().toISOString().split('T')[0];
      els.customDateInput.min = today;
      els.customDateInput.value = today;
      state.customDate = today;

      initHeader();
      renderCleaningTypes();
      renderPropertyPills();
      renderCounterList(els.cleaningCountersList, CONFIG.cleaning.counters, state.cleaningCounters);
      renderAddonGrid(els.cleaningAddonsGrid, CONFIG.cleaning.addons, state.cleaningAddons);
      renderCounterList(els.dryItemsList, CONFIG.dryCleaning.items, state.dryItems);
      renderAddonGrid(els.dryAddonsGrid, CONFIG.dryCleaning.addons, state.dryAddons);
      renderZones();
      bindStaticEvents();
      updateSliderFill();
      syncModeUI();
      updateAll();
    } catch (err) {
      els.priceRange.textContent = 'Ошибка загрузки';
      console.error(err);
    } finally {
      document.body.classList.remove('is-loading');
    }
  }

  boot();
})();
