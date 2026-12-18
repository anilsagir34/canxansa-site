"""Render European guides after network.py and localize.py."""
import json
import re
from html import escape
from pathlib import Path


def inline(text):
    text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', escape(text, quote=False))
    return re.sub(r'\[(.*?)\]\((/[^)]+)\)', r'<a href="\2">\1</a>', text)


def faq(rows):
    schema = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': []}
    body = '<div class="et-info"><h2>FAQ</h2>\n'
    for question, answer in rows:
        schema['mainEntity'].append({'@type': 'Question', 'name': question,
                                     'acceptedAnswer': {'@type': 'Answer', 'text': answer}})
        body += f'<h3>{inline(question)}</h3><p>{inline(answer)}</p>\n'
    return body + '</div>', json.dumps(schema, ensure_ascii=False)


def guide(home, data, lang, questions):
    head = home[:home.index('<main>')]
    header = home[home.index('<header>'):home.index('</header>')+9]
    header = re.sub(r'<div class="group"><button class="opener" aria-expanded="false"><span data-en="Services">(.*?)</span>.*?</div></div>',
                    r'<a href="#services">\1</a>', header, flags=re.S)
    header = header.replace('href="#top"', f'href="/{lang}/"').replace('href="#', f'href="/{lang}/#').replace(f'href="/{lang}/#reach"', 'href="#reach"')
    footer = home[home.index('<footer id="contact">'):]
    footer = re.sub('href="#(coverage|how)"', rf'href="/{lang}/#\1"', footer)
    title, text, button, link = data['cta']
    routes = data['routesHeading']
    action = f'<button class="btn" data-quote>{escape(button)} <i data-icon="arrow"></i></button>'
    body = f'''<main class="guide"><section class="hero" id="top">
<div class="scene"><img class="visible" src="/home/img/road.webp" alt="" fetchpriority="high"></div>{header}
<div class="copy"><div class="label">{escape(data["title"].split("|")[0])}</div>
<h1>{escape(data["heading"])}</h1><p>{inline(data["intro"])}</p>
<div class="ctas">{action}<a class="btn outline" href="#destinations">{routes}</a></div></div>
</section><section class="block" id="destinations"><h2>{routes}</h2>
<div class="route-grid">
'''
    for name, description, label in data['routes']:
        endpoints = name.split(' → ')
        attrs = ''
        if len(endpoints) > 1:
            origin = endpoints[0].split(': ')[-1].removeprefix('Aérien ').removeprefix('Lotniczy ')
            destination = endpoints[-1].split(' (')[0]
            attrs = f' data-from="{escape(origin)}" data-to="{escape(destination)}"'
        body += f'<article><h3>{escape(name)}</h3><p>{inline(description)}</p><button data-quote{attrs}>{escape(label)} <i data-icon="arrow"></i></button></article>\n'
    body += f'</div><div class="et-info"><h2>{data["modesHeading"]}</h2>\n'
    for name, description in data['modes']:
        body += f'<h3>{escape(name)}</h3><p>{inline(description)}</p>\n'
    body += f'</div><div class="et-info"><h2>{data["customsHeading"]}</h2>\n'
    body += ''.join(f'<p>{inline(line)}</p>\n' for line in data['customs'])
    return head + body + f'''</div>{questions}
<div class="et-info"><h2>{escape(title)}</h2><p>{inline(text)}</p>
<div class="ctas">{action}{inline(link)}</div></div></section></main>''' + footer


def clean(source):
    source = source.replace(chr(8212), '–')
    return re.sub(r'<small>LOGISTICS</small>|<span [^>]*>LOGISTICS</span>', '', source)


def build(page, site, metadata):
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    clusters = {}
    for path in data['pages']:
        lang, slug = path.strip('/').split('/')
        base = '/' + slug + '/'
        clusters.setdefault(base, {'en': base, 'tr': '/tr'+base})[lang] = path

    for lang, (heading, anchors) in data['homes'].items():
        p = page(lang)
        source = re.sub('<section class="block split corridor-links">.*?</section>\n', '', p.read_text(), flags=re.S)
        block = f'<section class="block split corridor-links"><h2>{heading}</h2><div class="lanes">\n'
        block += '\n'.join(anchors) + '\n</div></section>\n'
        for links in clusters.values():
            if lang in links:
                source = source.replace(f'href="{links["en"]}"', f'href="{links[lang]}"')
        source = re.sub('<p class="et-help">[^<]*</p>\n(?=<div class="atlas">)', '', source)
        p.write_text(clean(source.replace('<section id="coverage"', block+'<section id="coverage"')))

    for base, links in clusters.items():
        tags = ''.join(f'<link rel="alternate" hreflang="{code}" href="{site}{url}">\n'
                       for code, url in {**links, 'x-default': base}.items())
        for lang, path in links.items():
            p = page(path)
            info = data['pages'].get(path)
            if info and 'title' in info:
                questions, schema = faq(info['faq'])
                source = guide(page(lang).read_text(), info, lang, questions)
                service = {'@context': 'https://schema.org', '@type': 'Service', 'url': site+path,
                           'name': info['title'], 'description': info['description'],
                           'provider': {'@type': 'Organization', 'name': 'CANXANSA OÜ', '@id': site+'/#organization'}}
                source = metadata(source, path, info['title'], info['description'], service)
            else:
                source = p.read_text()
                if info:
                    questions, schema = faq(info['faq'])
                    related = '<div class="et-info"><h2>Weitere Verbindungen</h2><ul>'
                    related += ''.join('<li>'+inline(x)+'</li>' for x in info['related'])+'</ul></div>'
                    source = re.sub(r'<!-- connections -->.*?(?=</section></main>)', '', source, flags=re.S)
                    source = source.replace('</section></main>', '<!-- connections -->'+related+questions+'</section></main>')
            if info:
                menu = re.search(r'<div class="drop"><a lang="en".*?</div>', page(links['tr']).read_text())[0]
                source = re.sub(r'<div class="drop"><a lang="en".*?</div>', lambda _: menu, source)
                source = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>\n', '', source)
                source = source.replace('</head>', f'<script type="application/ld+json">{schema}</script>\n</head>')
            source = re.sub(r'<link [^>]*rel="alternate"[^>]*>\n?', '', source)
            source = source.replace('<script src="/home/language.js"', tags+'<script src="/home/language.js"')
            # Keep the site's homepage fallbacks for languages without a guide.
            for code, target in links.items():
                source = re.sub(f'(<a [^>]*hreflang="{code}" href=")[^"]*(">[^<]*)(?:<small>.*?</small>)?</a>',
                                lambda m: m[1]+target+m[2].rstrip()+'</a>', source)
            p.parent.mkdir(exist_ok=True)
            p.write_text(clean(source))
    return data['pages']
