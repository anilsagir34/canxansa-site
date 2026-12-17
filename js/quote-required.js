/* Quote form required fields.
   Always required: full name, email, phone, company, loading place, unloading place, total weight.
   LTL, air and LCL also need the piece count and dimensions. FTL needs a vehicle type, FCL a container type.
   Everything else stays optional. Field names and GA4 events are unchanged: the first blocked field still
   dispatches 'invalid', which js/form-funnel.js reports as form_invalid_<name>. */
(() => {
  'use strict';
  const form = document.querySelector('#quote-form, #signals-quote-form');
  if (!form) return;
  const lang = (document.documentElement.lang || 'en').slice(0, 2);
  const T = {
    en: {legend:'Fields marked * are required.', select:'Select...', name:'Enter your full name.', email:'Enter your email address.', emailBad:'Enter a valid email address.', phone:'Enter your phone number.', company:'Enter your company name.',
      origin:'Enter the loading place.', destination:'Enter the unloading place.', country:'Select the unloading country.', warehouse:'Enter the warehouse location.',
      weight:'Enter the total weight in kg.', pieces:'Enter the number of boxes or pallets.', dims:'Enter the package dimensions (L × W × H, cm).',
      vehicle:'Select the vehicle type.', container:'Enter the container quantity and type.', seaLoad:'Select LCL or FCL.', roadLoad:'Select LTL or FTL.',
      mode:'Select a transport mode.', pallets:'Enter pallets and duration.'},
    tr: {legend:'Yıldızlı (*) alanlar zorunludur.', select:'Seçin', name:'Lütfen adınızı ve soyadınızı girin.', email:'Lütfen e-posta adresinizi girin.', emailBad:'Geçerli bir e-posta adresi girin.', phone:'Lütfen telefon numaranızı girin.', company:'Lütfen şirket adını girin.',
      origin:'Lütfen yükleme yerini girin.', destination:'Lütfen boşaltma yerini girin.', country:'Lütfen boşaltma ülkesini seçin.', warehouse:'Lütfen depo konumunu girin.',
      weight:'Lütfen toplam ağırlığı kg olarak girin.', pieces:'Lütfen koli veya palet sayısını girin.', dims:'Lütfen paket ölçülerini girin (U × G × Y, cm).',
      vehicle:'Lütfen araç tipini seçin.', container:'Lütfen konteyner adedini ve tipini girin.', seaLoad:'LCL veya FCL seçin.', roadLoad:'LTL veya FTL seçin.',
      mode:'Lütfen taşıma türünü seçin.', pallets:'Lütfen palet sayısı ve süreyi girin.'},
    et: {legend:'Tärniga (*) väljad on kohustuslikud.', select:'Vali', name:'Sisesta oma täisnimi.', email:'Sisesta oma e-posti aadress.', emailBad:'Sisesta kehtiv e-posti aadress.', phone:'Sisesta telefoninumber.', company:'Sisesta ettevõtte nimi.',
      origin:'Sisesta laadimiskoht.', destination:'Sisesta mahalaadimiskoht.', country:'Vali mahalaadimise riik.', warehouse:'Sisesta lao asukoht.',
      weight:'Sisesta kogukaal kilogrammides.', pieces:'Sisesta karpide või aluste arv.', dims:'Sisesta pakkide mõõtmed (P × L × K, cm).',
      vehicle:'Vali sõiduki tüüp.', container:'Sisesta konteinerite arv ja tüüp.', seaLoad:'Vali LCL või FCL.', roadLoad:'Vali LTL või FTL.',
      mode:'Vali transpordiliik.', pallets:'Sisesta aluste arv ja kestus.'},
    de: {legend:'Mit * markierte Felder sind Pflichtfelder.', select:'Bitte wählen', name:'Bitte geben Sie Ihren vollständigen Namen ein.', email:'Bitte geben Sie Ihre E-Mail-Adresse ein.', emailBad:'Bitte geben Sie eine gültige E-Mail-Adresse ein.', phone:'Bitte geben Sie Ihre Telefonnummer ein.', company:'Bitte geben Sie den Firmennamen ein.',
      origin:'Bitte geben Sie die Beladestelle an.', destination:'Bitte geben Sie die Entladestelle an.', country:'Bitte wählen Sie das Entladeland.', warehouse:'Bitte geben Sie den Lagerstandort an.',
      weight:'Bitte geben Sie das Gesamtgewicht in kg an.', pieces:'Bitte geben Sie die Anzahl der Kartons oder Paletten an.', dims:'Bitte geben Sie die Packmaße an (L × B × H, cm).',
      vehicle:'Bitte wählen Sie den Fahrzeugtyp.', container:'Bitte geben Sie Anzahl und Typ der Container an.', seaLoad:'Bitte wählen Sie LCL oder FCL.', roadLoad:'Bitte wählen Sie LTL oder FTL.',
      mode:'Bitte wählen Sie die Transportart.', pallets:'Bitte geben Sie Paletten und Dauer an.'},
    fr: {legend:'Les champs marqués d’un * sont obligatoires.', select:'Sélectionner', name:'Indiquez votre nom complet.', email:'Indiquez votre adresse e-mail.', emailBad:'Indiquez une adresse e-mail valide.', phone:'Indiquez votre numéro de téléphone.', company:'Indiquez le nom de votre entreprise.',
      origin:'Indiquez le lieu de chargement.', destination:'Indiquez le lieu de déchargement.', country:'Sélectionnez le pays de déchargement.', warehouse:'Indiquez le lieu de l’entrepôt.',
      weight:'Indiquez le poids total en kg.', pieces:'Indiquez le nombre de cartons ou de palettes.', dims:'Indiquez les dimensions des colis (L × l × h, cm).',
      vehicle:'Sélectionnez le type de véhicule.', container:'Indiquez le nombre et le type de conteneurs.', seaLoad:'Choisissez LCL ou FCL.', roadLoad:'Choisissez LTL ou FTL.',
      mode:'Sélectionnez le mode de transport.', pallets:'Indiquez les palettes et la durée.'},
    ru: {legend:'Поля, отмеченные *, обязательны для заполнения.', select:'Выберите', name:'Укажите полное имя.', email:'Укажите адрес электронной почты.', emailBad:'Укажите корректный адрес электронной почты.', phone:'Укажите номер телефона.', company:'Укажите название компании.',
      origin:'Укажите место погрузки.', destination:'Укажите место выгрузки.', country:'Выберите страну выгрузки.', warehouse:'Укажите местоположение склада.',
      weight:'Укажите общий вес в кг.', pieces:'Укажите количество коробок или паллет.', dims:'Укажите размеры грузовых мест (Д × Ш × В, см).',
      vehicle:'Выберите тип транспортного средства.', container:'Укажите количество и тип контейнеров.', seaLoad:'Выберите LCL или FCL.', roadLoad:'Выберите LTL или FTL.',
      mode:'Выберите вид перевозки.', pallets:'Укажите количество паллет и срок.'},
    ar: {legend:'الحقول المميزة بعلامة * إلزامية.', select:'اختر', name:'يرجى إدخال الاسم الكامل.', email:'يرجى إدخال البريد الإلكتروني.', emailBad:'يرجى إدخال بريد إلكتروني صالح.', phone:'يرجى إدخال رقم الهاتف.', company:'يرجى إدخال اسم الشركة.',
      origin:'يرجى إدخال مكان التحميل.', destination:'يرجى إدخال مكان التفريغ.', country:'يرجى اختيار دولة التفريغ.', warehouse:'يرجى إدخال موقع المستودع.',
      weight:'يرجى إدخال الوزن الإجمالي بالكيلوغرام.', pieces:'يرجى إدخال عدد الصناديق أو المنصات.', dims:'يرجى إدخال أبعاد الطرود (الطول × العرض × الارتفاع، سم).',
      vehicle:'يرجى اختيار نوع المركبة.', container:'يرجى إدخال عدد الحاويات ونوعها.', seaLoad:'يرجى اختيار LCL أو FCL.', roadLoad:'يرجى اختيار LTL أو FTL.',
      mode:'يرجى اختيار وسيلة النقل.', pallets:'يرجى إدخال عدد المنصات والمدة.'},
    pl: {legend:'Pola oznaczone * są wymagane.', select:'Wybierz', name:'Podaj imię i nazwisko.', email:'Podaj adres e-mail.', emailBad:'Podaj prawidłowy adres e-mail.', phone:'Podaj numer telefonu.', company:'Podaj nazwę firmy.',
      origin:'Podaj miejsce załadunku.', destination:'Podaj miejsce rozładunku.', country:'Wybierz kraj rozładunku.', warehouse:'Podaj lokalizację magazynu.',
      weight:'Podaj całkowitą wagę w kg.', pieces:'Podaj liczbę kartonów lub palet.', dims:'Podaj wymiary paczek (dł. × szer. × wys., cm).',
      vehicle:'Wybierz typ pojazdu.', container:'Podaj liczbę i typ kontenerów.', seaLoad:'Wybierz LCL lub FCL.', roadLoad:'Wybierz LTL lub FTL.',
      mode:'Wybierz rodzaj transportu.', pallets:'Podaj liczbę palet i czas.'},
    it: {legend:'I campi contrassegnati con * sono obbligatori.', select:'Seleziona', name:'Indica il tuo nome completo.', email:'Indica il tuo indirizzo e-mail.', emailBad:'Indica un indirizzo e-mail valido.', phone:'Indica il tuo numero di telefono.', company:'Indica il nome della tua azienda.',
      origin:'Indica il luogo di carico.', destination:'Indica il luogo di scarico.', country:'Seleziona il paese di scarico.', warehouse:'Indica la sede del magazzino.',
      weight:'Indica il peso totale in kg.', pieces:'Indica il numero di colli o pallet.', dims:'Indica le dimensioni dei colli (L × P × A, cm).',
      vehicle:'Seleziona il tipo di veicolo.', container:'Indica quantità e tipo di container.', seaLoad:'Scegli LCL o FCL.', roadLoad:'Scegli LTL o FTL.',
      mode:'Seleziona la modalità di trasporto.', pallets:'Indica pallet e durata.'},
    es: {legend:'Los campos marcados con * son obligatorios.', select:'Selecciona', name:'Indica tu nombre completo.', email:'Indica tu correo electrónico.', emailBad:'Indica un correo electrónico válido.', phone:'Indica tu número de teléfono.', company:'Indica el nombre de tu empresa.',
      origin:'Indica el lugar de carga.', destination:'Indica el lugar de descarga.', country:'Selecciona el país de descarga.', warehouse:'Indica la ubicación del almacén.',
      weight:'Indica el peso total en kg.', pieces:'Indica el número de cajas o palés.', dims:'Indica las dimensiones de los bultos (largo × ancho × alto, cm).',
      vehicle:'Selecciona el tipo de vehículo.', container:'Indica la cantidad y el tipo de contenedores.', seaLoad:'Elige LCL o FCL.', roadLoad:'Elige LTL o FTL.',
      mode:'Selecciona el modo de transporte.', pallets:'Indica palés y duración.'}
  };
  const msg = key => (T[lang] || T.en)[key] || T.en[key];
  const q = sel => form.querySelectorAll(sel);
  const named = name => [...q('[name="' + name + '"]')];
  const value = name => { const f = form.querySelector('[name="' + name + '"]'); return f ? f.value : ''; };
  const has = name => !!form.querySelector('[name="' + name + '"]');

  const style = document.createElement('style');
  style.textContent = '.cx-req{color:#b73100;font-weight:700;margin-inline-start:.15em}' +
    '.cx-err{display:block;margin-top:4px;color:#b73100;font-size:.85rem;line-height:1.35;font-weight:500;letter-spacing:0;text-transform:none;text-align:start}' +
    '.cx-err[hidden],[data-cx-for][hidden]{display:none!important}' +
    '.cx-legend{margin:0 0 12px;font-size:.85rem;opacity:.8}' +
    '[aria-invalid="true"]{border-color:#b73100!important;box-shadow:0 0 0 1px #b73100}';
  document.head.appendChild(style);

  if (!form.querySelector('.form-instructions, .cx-legend')) {
    const legend = document.createElement('p');
    legend.className = 'cx-legend wide';
    legend.textContent = msg('legend');
    const first = form.firstElementChild;
    if (first && first.tagName === 'P') first.after(legend); else form.prepend(legend);
  }

  const REQ = {
    ltl: ['package_count', 'package_dimensions_cm', 'gross_weight_kg'],
    air: ['package_count', 'package_dimensions_cm', 'gross_weight_kg'],
    lcl: ['package_count', 'package_dimensions_cm', 'gross_weight_kg'],
    ftl: ['vehicle_type', 'gross_weight_kg'],
    fcl: ['container_quantity_type', 'gross_weight_kg'],
    other: ['gross_weight_kg'],
    warehouse: []
  };
  const ALL = ['full_name', 'email', 'phone', 'company', 'origin', 'destination', 'destination_city', 'pallets_duration', 'transport_mode', 'gross_weight_kg',
    'package_count', 'package_dimensions_cm', 'vehicle_type', 'container_quantity_type', 'sea_load_type', 'road_load_type'];

  function state() {
    const mode = value('transport_mode');
    let kind = 'other', load = null;
    if (mode === 'air') kind = 'air';
    else if (mode === 'road-ltl') kind = 'ltl';
    else if (mode === 'road-ftl') kind = 'ftl';
    else if (mode === 'sea-lcl') kind = 'lcl';
    else if (mode === 'sea-fcl') kind = 'fcl';
    else if (mode === 'sea' && has('sea_load_type')) {
      load = 'sea_load_type';
      const v = value(load); kind = v === 'LCL' ? 'lcl' : v === 'FCL' ? 'fcl' : 'other';
    } else if (mode === 'road' && has('road_load_type')) {
      load = 'road_load_type';
      const v = value(load); kind = v === 'LTL' ? 'ltl' : v === 'FTL' ? 'ftl' : 'other';
    } else if (mode === 'road' && form.id === 'signals-quote-form') kind = 'ftl';
    else if (mode.indexOf('warehousing-') === 0) kind = 'warehouse';
    return {kind, load};
  }
  function requiredNames(st) {
    const names = new Set(['full_name', 'email', 'phone', 'company', 'origin', 'destination', 'destination_city', 'pallets_duration']);
    const mode = form.querySelector('select[name="transport_mode"]');
    if (mode && [...mode.options].some(o => o.value === '')) names.add('transport_mode');
    REQ[st.kind].forEach(n => names.add(n));
    if (st.load) names.add(st.load);
    return names;
  }

  const OPT = 'optional|opcjonalnie|facoltativo|необязательно|اختياري|facultatif|opcional|valikuline|isteğe bağlı';
  const reAll = new RegExp('\\s*[(（]\\s*(?:' + OPT + ')\\s*[)）]', 'gi');
  const reInner = new RegExp('\\s*[,،]\\s*(?:' + OPT + ')(?=\\s*[)）])', 'gi');
  function labelOf(el) {
    let l = el.labels && el.labels[0];
    if (!l && el.parentElement) l = el.parentElement.querySelector(':scope > label');
    return l;
  }
  function mark(el, on) {
    const label = labelOf(el);
    if (!label) return;
    if (on) {
      const walker = document.createTreeWalker(label, NodeFilter.SHOW_TEXT);
      for (let n = walker.nextNode(); n; n = walker.nextNode()) {
        if (n.parentElement.closest('.cx-err, .cx-req')) continue;
        const t = n.nodeValue.replace(reAll, '').replace(reInner, '');
        if (t !== n.nodeValue) n.nodeValue = t;
      }
    }
    const host = label.querySelector(':scope > span:not(.cx-req):not(.cx-err)') || label;
    const existing = host.querySelector(':scope > .cx-req');
    if (on && !existing) {
      const star = document.createElement('span');
      star.className = 'cx-req'; star.setAttribute('aria-hidden', 'true'); star.textContent = '*';
      host.append(star);
    } else if (!on && existing) existing.remove();
  }

  let uid = 0;
  function showError(el, text) {
    let err = el._cxErr;
    if (!err) {
      err = document.createElement('span');
      err.className = 'cx-err'; err.id = 'cx-err-' + (++uid);
      el.insertAdjacentElement('afterend', err);
      el._cxErr = err;
    }
    err.textContent = text; err.hidden = false;
    el.setAttribute('aria-invalid', 'true'); el.setAttribute('aria-describedby', err.id);
  }
  function clearError(el) {
    // Rewriting an unchanged hidden attribute would retrigger the observer below forever.
    if (el._cxErr && !el._cxErr.hidden) el._cxErr.hidden = true;
    el.removeAttribute('aria-invalid'); el.removeAttribute('aria-describedby');
  }

  let syncing = false;
  function sync() {
    if (syncing) return;
    syncing = true;
    const st = state();
    q('[data-cx-for]').forEach(g => {
      const show = g.dataset.cxFor.split(' ').indexOf(st.kind) > -1;
      if (g.hidden === show) g.hidden = !show;
      if (g.tagName === 'FIELDSET' && g.disabled === show) g.disabled = !show;
      g.querySelectorAll('input,select,textarea').forEach(c => { if (c.disabled === show) c.disabled = !show; });
    });
    ['sea_load_type', 'road_load_type', 'vehicle_type'].forEach(n => named(n).forEach(s => {
      const empty = [...s.options].find(o => o.value === '');
      if (empty && empty.textContent !== msg('select')) empty.textContent = msg('select');
    }));
    const names = requiredNames(st);
    ALL.forEach(n => named(n).forEach(f => {
      const on = names.has(n);
      if (f.required !== on) f.required = on;
      mark(f, on);
      if (!on) clearError(f);
    }));
    syncing = false;
  }

  function messageKey(f) {
    switch (f.name) {
      case 'full_name': return 'name';
      case 'email': return 'email';
      case 'phone': return 'phone';
      case 'company': return 'company';
      case 'origin': { const l = labelOf(f); return l && /warehouse location/i.test(l.textContent) ? 'warehouse' : 'origin'; }
      case 'destination': return f.tagName === 'SELECT' ? 'country' : 'destination';
      case 'destination_city': return 'destination';
      case 'gross_weight_kg': return 'weight';
      case 'package_count': return 'pieces';
      case 'package_dimensions_cm': return 'dims';
      case 'vehicle_type': return 'vehicle';
      case 'container_quantity_type': return 'container';
      case 'sea_load_type': return 'seaLoad';
      case 'road_load_type': return 'roadLoad';
      case 'transport_mode': return 'mode';
      case 'pallets_duration': return 'pallets';
      default: return 'name';
    }
  }
  function problem(f) {
    const v = (f.value || '').trim();
    if (!v) return messageKey(f);
    if (f.name === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) return 'emailBad';
    if (f.type === 'number') {
      const n = Number(v);
      if (!(n > 0) || !isFinite(n) || (f.name === 'package_count' && !Number.isInteger(n))) return messageKey(f);
    }
    return '';
  }
  function validate() {
    const names = requiredNames(state());
    const bad = [];
    ALL.forEach(n => { if (!names.has(n)) return;
      named(n).filter(f => !f.matches(':disabled') && !f.closest('[hidden]')).forEach(f => {
        const key = problem(f);
        if (key) { showError(f, msg(key)); bad.push(f); } else clearError(f);
      });
    });
    return bad.sort((a, b) => (a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING) ? -1 : 1);
  }

  form.noValidate = true;
  // Capture phase: runs before the page's own submit handlers, so a blocked form never reaches Formspree.
  form.addEventListener('submit', event => {
    sync();
    const bad = validate();
    if (!bad.length) return;
    event.preventDefault();
    event.stopImmediatePropagation();
    bad[0].focus();
    bad[0].dispatchEvent(new Event('invalid'));
  }, true);
  form.addEventListener('input', event => clearError(event.target));
  form.addEventListener('change', event => {
    clearError(event.target);
    if (['transport_mode', 'sea_load_type', 'road_load_type'].indexOf(event.target.name) > -1) sync();
  });
  form.addEventListener('reset', () => setTimeout(() => { q('[aria-invalid]').forEach(clearError); sync(); }, 0));
  // The homepage dialog switches mode in code (service cards), so also follow hidden/disabled changes.
  let queued = false;
  new MutationObserver(() => {
    if (syncing || queued) return;
    queued = true;
    queueMicrotask(() => { queued = false; sync(); });
  }).observe(form, {attributes: true, subtree: true, attributeFilter: ['hidden', 'disabled']});
  window.addEventListener('pageshow', sync);
  sync();
})();
