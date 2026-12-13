const $ = selector => document.querySelector(selector)
const all = selector => [...document.querySelectorAll(selector)]
const icon = id => '<svg aria-hidden="true"><use href="#'+id+'"/></svg>'
all('[data-icon]').forEach(i => i.innerHTML = icon(i.dataset.icon))
all('.lanes a').forEach(a => a.innerHTML += '<i class="ne">'+icon('arrow')+'</i>')

const tabs = all('.tabs button')
const photos = all('.scene img')
let current = 0
function slide(i) {
  current = (i + tabs.length) % tabs.length
  tabs.forEach((tab,n) => {
    tab.setAttribute('aria-pressed', n === current)
    photos[n].classList.toggle('visible', n === current)
  })
  $('#count').textContent = '0'+(current+1)
  $('.line').style.setProperty('--progress',(current+1)*100/tabs.length+'%')
}
tabs.forEach((tab,i) => tab.onclick = () => slide(i))
all('.stepper button').forEach((button,i) => button.onclick = () => slide(current+(i?1:-1)))

const services = [
  ['Book a full container (FCL) or share space with other shipments (LCL). Send your ports, cargo volume and ready date so we can compare sailings.',
   'Tam konteyner (FCL) veya parsiyel (LCL) yükler için çıkış ve varış limanlarını, yük hacmini ve hazır olma tarihini paylaşın. Uygun seferleri karşılaştıralım.'],
  ['We arrange full and partial truckloads between Türkiye, Europe and the Middle East. Include pallet count, dimensions and pickup dates in your request.',
   'Türkiye, Avrupa ve Orta Doğu arasında komple ve parsiyel taşımacılık yapıyoruz. Talebinizde palet sayısı, ölçüler ve yükleme tarihini belirtin.'],
  ['For time-sensitive deliveries, we compare flights and arrange pickup and final delivery. Share the weight, dimensions and latest arrival date.',
   'Acil yükleriniz için uçuş seçeneklerini karşılaştırıyor, adresten alım ve teslimatı planlıyoruz. Ağırlık, ölçüler ve son teslim tarihini paylaşın.']
]


const groups = [...all('.group'),$('#nav')]
const control = node => node.id==='nav' ? $('#menu') : node.querySelector('.opener')
function expand(node, state) {
  node.classList.toggle('open',state)
  control(node).setAttribute('aria-expanded',state)
}
function collapse() { groups.forEach(group => expand(group,false)) }
groups.forEach(group => control(group).onclick = e => {
  e.stopPropagation()
  const next = !group.classList.contains('open')
  groups.forEach(other => {if(!other.contains(group)) expand(other,false)})
  expand(group,next)
})
document.addEventListener('click', collapse)
document.addEventListener('keydown', e => {if(e.key==='Escape') collapse()})
const tr = document.documentElement.lang === 'tr'
const et = document.documentElement.lang === 'et'
const estonian = {
 'Get a quote':'Küsi pakkumist', 'Sending…':'Saadan…','Send request':'Saada päring','No matches':'Vasteid ei leitud',
 'Delivery unconfirmed. Try again or email info@canxansa.com.':'Saatmine ei õnnestunud. Proovi uuesti või kirjuta aadressile info@canxansa.com.'
}
const ui = window.cxUI?.[document.documentElement.lang]
const t = (en,turkish) => tr ? turkish : (et && estonian[en]) || ui?.[en] || en
const serviceET = [
 'Vali täis- või osakonteiner. Sobiva väljumise leidmiseks saada meile lähte- ja sihtsadam, kauba maht ning valmimise kuupäev.',
 'Korraldame täis- ja osakoormate vedu. Märgi päringusse aluste arv, mõõtmed ja soovitud laadimiskuupäev.',
 'Kiireloomulise kauba puhul võrdleme lennuühendusi ja korraldame kohaleveo. Teata meile kauba kaal, mõõtmed ja tarne tähtaeg.'
]
const locale = document.documentElement.lang
function measure(event, params) {
  try {
    if (window.CanxansaConsent?.status() === 'granted') window.gtag?.('event',event,params)
  } catch { /* Optional analytics must never interrupt a quote. */ }
}
const dialog = $('dialog'), form = $('form'), detail = $('#detail')
function show(heading,quote=false) {
  $('#title').textContent = heading
  form.hidden = !quote
  detail.hidden = quote
  if(!dialog.open) dialog.showModal()
  dialog.scrollTop = 0
  $('.close').focus({preventScroll:true})
}
$('.close').onclick = () => dialog.close()
dialog.onclick = e => {
  if(e.target===dialog && !dialog.matches(':hover')) dialog.close()
}
const quoteLabel = () => t('Get a quote','Teklif al')
function quote(i) {
  if(i!==undefined) quoteMode.selectedIndex = i+1
  syncQuoteDetails()
  show(quoteLabel(),true)
}
all('[data-quote]').forEach(btn => btn.onclick = () => {
  if(btn.dataset.to) form.elements.destination.value=btn.dataset.to
  if(btn.hasAttribute('data-from')) form.elements.origin.value=btn.dataset.from
  quote()
})
all('[data-service]').forEach(btn => btn.onclick = () => {
  const i = Number(btn.dataset.service)
  const svcCard = all('[data-service]').find(b => b !== btn && Number(b.dataset.service) === i && b.querySelector('img'))
  const svcImg = btn.querySelector('img') || (svcCard && svcCard.querySelector('img'))
  detail.innerHTML = '<img alt="" src="'+(svcImg ? svcImg.getAttribute('src') : photos[i].getAttribute('src'))+'"><p>'+(ui ? ui.descriptions[i] : et ? serviceET[i] : t(...services[i]))+'</p><button class="btn">'+quoteLabel()+icon('arrow')+'</button>'
  detail.querySelector('button').onclick = () => quote(i)
  show(tabs[i].textContent)
})
// Keep the country guide as the source. Only reverse the shipment endpoints.
const originField = form.elements.origin
const destinationField = form.elements.destination
const swap = document.createElement('button')
swap.type = 'button'
swap.className = 'wide swap-route'
swap.textContent = {
  en:'Swap loading and unloading places',
  tr:'Yükleme ve boşaltma yerlerini değiştir',
  et:'Vaheta laadimis- ja mahalaadimiskoht',
  de:'Be- und Entladestelle tauschen',
  fr:'Inverser les lieux de chargement et de déchargement',
  ru:'Поменять местами пункты погрузки и выгрузки',
  ar:'تبديل مكاني التحميل والتفريغ',
  pl:'Zamień miejsca załadunku i rozładunku',
  it:'Inverti i luoghi di carico e scarico',
  es:'Intercambiar los lugares de carga y descarga'
}[locale] || 'Swap loading and unloading places'
destinationField.closest('label').after(swap)
swap.onclick = () => {
  const from = originField.value
  if (!from && !destinationField.value) return originField.focus()
  originField.value = destinationField.value
  destinationField.value = from
  if (!originField.value) originField.focus()
  else if (!destinationField.value) destinationField.focus()
}
form.onsubmit = async event => {
  event.preventDefault()
  const submit = form.querySelector('button[type=submit]')
  const error = form.querySelector('[role=alert]')
  if(submit.disabled) return
  submit.disabled = true
  error.hidden = true
  submit.querySelector('span').textContent = t('Sending…','Gönderiliyor…')
  try {
    const body = new FormData(form)
    body.set('language',locale)
    const res = await fetch(form.action,{method:'POST',body,headers:{Accept:'application/json'},signal:window.AbortSignal?.timeout?.(20000)})
    if(!res.ok) throw Error()
  } catch {
    error.hidden = false
    error.textContent = ui?.error || t('Delivery unconfirmed. Try again or email info@canxansa.com.','Gönderim doğrulanamadı. Tekrar deneyin veya info@canxansa.com adresine yazın.')
    submit.disabled = false
    submit.querySelector('span').textContent = t('Send request','Talebi gönder')
    return
  }
  measure('generate_lead',{event_category:'form',event_label:'quote_form'})
  form.reset()
  location.assign('/thank-you.html?lang='+locale)
}
// Browsers may restore the disabled button from the back/forward cache.
addEventListener('pageshow',event=>{
  if(!event.persisted) return
  const submit = form.querySelector('button[type=submit]')
  submit.disabled = false
  submit.querySelector('span').textContent = t('Send request','Talebi gönder')
})

const normalize = value => value.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replaceAll('ı','i').replaceAll('ł','l').replaceAll('ø','o')
if ($('#search')) {
  const links = all('.countries a')
  // Match common local spellings alongside names and port codes from the guides.
  const aliases = {
    de:'München Muenchen Köln Frankfurt am Main', fr:'Dunkerque', it:'Genova Napoli',
    pl:'Warszawa Łódź', be:'Antwerpen Anvers Bruxelles Brussel Gent',
    at:'Wien', se:'Göteborg', dk:'København', ch:'Zürich Genève Genf',
    cz:'Praha', ro:'București', tr:'Стамбул إسطنبول اسطنبول',
    ae:'دبي أبوظبي أبو ظبي جبل علي', sa:'الرياض جدة الدمام', qa:'الدوحة',
    iq:'بغداد أربيل البصرة', eg:'القاهرة الإسكندرية'
  }
  const searchIndex = new Map(links.map(a=>[a,normalize([
    a.textContent,a.dataset.tr,a.dataset.en,a.dataset.cities,a.dataset.code,aliases[a.dataset.code]
  ].join(' '))]))
  const pin = $('#pin')
  let page = 0
  const size = 12
  function showPlace(a){
    $('#location').replaceChildren()
    pin.hidden = $('#explore').hidden = !a
    if(!a) return
    $('#location').append(a.querySelector('img').cloneNode(),a.textContent)
    $('#explore').href = a.href
    pin.style.left = a.dataset.x+'%'
    pin.style.top = a.dataset.y+'%'
  }
  for(const a of links){
    const flag = new Image(30,22)
    flag.alt = ''
    flag.src = '/home/flags/'+a.dataset.code+'.svg'
    a.prepend(flag)
    const arrow = document.createElement('i')
    arrow.className='ne'
    arrow.innerHTML=icon('arrow')
    a.append(arrow)
    a.onmouseenter = a.onfocus = () => showPlace(a)
  }
  function render(){
    const term=normalize($('#search').value.trim())
    const region=$('#region').value
    const matches=links.filter(a=>(!region || a.dataset.region===region) &&
        searchIndex.get(a).includes(term))
    const start=page*size
    const visible=matches.slice(start,start+size)
    for(const a of links) a.hidden=!visible.includes(a)
    $('#prev').disabled=!page
    $('#next').disabled=start+size>=matches.length
    $('#no-result').hidden=!!matches.length
    $('#matches').textContent=matches.length ? (start+1)+'–'+(start+visible.length)+' / '+matches.length : t('No matches','Sonuç yok')
    showPlace(visible[0])
  }
  $('#search').oninput=$('#region').onchange=()=>{page=0;render()}
  $('#prev').onclick=()=>{page--;render()}
  $('#next').onclick=()=>{page++;render()}
  render()
}
  // Mode-specific questions stay out of native validation and FormData while hidden.
  const quoteForm = document.getElementById('quote-form');
  const quoteMode = document.getElementById('transport-select');
  const seaLoad = document.getElementById('quote-sea-load');
  const roadLoad = document.getElementById('quote-road-load');
  const specialRequired = document.getElementById('quote-special-required');
  function syncQuoteDetails() {
    const isSea = quoteMode.value === 'sea';
    const isAir = quoteMode.value === 'air';
    const isRoad = quoteMode.value === 'road';
    const supportsSpecial = isAir || isRoad || isSea;
    for (const [id, show] of [
      ['quote-sea-details', isSea],
      ['quote-lcl-details', isSea && seaLoad.value === 'LCL'],
      ['quote-fcl-details', isSea && seaLoad.value === 'FCL'],
      ['quote-air-details', isAir],
      ['quote-road-details', isRoad],
      ['quote-road-ltl', isRoad && roadLoad.value === 'LTL'],
      ['quote-road-ftl', isRoad && roadLoad.value === 'FTL'],
      ['quote-special-handling', supportsSpecial],
      ['quote-special-options', supportsSpecial && specialRequired.value === 'yes']
    ]) {
      const group = document.getElementById(id);
      group.hidden = !show;
      group.disabled = !show;
    }
  }
  for (const control of [quoteMode, seaLoad, roadLoad, specialRequired]) {
    control.addEventListener('change', syncQuoteDetails);
  }
  quoteForm.addEventListener('reset', () => setTimeout(syncQuoteDetails, 0));
  window.addEventListener('pageshow', syncQuoteDetails);
  syncQuoteDetails();


function goToSection(){
  const section = location.hash.slice(1) || new URLSearchParams(location.search).get('panel')
  if (!section) return
  if (['contact','quote','quote-form'].includes(section)) return quote()

  document.getElementById(section)?.scrollIntoView({behavior:'instant'})
}
goToSection()
addEventListener('hashchange',goToSection)
// A second click on the current fragment does not fire hashchange.
all('a[href="#contact"]').forEach(link=>link.addEventListener('click',event=>{
  if(location.hash==='#contact' && !event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) {
    event.preventDefault()
    quote()
  }
}))
for (const [url,event] of [['/road-freight-turkey-europe/','road_page_click'],['/warehousing/','warehousing_page_click'],['https://wa.me/3725233191','whatsapp_click']]) {
  all('a[href="'+url+'"]').forEach(link => link.addEventListener('click',()=>measure(event,{event_category:event==='whatsapp_click'?'contact':'navigation',event_label:link.classList.contains('wa-float')?'floating_button':'homepage'})))
}

// The slider and directory arrows can sit directly under a fixed shortcut on small screens.
const shortcut = $('.wa-float')
const controls = all('.tabs, .pager, .ctas, .legal')
function alignShortcut(){
  const pos = shortcut.getBoundingClientRect()
  const bottom = window.innerHeight - parseFloat(getComputedStyle(shortcut).bottom)
  const top = bottom - pos.height
  let shift = 0
  for (const el of controls) {
    const r = el.getBoundingClientRect()
    if(r.right + 6 > pos.left && r.bottom > top-5 && r.top < bottom+5 && r.top > pos.height+12) {
      shift = Math.min(shift,r.top-bottom-10)
    }
  }
  shortcut.style.setProperty('--wa-offset',shift+'px')
}
let scheduled = false
function updateShortcut(){
  if(scheduled) return
  scheduled = true
  requestAnimationFrame(()=>{scheduled=false;alignShortcut()})
}
addEventListener('scroll',updateShortcut,{passive:true})
addEventListener('resize',updateShortcut)
addEventListener('load',updateShortcut)
new MutationObserver(updateShortcut).observe(document.documentElement,{attributes:true,attributeFilter:['class','style']})
alignShortcut()
