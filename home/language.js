// Explicit language links win. The optional edge handler sets data-country.
(() => {
  const url = new URL(location.href)
  const explicit = url.searchParams.get('lang')
  const choice = ['en','tr','et'].includes(explicit) ? explicit : null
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
    if(!['tr','en','et'].includes(a.hreflang))return
    remember(a.hreflang)
    const dest = new URL(a.href)
    if (location.pathname!=="/track/") dest.search = location.search
    dest.searchParams.set('lang',a.hreflang)
    if(['#coverage','#services','#contact','#destinations','#how','#corridors'].includes(location.hash)) dest.hash=location.hash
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
  const lang = choice || saved || (local ? 'tr' : /^et\b/i.test(navigator.language) ? 'et' : 'en')
  if (location.pathname==='/track/') {
    document.documentElement.lang=lang
    return
  }
  const current = document.documentElement.lang
  // Explicit /tr/ and /et/ deep links remain accessible even outside Türkiye.
  if(current===lang || (current!=='en' && !choice)) return
  const alternate = document.querySelector('link[rel="alternate"][hreflang="'+lang+'"]')
  if(alternate){
    url.pathname = new URL(alternate.href).pathname
    if (url.pathname !== location.pathname) location.replace(url)
  }
})()
