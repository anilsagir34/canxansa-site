"""Build the country directory and Turkish freight guides. Python 3.10+, lxml."""
from pathlib import Path
from lxml import html
import json, re, runpy
from html import escape
root=Path(__file__).resolve().parents[1]
tools=root/'tools'
site='https://canxansa.com'
places=json.loads((tools/'network.json').read_text())
notes=dict(line.split('|',1) for line in (tools/'notes-tr.txt').read_text().splitlines())
names={d['en']:d['tr'] for d in places}
names['United Kingdom']='Birleşik Krallık'
flags={d['en']:d['code'] for d in places}
flags['United Kingdom']='gb'
custom={'iq':['Habur','Bağdat','Erbil'],'sy':['Cilvegözü','Halep','Şam','Lazkiye'],'eg':['İskenderiye','Port Said','Kahire'],'kz':['Almatı','Aktau','Taşkent','İstanbul'],'uz':['Taşkent','Almatı','Aktau','İstanbul']}
sources={}
def items(doc,c):return doc.xpath('.//*[@class="'+c+'"]')
def ts(doc,c):return [e.text_content().strip() for e in items(doc,c)]
def get(beg,end,s):return s[s.index(beg):s.index(end,s.index(beg))]
def local_city(x):
 for a,b in [('Istanbul','İstanbul'),('Izmir','İzmir'),('Port of Singapore','Singapur Limanı'),('Port of Vienna','Viyana Limanı'),('Port of Taipei','Taipei Limanı'),(' Airport',' Havalimanı'),(' Port',' Limanı'),('Vienna','Viyana'),('Munich','Münih'),('Berlin','Berlin'),('Shanghai','Şanghay'),('Brussels','Brüksel'),('Genoa','Cenova'),('Milan','Milano'),('Athens','Atina'),('Piraeus','Pire'),('Warsaw','Varşova'),('Prague','Prag'),('Sofia','Sofya'),('Bucharest','Bükreş'),('London','Londra')]:x=x.replace(a,b)
 return x
def mode(x):
 if ' via ' in x:
  part,port=x.split(' via ',1)
  return mode(part)+' · '+local_city({'Suez':'Süveyş','Med':'Akdeniz','Adriatic':'Adriyatik','Serbia':'Sırbistan','Bulgaria':'Bulgaristan','North Macedonia':'Kuzey Makedonya'}.get(port,port))
 for a,b in [('Routing and transit confirmed with your quote','Rota ve süre teklifte netleşir'),('Air flight time','Uçuş süresi'),('Air','Hava yolu'),('Short-sea','Kısa mesafe deniz yolu'),('Sea','Deniz yolu'),('Multimodal (sea + road)','Deniz + kara yolu'),('Road','Kara yolu'),('Rail','Demir yolu'),('Ferry','Feribot'),('ferry','feribot'),('road','kara yolu'),('direct','doğrudan'),('corridor','koridor'),('Middle Corridor','Orta Koridor'),('via Türkiye','Türkiye aktarmalı'),('Pacific','Pasifik'),('Rhine barge','Ren nehri mavnası')]:x=x.replace(a,b)
 return x
def time_tr(x):
 return re.sub(r'(\d)h$',r'\1 saat',x.replace(' days',' gün').replace(' day',' gün').replace('on request','talep üzerine').replace('variable','değişken').replace('Periodic','dönemsel'))
# Strip generated language links before using the homepage as a template.
runpy.run_path(str(tools/'localize.py'),run_name='clean')
home=root/'index.html'
s=home.read_text()
for d in places:
 url=d['url']
 c=d['code']
 src=root/url.strip('/')/'index.html'
 page=src.read_text()
 doc=html.fromstring(page)
 hubs=ts(doc,'hub-city') or custom[c]
 cities=' '.join(hubs+list(map(local_city,hubs))+ts(doc,'hub-codes'))
 if c=='gb':cities+=' United Kingdom İngiltere'
 if c=='ae':cities+=' United Arab Emirates Birleşik Arap Emirlikleri'
 if c=='us':cities+=' United States Amerika'
 if c=='tr':cities+=' Turkey'
 x,y=d['coordinates']
 row=f'<a href="{url}" data-code="{c}" data-region="{d["region"]}" data-cities="{escape(cities)}" data-x="{(x+180)/3.6:.2f}" data-y="{(85-y)/1.45:.2f}" data-tr="{d["tr"]}">{d["en"]}</a>'
 s=re.sub(f'<a href="{url}" data-code="{c}"[^>]*>[^<]*</a>',lambda _:row,s)
 if c=='uz':continue
 image='road' if d['region']=='eu' or c in ['iq','sy','kz'] else 'air' if c in ['jp','ae','qa','tw','kr','ca'] else 'sea'
 if 'data-guide=' not in page:
  link=f'<link rel="alternate" hreflang="tr" href="{site}/tr{url}">'
  page=page.replace('</head>',link+'\n<script src="/home/language.js"></script>\n</head>')
  page=page.replace('<body>',f'<body data-guide="{c}" data-photo="{image}">')
  page=page.replace('<div class="nav-right">',f'<div class="nav-right"><a class="switch-lang" lang="tr" hreflang="tr" href="/tr{url}" aria-label="Türkçe">TR</a>',1)
  page=page.replace('<div class="hero-tag">',f'<div class="hero-tag"><img src="/home/flags/{c}.svg" width="30" height="22" alt="">',1)
  page=re.sub(r'<div class="dest-country">([^<]+)</div>',lambda m:f'<div class="dest-country"><img loading="lazy" src="/home/flags/{flags[m[1]]}.svg" width="26" height="19" alt=""> {m[1]}</div>',page)

  page=page.replace('<div class="dest-grid">','<p class="time-note">Indicative transit times. Confirm schedules, customs and final delivery with your quote.</p><div class="dest-grid">',1)

  src.write_text(page)
 sources[url]=(doc,hubs,c,image,d['tr'] if c!='kz' else 'Orta Asya')
home.write_text(s)
runpy.run_path(str(tools/'build-tr.py'))
th=root/'tr/index.html'
tr=th.read_text().replace('href="/track/"','href="/track/?lang=tr"')
for url in sources:
 tr=tr.replace('href="'+url+'"','href="/tr'+url+'"')
tr=tr.replace('href="/turkey-freight/#','href="/tr/turkey-freight/#')
th.write_text(tr)
sitemap=root/'sitemap.xml'
xml=sitemap.read_text()
for url,(doc,hubs,c,image,name) in sources.items():
 local='/tr'+url
 t=tr[:tr.index('<main>')]
 title=name+' Taşımacılığı | Canxansa Lojistik'
 desc=escape(notes[c].split('. ')[0].rstrip('.')+'. Taşıma seçeneklerini inceleyin ve teklif alın.')
 t=re.sub('<title>.*?</title>','<title>'+title+'</title>',t)
 t=re.sub(r'((?:property|name)="(?:og:|twitter:)?description" content=")[^"]+',lambda m:m[1]+desc,t)
 t=re.sub(r'((?:property|name)="(?:og:|twitter:)title" content=")[^"]+',lambda m:m[1]+title,t)
 t=t.replace(site+'/tr/"',site+local+'"').replace('hreflang="en" href="'+site+'/"','hreflang="en" href="'+site+url+'"').replace('hreflang="x-default" href="'+site+'/"','hreflang="x-default" href="'+site+url+'"')
 schema={'@context':'https://schema.org','@type':'Service','name':name+' taşımacılığı','serviceType':'Uluslararası yük taşımacılığı','provider':{'@type':'Organization','name':'CANXANSA','@id':site+'/#organization'},'url':site+local,'description':notes[c]}
 if c!='kz':schema['areaServed']={'@type':'Country','name':name}
 t=re.sub('<script type="application/ld\\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False)+'</script>',t,flags=re.S)
 t=t.replace('<link rel="alternate" hreflang="et" href="https://canxansa.com/et/">','')
 header=get('<header>','<div class="copy">',tr).replace('<a lang="et" hreflang="et" href="/et/">Eesti</a>','<a href="/et/" lang="et">Eesti · avaleht</a>')
 header=header.replace('href="#top"','href="/tr/"').replace('href="#','href="/tr/#').replace('href="/tr/#reach"','href="#reach"')
 header=header.replace('hreflang="en" href="/"',f'hreflang="en" href="{url}"').replace('hreflang="tr" href="/tr/"',f'hreflang="tr" href="{local}"')
 header=re.sub('<div class="group"><button class="opener" aria-expanded="false"><span.*?</div></div>','<a href="/tr/#services">Hizmetler</a>',header,flags=re.S)
 footer=tr[tr.index('<footer id="contact">'):]
 for anchor in ['how','coverage']:footer=footer.replace('href="#'+anchor+'"','href="/tr/#'+anchor+'"')
 if c!='kz':footer=footer.replace('name="origin" required','name="origin" value="'+name+'" required')
 footer=footer.replace('<p class="wide"','<input type="hidden" name="route" value="'+name+'"><p class="wide"',1)
 t+=f'''<main class="guide">
<section class="hero" id="top"><div class="scene"><img class="visible" src="/home/img/{image}.webp" fetchpriority="high" alt=""></div>
{header}
<div class="copy"><div class="country-marker"><img src="/home/flags/{c}.svg" alt=""><a href="/tr/#coverage">Ülke rehberleri</a> / {name}</div>
<h1>{name}<br>taşımacılığı<b>.</b></h1>
<p>{notes[c]}</p><div class="ctas"><button data-quote class="btn">Teklif al <i data-icon="arrow"></i></button>
<a class="btn outline" href="#destinations">Rotaları incele</a></div></div></section>
<div class="hub-strip"><small>Bağlantı noktaları</small>'''+''.join('<span>'+escape(local_city(city))+'</span>' for city in hubs)+'</div>'
 cards=doc.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," dest-card ")]')
 t+='<section id="destinations" class="block"><div class="label">Sevkiyat planı</div>'
 if cards:
  t+='<h2>Varış noktaları ve süreler</h2><p>Süreler tahminidir. Uçuş süresi, gümrük işlemlerini ve kapıya teslimatı kapsamaz. Güncel süre ve sefer bilgisi teklifte netleşir.</p><div class="route-grid">'
  for card in cards:
   key=ts(card,'dest-country')[0]
   dest=names[key]
   anchor=''
   if c=='tr' and key=='Germany':anchor=' id="europe"'
   if c=='tr' and key=='UAE':anchor=' id="middle-east"'
   if c=='ae' and key=='Türkiye':anchor=' id="dubai-turkiye"'
   t+=f'<article{anchor}><h3><img loading="lazy" alt="" width="26" height="19" src="/home/flags/{flags[key]}.svg">{dest}</h3><small>{escape(local_city(ts(card,"dest-hub")[0]))}</small><dl>'
   for row in items(card,'dest-time-row'):
    label=mode(ts(row,'dest-time-mode')[0])
    duration=time_tr((ts(row,'dest-time-val') or [''])[0])
    t+='<div><dt>'+escape(label)+'</dt><dd>'+escape(duration)+'</dd></div>'
   t+=f'</dl><button data-quote data-from="{name}" data-to="{dest}">Teklif al <i data-icon="arrow"></i></button></article>'
  t+='</div>'
 else:
  options={'iq':[('Habur üzerinden kara yolu','Bağdat ve Erbil teslimleri için sınır işlemlerini ve araç uygunluğunu kontrol edin.'),('Hava kargo','Acil gönderilerde havalimanı teslimi ile adrese teslimi ayrı değerlendirin.'),('Deniz yolu','Konteynerin liman sonrası kara bağlantısını teklife dahil edin.')],
  'sy':[('Kara yolu','Cilvegözü ve Babülhava üzerinden geçişin yüke uygunluğu önceden kontrol edilir.'),('Hava kargo','Yükün içeriğini ve paket ölçülerini paylaşın. Sefer imkânı ayrıca teyit edilir.'),('Belge kontrolü','Alıcı ve ürün bilgileriyle gerekli izinlerin kontrolü tamamlanmadan yükleme planlamayın.')],
  'eg':[('İskenderiye','Tam konteyner için ekipman türünü ve yükün hazır olacağı tarihi belirtin.'),('Port Said','Parsiyel deniz yüklerinde toplam hacim ve koli sayısı gerekir.'),('Kahire','Hava kargoda brüt ağırlıkla birlikte her kolinin dış ölçülerini bildirin.')],
  'kz':[('Kazakistan','Almatı çıkışlı yüklerde Aktau bağlantısı ile Hazar geçişinin takvimini birlikte kontrol edin.'),('Özbekistan','Taşkent çıkışlı yüklerde sınır ve aktarma noktalarını belirlemek için teslim şehrini paylaşın.'),('Türkiye üzerinden Avrupa','Feribot, demir yolu ve son kara yolu ayağını tek programda değerlendirin.')]}
  t+='<h2>Taşıma seçenekleri</h2><div class="route-grid">'
  for heading,text in options[c]:
   ori=heading if heading in ['Kazakistan','Özbekistan'] else ('' if c=='kz' else name)
   t+=f'<article><h3>{heading}</h3><p>{text}</p><button data-quote data-from="{ori}">Teklif al <i data-icon="arrow"></i></button></article>'
  t+='</div>'
 t+=f'''<div class="more"><a href="/tr/#coverage">Tüm ülkeler</a><a href="{url}" hreflang="en">İngilizce ayrıntılı rehber <i class="ne" data-icon="arrow"></i></a></div></section></main>'''+footer
 path=root/local.strip('/')
 path.mkdir(exist_ok=True)
 (path/'index.html').write_text(t)
 if site+local+'<' not in xml:
  xml=xml.replace('</urlset>',f'  <url><loc>{site}{local}</loc></url>\n</urlset>')
sitemap.write_text(xml)

runpy.run_path(str(tools/'build-et.py'))
runpy.run_path(str(tools/'localize.py'))
