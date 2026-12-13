// Explicit language links win. The optional edge handler sets data-country.
(() => {
  const url = new URL(location.href)
  const explicit = url.searchParams.get('lang')
  const languages = ['en','tr','et','de','fr','ru','ar','pl','it','es']
  const choice = languages.includes(explicit) ? explicit : null
  let saved
  function remember(lang) {
    try { localStorage.setItem('cx-language',lang) } catch {}
  }
  try { saved = localStorage.getItem('cx-language') } catch {}
  if (choice) {
    remember(choice)
    url.searchParams.delete('lang')
    history.replaceState(null,'',url)
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('a[hreflang]')
    if(!a || e.defaultPrevented || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return
    if(!languages.includes(a.hreflang))return
    remember(a.hreflang)
    const dest = new URL(a.href)
    if (location.pathname!=="/track/") dest.search = location.search
    dest.searchParams.set('lang',a.hreflang)
    if(['#coverage','#services','#contact','#destinations','#how','#corridors','#about','#reach','#guides'].includes(location.hash)) dest.hash=location.hash
    a.href = dest.href
  })
  const edge = document.currentScript.dataset.country
  let local = false
  if(edge) local = edge==='TR'
  else {
    let zone
    try {zone = Intl.DateTimeFormat().resolvedOptions().timeZone} catch {}
    local = zone ? ['Europe/Istanbul','Asia/Istanbul','Turkey'].includes(zone) : /^tr\b/i.test(navigator.language)
  }
  const browser = (navigator.language || 'en').toLowerCase().split('-')[0]
  const preferred = languages.includes(browser) && browser !== 'tr' ? browser : 'en'
  const lang = choice || (languages.includes(saved) && saved) || (local ? 'tr' : preferred)
  if (location.pathname==='/track/') {
    document.documentElement.lang=lang
    document.documentElement.dir=lang==='ar'?'rtl':'ltr'
    return
  }
  const current = document.documentElement.lang
  // Direct localized links take priority over saved preferences.
  if(current===lang || (current!=='en' && !choice)) return
  const alternate = document.querySelector('link[rel="alternate"][hreflang="'+lang+'"]')
  if(alternate){
    url.pathname = new URL(alternate.href).pathname
    if (url.pathname !== location.pathname) location.replace(url)
  }
})()
