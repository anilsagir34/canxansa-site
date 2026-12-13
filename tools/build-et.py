"""Build Estonian pages and reciprocal language links. Run after network.py."""
from pathlib import Path
from html import escape,unescape
import re, json
root=Path(__file__).resolve().parents[1]
site='https://canxansa.com'
translations=json.loads((root/'tools/et.json').read_text())
home=root/'index.html'
def chunk(text,a,b):
 return text[text.index(a):text.index(b,text.index(a))]
def alt(lang,url):
 return f'<link rel="alternate" hreflang="{lang}" href="{site}{url}">'
def menu(url='/'):
 return f'<a lang="et" hreflang="et" href="/et{url}">Eesti</a>'
for path in ['/','/tr/','/about/','/estonia-turkey-freight/']:
 p=root/path.strip('/')/'index.html'
 s=p.read_text()
 if 'hreflang="et"' not in s:
  if 'hreflang="en"' not in s:s=s.replace('</head>',alt('en',path)+'\n'+alt('x-default',path)+'\n</head>')
  target='/et/' if path in ['/','/tr/'] else '/et'+path
  s=s.replace('</head>',alt('et',target)+'\n</head>')
  if path in ['/','/tr/']:s=s.replace('>Türkçe</a></div>','>Türkçe</a>'+menu()+'</div>')
  else:
   s=s.replace('</head>','<script src="/home/language.js"></script>\n</head>')
   s=s.replace('<div class="nav-right">',f'<div class="nav-right"><a class="switch-lang" href="{target}" hreflang="et" lang="et" aria-label="Eesti">ET</a>',1)
 if path in ['/','/tr/']:
  tag=alt('et','/et/')
  s=s.replace(tag+'\n','').replace(alt('en','/'),alt('en','/')+'\n'+tag)
 p.write_text(s)
s=home.read_text()
s=s.replace('<html lang="en">','<html lang="et">').replace('id="lang">EN','id="lang">ET')
s=s.replace('en_GB','et_EE').replace('<meta property="og:locale:alternate" content="tr_TR">','<meta property="og:locale:alternate" content="tr_TR">\n<meta property="og:locale:alternate" content="en_GB">')
def translate(m):
 key=unescape(m[2])
 return ' data-en="'+escape(key)+'">'+escape(translations[key])+'<'
s=re.sub(r' data-tr="([^"]*)">([^<]*)<',translate,s)
s=re.sub(r'(<(?:label for|option value)="[^"]*">)([^<]+)<',lambda m:m[1]+escape(translations[unescape(m[2])])+'<',s)
labels={'Menu':'Menüü','Previous':'Eelmine','Next':'Järgmine','Previous countries':'Eelmised riigid','Next countries':'Järgmised riigid','Close':'Sulge','Language / Dil':'Keel'}
s=re.sub('aria-label="([^"]+)"',lambda m:'aria-label="'+labels.get(m[1],translations.get(m[1],m[1]))+'"',s)
for hint in ['Loading city or address','Unloading city or address']:
 s=s.replace('placeholder="'+hint+'"','placeholder="'+escape(translations[hint])+'"')
s=s.replace('e.g. required temperature or handling instructions','nt vajalik temperatuur või käitlemisjuhised').replace('e.g.','nt')
s=s.replace('href="/about/"','href="/et/about/"').replace('href="/estonia-turkey-freight/"','href="/et/estonia-turkey-freight/"').replace('href="/track/"','href="/track/?lang=et"')
s=s.replace('<div class="atlas">','<p class="et-help">Riikide juhendid on inglise keeles. <a href="/et/estonia-turkey-freight/">Eesti ja Türgi veovõimalused eesti keeles</a></p>\n<div class="atlas">')
def metadata(t,path,title,desc):
 t=re.sub('<title>.*?</title>',f'<title>{title}</title>',t)
 t=re.sub(r'((?:property|name)="(?:og:|twitter:)?description" content=")[^"]+',lambda m:m[1]+desc,t)
 t=re.sub(r'((?:property|name)="(?:og:|twitter:)title" content=")[^"]+',lambda m:m[1]+title,t)
 t=t.replace('property="og:url" content="'+site+'/"','property="og:url" content="'+site+'/et'+path+'"')
 t=t.replace('rel="canonical" href="'+site+'/"','rel="canonical" href="'+site+'/et'+path+'"')
 if path!='/':
  for lang in ['en','x-default']:t=t.replace(alt(lang,'/'),alt(lang,path))
  t=t.replace(alt('et','/et/'),alt('et','/et'+path)).replace(alt('tr','/tr/'),'').replace('<meta property="og:locale:alternate" content="tr_TR">','')
  t=t.replace('lang="en" hreflang="en" href="/"','lang="en" hreflang="en" href="'+path+'"').replace(menu(),menu(path)).replace('<a lang="tr" hreflang="tr" href="/tr/">Türkçe</a>','')
  schema={'@context':'https://schema.org','@type':'AboutPage' if path=='/about/' else 'Service','name':title,'url':site+'/et'+path,'description':desc,('about' if path=='/about/' else 'provider'):{'@id':site+'/#organization','@type':'Organization','name':'CANXANSA OÜ'}}
 else:
  schema=json.loads(chunk(t,'<script type="application/ld+json">','</script>').split('>',1)[1])
  schema['description']=desc
  catalog=schema['hasOfferCatalog'];catalog['name']='Veoteenused'
  for i,n in zip(catalog['itemListElement'],['Merevedu (FCL ja LCL)','Maanteeveod (FTL ja LTL)','Õhuvedu','Laoteenused Türgis']):i['itemOffered']['name']=n
 t=re.sub('<script type="application/ld\\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False)+'</script>',t,flags=re.S)
 p=root/'et'/path.strip('/')
 p.mkdir(exist_ok=True,parents=True)
 (p/'index.html').write_text(t)
metadata(s,'/','CANXANSA Logistics | Kaubavedu Eesti, Türgi ja Euroopa vahel','Tallinnas tegutsev ekspedeerija korraldab maantee-, mere- ja õhuvedusid Eesti, Türgi, ülejäänud Euroopa ning Lähis-Ida vahel. Küsi pakkumist.')
header=chunk(s,'<header>','<div class="copy">')
header=re.sub('<div class="group"><button class="opener" aria-expanded="false"><span.*?</div></div>','<a href="#services">Teenused</a>',header,flags=re.S)
header=header.replace('href="#top"','href="/et/"').replace('href="#about"','href="/et/about/"')
footer=s[s.index('<footer id="contact">'):]
for tag in ['#how','#services','#coverage','#corridors']:
 header=header.replace('href="'+tag+'"','href="/et/'+tag+'"')
 footer=footer.replace('href="'+tag+'"','href="/et/'+tag+'"')
def detail(path,title,desc,hero,photo,label,heading,items,info):
 t=s[:s.index('<main>')]+f'''<main class="guide"><section class="hero" id="top">
 <div class="scene"><img class="visible" src="/home/img/{photo}.webp" alt="" fetchpriority="high"></div>{header}
 <div class="copy"><div class="label">{label}</div><h1>{hero}<b>.</b></h1><p>{desc}</p><div class="ctas"><button class="btn" data-quote>Küsi pakkumist <i data-icon="arrow"></i></button><a href="#more" class="btn outline">Loe edasi</a></div></div></section>
 <section class="block" id="more"><div class="label">CANXANSA OÜ</div><h2>{heading}</h2><div class="route-grid">'''
 for a,b in items:t+='<article><h3>'+a+'</h3><p>'+b+'</p></article>'
 t+='</div><div class="et-info">'+info+'</div></section></main>'+footer
 if 'estonia' in path:t=t.replace('<p class="wide"', '<input type="hidden" name="route" value="Estonia – Türkiye"><p class="wide"',1)
 metadata(t,path,title,desc)
detail('/about/','Meist | CANXANSA OÜ','CANXANSA OÜ on Tallinnas registreeritud ekspedeerimisettevõte. Korraldame ettevõtete kaubavedusid koostöös vedajate ja kohalike partneritega.','Meist','sea','Tallinn · Eesti','Kuidas me sinu vedu korraldame?',[
 ('Veo planeerimine','Võrdleme marsruute, sobivaid veoviise ja tähtaegu. Kooskõlastame pealevõtu, broneerime veo ja aitame korraldada veodokumente.'),
 ('Vedaja valik','Meil ei ole oma veokiparki. Valime iga saadetise jaoks vedaja, arvestades tema kogemust konkreetsel marsruudil ja kauba erinõudeid.'),
 ('Üks kontaktisik','Meie meeskond jälgib saadetise liikumist pealevõtust kohaletoimetamiseni. Kui ajakava muutub, anname sulle sellest teada.')],
 '<h3>Ettevõtte andmed</h3><p>CANXANSA OÜ · registrikood 17366254 · KMKR EE102968134</p><p>Tornimäe tn 5, 10145 Tallinn, Eesti</p><a href="/et/estonia-turkey-freight/">Kaubavedu Eesti ja Türgi vahel</a>')
detail('/estonia-turkey-freight/','Kaubavedu Eesti ja Türgi vahel | CANXANSA','Korraldame kaubavedu Eestist Türki ja Türgist Eestisse. Vali kauba mahu ja tarneaja järgi maantee-, mere- või õhuvedu.','Eesti ja Türgi<br>kaubavedu','road','Tallinn · Istanbul','Milline veoviis sobib sinu kaubale?',[
 ('Maanteeveod','Täiskoorma (FTL) ja osakoorma (LTL) vedu uksest ukseni läbi Kesk-Euroopa ja Balkani. Märgi päringusse aluste arv, kõrgus ja virnastamisvõimalus.'),
 ('Merevedu','Täis- ja osakonteinerite vedu Muuga sadama ning Mersini, Istanbuli või İzmiri vahel. Võrdle lisaks mereveo hinnale ka terminali- ja sisetranspordikulusid.'),
 ('Õhuvedu','Tallinna ja Istanbuli vahelised lennuühendused sobivad kiireloomulistele saadetistele. Täpse pakkumise jaoks lisa iga pakendi mõõtmed ja brutokaal.')],
 '<h3>Tollivormistus</h3><p>Eestist Türki saatmisel saame lisada pakkumisele ekspordi tollivormistuse Eestis. Impordi vormistamise Türgis kooskõlastame sinu tollimaakleriga.</p><h3>Hinnapäring</h3><p>Lisa lähte- ja sihtaadress, kauba kirjeldus, kogus, kaal ja kuupäev, millal kaup on valmis. Veoaja ja hinna kinnitame pakkumises.</p><a href="#contact">Küsi veopakkumist</a>')
p=root/'sitemap.xml'
xml=p.read_text()
for path in ['/et/','/et/about/','/et/estonia-turkey-freight/']:
 if site+path+'<' not in xml:xml=xml.replace('</urlset>',f'  <url><loc>{site}{path}</loc></url>\n</urlset>')
p.write_text(xml)
