"""Build translated home pages after the Turkish and Estonian templates."""
import json,re
from html import escape,unescape
from pathlib import Path

root=Path(__file__).resolve().parents[1]
site='https://canxansa.com'
languages={'de':'Deutsch','fr':'Français','ru':'Русский','ar':'العربية','pl':'Polski','it':'Italiano','es':'Español'}
codes=dict(zip(languages,'de_DE fr_FR ru_RU ar_SA pl_PL it_IT es_ES'.split()))
titles=dict(zip(languages,[
 'Spedition für die Türkei, Europa und den Nahen Osten',
 'Transport entre Turquie, Europe et Moyen-Orient',
 'Перевозки между Турцией, Европой и Ближним Востоком',
 'الشحن بين تركيا وأوروبا والشرق الأوسط',
 'Transport między Turcją, Europą a Bliskim Wschodem',
 'Spedizioni tra Turchia, Europa e Medio Oriente',
 'Transporte entre Turquía, Europa y Oriente Medio']))
headings=dict(zip(languages,[
 'Die Länderübersicht für Deutschland ist auf Deutsch verfügbar. Weitere Länderinformationen finden Sie auf Englisch.',
 'Les guides par pays sont en anglais.', 'Справочники по странам доступны на английском языке.',
 'أدلة الدول متاحة باللغة الإنجليزية.', 'Przewodniki po krajach są dostępne po angielsku.',
 'Le guide per paese sono in inglese.', 'Las guías por país están en inglés.']))

def page(path):
 return root/path.strip('/')/'index.html'
def clean():
 p=page('/')
 s=p.read_text()
 s=re.sub(r'<link data-locale rel="alternate"[^>]+>\n','',s)
 s=re.sub(r'<a data-locale lang="[^"]+"[^>]*>[^<]*</a>','',s)
 p.write_text(s)
def metadata(s,path,title,desc,schema):
 s=re.sub('<title>.*?</title>','<title>'+escape(title)+'</title>',s)
 for key,value in [('description',desc),('title',title),('og:url',site+path)]:
  s=re.sub('((?:property|name)="(?:og:|twitter:)?'+key+'" content=")[^"]+',lambda m:m[1]+escape(value),s)
 s=re.sub('<link rel="canonical"[^>]*>',f'<link rel="canonical" href="{site}{path}">',s)
 return re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False)+'</script>',s,flags=re.S)
def home(lang,source,d):
 path='/'+lang+'/'
 rtl=' dir="rtl"' if lang=='ar' else ''
 s=source.replace('<html lang="en">',f'<html lang="{lang}"{rtl} class="localized">').replace('id="lang">EN','id="lang">'+lang.upper())
 s=s.replace('en_GB',codes[lang])
 s=s.replace('<script src="/home/app.js', '<script src="/home/ui.js"></script>\n<script src="/home/app.js')
 def translate(m):
  key=unescape(m[1])
  return ' data-en="'+escape(key)+'">'+escape(d[key])+'<'
 s=re.sub(r' data-tr="[^"]*">([^<]*)<',translate,s)
 s=re.sub(r'(<(?:label for|option value)="[^"]*">)([^<]+)<',lambda m:m[1]+escape(d[unescape(m[2])])+'<',s)
 s=re.sub('aria-label="([^"]+)"',lambda m:'aria-label="'+escape(d.get(m[1].replace(' countries',''),m[1]))+'"',s)
 for hint in ['Loading city or address','Unloading city or address']:
  s=s.replace('placeholder="'+hint+'"','placeholder="'+escape(d[hint])+'"')
 s=s.replace('e.g. required temperature or handling instructions',d['Special handling details']).replace('e.g.',d['eg'])
 s=s.replace('href="/track/"','href="/track/?lang='+lang+'"')
 s=s.replace('<div class="atlas">','<p class="et-help">'+headings[lang]+'</p>\n<div class="atlas">')
 if lang=='de':s=s.replace('href="/germany-freight/"','href="/de/germany-freight/"')
 s=s.replace('method="post">','method="post">\n<input type="hidden" name="language" value="'+lang+'">')
 schema=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',s,re.S)[1])
 desc=d['Sea, road and air freight connecting Türkiye, Europe and the Middle East.']
 schema['description']=desc
 schema['url']=site+path
 catalog=schema['hasOfferCatalog']
 catalog['name']=d['Our services']
 for item,key in zip(catalog['itemListElement'],['Sea freight','Road freight','Air freight','Warehousing']):
  item['itemOffered']['name']=d[key]
 s=metadata(s,path,titles[lang]+' | CANXANSA',desc,schema)
 page(path).parent.mkdir(exist_ok=True)
 page(path).write_text(s)
 return s

def germany(s):
 base='/germany-freight/'
 path='/de'+base
 tr='/tr'+base
 links={'en':base,'tr':tr,'de':path,'x-default':base}
 tags=''.join(f'<link rel="alternate" hreflang="{l}" href="{site}{u}">\n' for l,u in links.items())
 for lang in ['en','tr']:
  p=page(links[lang])
  t=p.read_text()
  if 'hreflang="de"' not in t:
   t=t.replace('<script src="/home/language.js">',f'<link rel="alternate" hreflang="de" href="{site}{path}">\n<script src="/home/language.js">')
   option=f'<a lang="de" hreflang="de" href="{path}">Deutsch</a>'
   if lang=='en':
    t=t.replace('<div class="nav-right">','<div class="nav-right">'+option.replace('<a ','<a class="switch-lang" ' ).replace('Deutsch','DE'),1)
   else:t=t.replace('>Türkçe</a>','>Türkçe</a>'+option,1)
   p.write_text(t)
 head=s[:s.index('<main>')]
 head=re.sub(r'<link [^>]*rel="alternate"[^>]*>\n','',head).replace('<script src="/home/language.js">',tags+'<script src="/home/language.js">')
 header=s[s.index('<header>'):s.index('</header>')+9]
 header=re.sub('<div class="group"><button class="opener" aria-expanded="false"><span.*?</div></div>','<a href="#services">Leistungen</a>',header,flags=re.S)
 menu=''.join(f'<a lang="{l}" hreflang="{l}" href="{links[l]}">{n}</a>' for l,n in [('en','English'),('tr','Türkçe'),('de','Deutsch')])
 header=re.sub('<div class="drop">.*?</div>','<div class="drop">'+menu+'</div>',header,flags=re.S)
 header=header.replace('href="#top"','href="/de/"').replace('href="#','href="/de/#').replace('href="/de/#reach"','href="#reach"')
 footer=s[s.index('<footer id="contact">'):].replace('href="#coverage"','href="/de/#coverage"').replace('href="#how"','href="/de/#how"')
 intro='Wir organisieren Transporte von und nach Deutschland. Vergleichen Sie Teil- und Komplettladungen, Seefracht und Luftfracht für Ihre Sendung.'
 t=head+f'''<main class="guide"><section class="hero" id="top">
 <div class="scene"><img class="visible" src="/home/img/road.webp" alt="" fetchpriority="high"></div>{header}
 <div class="copy"><div class="label">Deutschland · Import und Export</div>
 <h1>Transporte für<br>Deutschland<b>.</b></h1><p>{intro}</p>
 <div class="ctas"><button class="btn" data-quote>Angebot anfragen <i data-icon="arrow"></i></button><a class="btn outline" href="#destinations">Routen</a></div></div>
 </section><section class="block" id="destinations"><div class="label">Abholung und Zustellung</div><h2>Wohin geht Ihre Sendung?</h2>
 <p>Für eine Kalkulation benötigen wir die Postleitzahlen beider Standorte, Maße, Bruttogewicht und den gewünschten Abholtermin. Sie können die vorgeschlagenen Orte im Formular ändern.</p><div class="route-grid">'''
 for a,b,text in [
 ('Deutschland','Türkei','Für den Lkw-Transport aus Deutschland in die Türkei vergleichen wir Teil- und Komplettladungen. Bitte geben Sie die Zahl der Paletten an und teilen Sie uns mit, ob diese stapelbar sind.'),
 ('Türkei','Deutschland','Bei Lieferungen aus der Türkei nach Deutschland stimmen wir Abholfenster und Zustellung ab. Klären Sie vor der Abholung, wer Ausfuhr und Einfuhr übernimmt.'),
 ('Deutschland','Estland','Für Sendungen nach Tallinn und in andere Städte Estlands prüfen wir die verfügbaren Straßenverbindungen. Geben Sie bei zeitkritischen Sendungen auch den spätesten Liefertermin an.')]:
  t+=f'<article><h3>{a} → {b}</h3><p>{text}</p><button data-quote data-from="{a}" data-to="{b}">Angebot anfragen <i data-icon="arrow"></i></button></article>'
 t+='''</div><div class="et-info"><h3>See- und Luftfracht</h3><p>Für Container kommen unter anderem Hamburg und Bremerhaven infrage. Bei eiligen Sendungen prüfen wir Flugverbindungen über Frankfurt. Vergleichen Sie auch Vorlauf, Umschlag und Zustellung.</p>
 <h3>Dokumente für die Türkei</h3><p>Halten Sie Handelsrechnung, Packliste und Zolltarifnummer bereit. Ob eine Warenverkehrsbescheinigung A.TR infrage kommt, hängt von Ware und Zollstatus ab. Stimmen Sie das vor dem Versand mit Ihrem Zollagenten ab.</p>
 <a href="/germany-freight/" hreflang="en">Weitere Routen und Laufzeiten auf Englisch</a></div></section></main>'''+footer
 title='Spedition Deutschland – Türkei, Import und Export | CANXANSA'
 t=metadata(t,path,title,intro,{'@context':'https://schema.org','@type':'Service','url':site+path,'name':title,'description':intro,'provider':{'@type':'Organization','name':'CANXANSA OÜ','@id':site+'/#organization'}})
 page(path).parent.mkdir(exist_ok=True)
 page(path).write_text(t)

def build():
 source=page('/').read_text()
 ui={}
 for lang in languages:
  d=json.loads((root/'tools/locales'/f'{lang}.json').read_text())
  home(lang,source,d)
  ui[lang]={k:v for k,v in d.items() if k in ['Home','Get a quote','No matches','Sending…','Send request','error','thanks','reply','Contact','consent','accept','reject','customize','save','necessary','analytics','Cookie preferences','Cookies','Privacy','TRACK YOUR','SHIPMENT','Track','enter','number','Mode','Cargo','Shipper','Consignee','Shipment not found.','Invalid tracking number.','retry','Countries','Services','Trade lanes','How it works','About us','Insights','Track shipment','Global freight forwarding','Air freight','Sea freight','Road freight','Warehousing','Terms','Privacy policy','Company','FAQ','Menu']}
  ui[lang]['descriptions']=[v for k,v in d.items() if k.startswith(('Choose FCL','We arrange full','For urgent cargo'))]
 (root/'home/ui.js').write_text('// Generated by tools/localize.py\nwindow.cxUI = '+json.dumps(ui,ensure_ascii=False,indent=2)+';\n')
 tags=''.join(f'<link data-locale rel="alternate" hreflang="{l}" href="{site}/{l}/">\n' for l in languages)
 extra=''.join(f'<a data-locale lang="{l}" hreflang="{l}" href="/{l}/">{n}</a>' for l,n in languages.items())
 for path in ['/','/tr/','/et/']+['/'+l+'/' for l in languages]:
  p=page(path)
  t=p.read_text().replace('<link rel="alternate" hreflang="x-default"',tags+'<link rel="alternate" hreflang="x-default"').replace('>Eesti</a></div>', '>Eesti</a>'+extra+'</div>')
  p.write_text(t)
 germany(page('/de/').read_text())
 p=root/'sitemap.xml'
 xml=p.read_text()
 for path in ['/'+l+'/' for l in languages]+['/de/germany-freight/']:
  if site+path+'<' not in xml:xml=xml.replace('</urlset>',f'  <url><loc>{site}{path}</loc></url>\n</urlset>')
 p.write_text(xml)
if __name__=='clean':clean()
else:build()
