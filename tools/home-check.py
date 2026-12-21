"""Check the homepage URLs, sitemap and language pairs without sending any requests."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree
ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://canxansa.com'
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.elements = []
        source = path.read_text(encoding='utf-8')
        self.feed(source)
        if not self.values('meta','content',**{'http-equiv':'refresh'}):
            wordmark = '<strong>CAN<b>X</b>ANSA</strong><small>LOGISTICS</small>'
            assert source.count(wordmark) == 1, f'Check header logo on {path}'
            assert self.values('a','class',**{'aria-label':'CANXANSA LOGISTICS'}) in (
                ['brand'], ['nav-logo'], ['logo']), f'Check logo name on {path}'
    def handle_starttag(self, tag, attrs):
        self.elements.append((tag,dict(attrs)))
    def values(self,tag,key,**filters):
        return [a[key] for t,a in self.elements if tag == t and key in a and
                all(a.get(k)==v for k,v in filters.items())]
pages={SITE+'/'+p.relative_to(ROOT).as_posix().removesuffix('index.html'):Page(p)
       for p in ROOT.rglob('*.html') if not p.relative_to(ROOT).parts[0].startswith('.')}
urls= [node.text for node in ElementTree.parse(ROOT/'sitemap.xml').findall('.//{*}loc')]
assert len(urls)==len(set(urls)), 'Duplicate sitemap entries'
allowed={u for u,p in pages.items() if 'noindex' not in ''.join(p.values('meta','content',name='robots')).lower()}
assert allowed==set(urls), allowed.symmetric_difference(urls)
for url in allowed:
    assert pages[url].values('link','href',rel='canonical')==[url],url
langs={'en':SITE+'/', 'tr':SITE+'/tr/', 'x-default':SITE+'/'}
localized=['et','de','fr','ru','ar','pl','it','es']
langs.update({code:SITE+'/'+code+'/' for code in localized})
for url in set(langs.values()):
    page=pages[url]
    for lang,target in langs.items():
        assert page.values('link','href',rel='alternate',hreflang=lang)==[target],url
    assert page.values('meta','content',property='og:url')==[url]
    assert sum(tag=='h1' for tag,_ in page.elements)==1
    assert page.values('script','type',type='application/ld+json')
    ids={a['id'] for _,a in page.elements if 'id' in a}
    assert {'services','contact','coverage','how','corridors','quote-form'}<=ids
    links={urljoin(url,x).split('#')[0] for x in page.values('a','href')}
    assert len(page.values('a','data-code'))==52,url
    for code,dest in langs.items():
        if code!='x-default':
            assert dest in [urljoin(url,a) for a in page.values('a','href',hreflang=code)], (url,code)
    prefixes=tuple(SITE+'/'+code+'/' for code in ['tr']+localized)
    required = {u for u in allowed if not u.startswith(prefixes)}
    if url not in (SITE+'/',SITE+'/tr/'): continue
    if url == SITE+'/tr/':
        required = {SITE+'/tr/'+u[len(SITE)+1:] if SITE+'/tr/'+u[len(SITE)+1:] in allowed else u for u in required}
    assert not (required-links), (url,required-links)
for tr in sorted(u for u in allowed if u.startswith(SITE+'/tr/')):
    en = tr.replace(SITE+'/tr/',SITE+'/')
    for u in (en,tr):
        for lang,target in [('tr',tr),('en',en),('x-default',en)]:
            assert pages[u].values('link','href',rel='alternate',hreflang=lang)==[target],u
        assert sum(tag=='h1' for tag,_ in pages[u].elements)==1,u
for url,page in pages.items():
    for href in page.values('a','href'):
        link=urlsplit(urljoin(url,href))
        if link.netloc!='canxansa.com' or not link.fragment:continue
        dest=SITE+link.path
        if url in langs.values() or dest in langs.values():
            assert any(a.get('id')==link.fragment for _,a in pages[dest].elements),(url,href)
print(f'{len(pages)} pages, {len(allowed)} indexable. Language pairs and homepage links OK.')

for path in ['/','/about/','/estonia-turkey-freight/']:
    for u in [SITE+path,SITE+'/et'+path]:
        for lang,target in [('et',SITE+'/et'+path),('en',SITE+path),('x-default',SITE+path)]:
            assert pages[u].values('link','href',rel='alternate',hreflang=lang)==[target],u

for code in ['en','tr','de']:
    suffix=('/' if code=='en' else '/'+code+'/')+'germany-freight/'
    for language in ['en','tr','de']:
        target=('/' if language=='en' else '/'+language+'/')+'germany-freight/'
        assert pages[SITE+suffix].values('link','href',rel='alternate',hreflang=language)==[SITE+target]
for page in ROOT.rglob('*.html'):
    source=page.read_text()
    if '/home/language.js' in source:
        assert source.rfind('rel="alternate"') < source.index('/home/language.js'), page
