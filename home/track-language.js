{
 const locale=document.documentElement.lang
 const ui=window.cxUI?.[locale]
 if(ui || ['et','tr'].includes(locale)){
  const et=document.documentElement.lang==='et'
  document.title=ui?ui['Track shipment']+' | CANXANSA':et?'Saadetise jälgimine | CANXANSA Logistics':'Gönderi takibi | CANXANSA Lojistik'
  const lang=document.querySelector('.switch-lang')
  lang.hreflang='en'
  lang.href='/track/?lang=en'
  lang.textContent='EN'
  const labels = ui ? {
    ...ui, Corridors:ui['Trade lanes'], Process:ui['How it works'], About:ui['About us'], Signals:ui.Insights,
    'Get a Quote':ui['Get a quote'], 'Track Shipment':ui['Track shipment'],
    'Enter your CANXANSA reference number to see the real-time status of your cargo.':ui.enter,
    'Check your reference number and try again. Use the tracking number provided in your shipping confirmation.':ui.retry,
    'Please check all 11 digits and try again.':ui.retry,
    'Global freight forwarding. Air, sea & road.':ui['Global freight forwarding'],
    'Air Freight':ui['Air freight'],'Sea Freight':ui['Sea freight'],'Road Freight':ui['Road freight'],
    'How It Works':ui['How it works'],'Terms & Conditions':ui.Terms,'Privacy Policy':ui['Privacy policy'],'Cookie Settings':ui['Cookie preferences']
  } : et ? {
    'Countries':'Riigid','Services':'Teenused','Corridors':'Veosuunad','Process':'Veoprotsess','Contact':'Kontakt',
    'About':'Meist','Signals':'Uudised','Get a Quote':'Küsi pakkumist','Home':'Avaleht','Track Shipment':'Saadetise jälgimine',
    'TRACK YOUR':'SAADETISE','SHIPMENT':'JÄLGIMINE','Track':'Jälgi',
    'Enter your CANXANSA reference number to see the real-time status of your cargo.':'Saadetise oleku vaatamiseks sisesta oma CANXANSA jälgimisnumber.',
    'Mode':'Veoviis','Cargo':'Kaup','Shipper':'Saatja','Consignee':'Saaja',
    'Shipment not found.':'Saadetist ei leitud.',
    'Check your reference number and try again. Use the tracking number provided in your shipping confirmation.':'Kontrolli saadetise kinnituses olevat jälgimisnumbrit ja proovi uuesti.',
    'Invalid tracking number.':'Vale jälgimisnumber.',
    'Please check all 11 digits and try again.':'Kontrolli jälgimisnumbrit ja proovi uuesti.',
    'Global freight forwarding. Air, sea & road.':'Rahvusvaheline õhu-, mere- ja maanteetransport.',
    'Air Freight':'Õhuvedu','Sea Freight':'Merevedu','Road Freight':'Maanteeveod','Warehousing':'Laoteenused',
    'How It Works':'Kuidas see toimib','Company':'Ettevõte','FAQ':'Korduma kippuvad küsimused','Terms & Conditions':'Tingimused','Privacy Policy':'Privaatsuspoliitika','Cookie Settings':'Küpsiste seaded'
  } : {
    'Countries':'Ülkeler','Services':'Hizmetler','Corridors':'Rotalar','Process':'Taşıma süreci','Contact':'İletişim',
    'About':'Hakkımızda','Signals':'Sektör haberleri','Get a Quote':'Teklif al','Home':'Ana sayfa','Track Shipment':'Gönderi takibi',
    'TRACK YOUR':'GÖNDERİ','SHIPMENT':'TAKİBİ','Track':'Sorgula',
    'Enter your CANXANSA reference number to see the real-time status of your cargo.':'Gönderinizin son durumunu öğrenmek için Canxansa takip numaranızı girin.',
    'Mode':'Taşıma türü','Cargo':'Yük','Shipper':'Gönderen','Consignee':'Alıcı',
    'Shipment not found.':'Gönderi bulunamadı.',
    'Check your reference number and try again. Use the tracking number provided in your shipping confirmation.':'Gönderi onayınızdaki takip numarasını kontrol edip tekrar deneyin.',
    'Invalid tracking number.':'Takip numarası geçersiz.',
    'Please check all 11 digits and try again.':'Lütfen takip numaranızı kontrol edip tekrar deneyin.',
    'Global freight forwarding. Air, sea & road.':'Uluslararası hava, deniz ve kara yolu taşımacılığı.',
    'Air Freight':'Hava yolu','Sea Freight':'Deniz yolu','Road Freight':'Kara yolu','Warehousing':'Depolama',
    'How It Works':'Taşıma süreci','Company':'Şirket','FAQ':'Sık sorulan sorular','Terms & Conditions':'Koşullar','Privacy Policy':'Gizlilik politikası','Cookie Settings':'Çerez tercihleri'
  }
  const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT)
  while(walker.nextNode()){
    const node=walker.currentNode, key=node.textContent.trim()
    if(Object.hasOwn(labels,key))node.textContent=node.textContent.replace(key,labels[key])
  }
  document.getElementById('nav-hamburger').setAttribute('aria-label', ui ? ui.Menu : et ? 'Menüü' : 'Menü')
  const input=document.getElementById('track-input')
  input.placeholder=ui?ui.number:et?'Sisesta jälgimisnumber':'Takip numaranızı girin'
  input.setAttribute('aria-label',ui?ui.number:et?'Jälgimisnumber':'Takip numarası')
  for(const a of document.links)if(a.origin===location.origin && a.pathname==='/')a.pathname='/'+locale+'/'
  if(et)for(const link of document.links)if(link.origin===location.origin && link.pathname==='/about/')link.pathname='/et/about/'
}
}
