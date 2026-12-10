#!/usr/bin/env python3
"""Build the service landing pages (EN + HU) from pages/services.json.

Run from the repo root: python3 tools/build_pages.py  (build_blog.py calls it too).
"""
import html, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_blog import head, FOOT, FOOT_HU, SITE, ROOT  # noqa: E402

PAGE_CSS = '''<style>
.kicker{font-size:13px;letter-spacing:2px;color:var(--gold);text-transform:uppercase}
.lead{font-size:21px;color:#fff;line-height:1.6;margin:0 0 8px}
article ul{padding-left:20px;margin:0 0 18px}article li{margin-bottom:8px}
.faq details{border-top:1px solid var(--bd);padding:14px 0}.faq details:last-child{border-bottom:1px solid var(--bd)}
.faq summary{cursor:pointer;color:#fff;font-weight:600;list-style-position:outside}
.faq p{margin:10px 0 0;color:var(--tm)}
.related{display:flex;gap:12px;flex-wrap:wrap;margin-top:40px;font-size:15px}
.related a{border:1px solid var(--bd);padding:10px 14px;text-decoration:none}.related a:hover{border-color:var(--gold)}
.gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px;margin:8px 0 24px}
.gal figure{margin:0;border:1px solid var(--bd)}.gal img{width:100%;height:220px;object-fit:cover;display:block}
.gal figcaption{font-size:13px;color:var(--tm);padding:8px 10px;line-height:1.4}
.reads{list-style:none;padding:0}.reads li{margin:0 0 10px}
.btn2{display:inline-block;margin:14px 0 0 10px;padding:11px 20px;border:1px solid var(--gold);text-decoration:none;font-weight:700;letter-spacing:1px;font-size:14px}
</style>'''

LABELS = {
    'en': {'work': 'Selected work', 'reads': 'Useful reading', 'faq': 'Questions', 'contact': 'Contact form', 'wa': 'WhatsApp us', 'more': 'Other services', 'home': '/', 'blog': 'Read the blog',
           'cta_text': 'Tell us what you need — we’ll get back to you as soon as we can.', 'other': ('Magyarul', 'hu')},
    'hu': {'work': 'Válogatott munkák', 'reads': 'Hasznos olvasnivaló', 'faq': 'Gyakori kérdések', 'contact': 'Kapcsolati űrlap', 'wa': 'Írj WhatsAppon', 'more': 'További szolgáltatások', 'home': '/hu/', 'blog': 'Blog',
           'cta_text': 'Írd meg, mire van szükséged – hamarosan jelentkezünk.', 'other': ('English', 'en')},
}


def img_tag(file_id, alt, sizes='(max-width:760px) 92vw, 240px'):
    """Portfolio image with a 720px variant for small screens."""
    from PIL import Image
    src = f'/img/p/{file_id}.webp'
    w, h = Image.open(os.path.join(ROOT, 'img', 'p', file_id + '.webp')).size
    parts = [f'/img/p/w{v}/{file_id}.webp {v}w' for v in (400, 720) if os.path.exists(os.path.join(ROOT, 'img', 'p', f'w{v}', file_id + '.webp'))]
    srcset = f' srcset="{", ".join(parts + [f"{src} {w}w"])}" sizes="{sizes}"' if parts else ''
    return f'<img src="{src}"{srcset} alt="{html.escape(alt, quote=True)}" width="{w}" height="{h}" loading="lazy" decoding="async">'


def post_titles():
    import glob
    out = {}
    for f in glob.glob(os.path.join(ROOT, 'blog', 'posts', '*.json')):
        p = json.load(open(f, encoding='utf-8'))
        out[p['slug']] = p
    return out


def page(item, lang, all_items):
    d = item[lang]
    o = item['hu' if lang == 'en' else 'en']
    L = LABELS[lang]
    url = SITE + d['path']
    en_url, hu_url = SITE + item['en']['path'], SITE + item['hu']['path']
    ld = [
        {"@context": "https://schema.org", "@type": "Service", "name": d['title'], "description": d['desc'], "url": url,
         "inLanguage": lang, "serviceType": item['en']['title'].replace(' in Budapest', ''),
         "areaServed": [{"@type": "City", "name": "Budapest"}, {"@type": "Country", "name": "Hungary"}],
         "availableLanguage": ["en", "hu", "fa", "ar"],
         "provider": {"@type": "MarketingAgency", "@id": f"{SITE}/#agency", "name": "Azrim Studio", "url": f"{SITE}/"}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d['faq']]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Azrim Studio", "item": SITE + L['home']},
            {"@type": "ListItem", "position": 2, "name": d['title'], "item": url}]},
    ]
    extra = PAGE_CSS + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + '</script>'
    faq = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in d['faq'])
    related = ''.join(f'<a href="{x[lang]["path"]}">{html.escape(x[lang]["title"])}</a>' for x in all_items if x is not item)
    contact = L['home'] + '#contact'
    gallery = ''
    if item.get('gallery'):
        figs = ''.join(f'<figure>{img_tag(g[0], g[2] if lang == "hu" else g[1])}<figcaption>{html.escape(g[2] if lang == "hu" else g[1])}</figcaption></figure>' for g in item['gallery'])
        gallery = f'<h2>{L["work"]}</h2><div class="gal">{figs}</div>'
    reads = ''
    if item.get('posts'):
        pt = post_titles()
        lis = ''.join(f'<li><a href="/blog/{sl}/{"hu/" if lang == "hu" else ""}">{html.escape(pt[sl]["title_hu" if lang == "hu" else "title_en"])}</a></li>' for sl in item['posts'] if sl in pt)
        reads = f'<h2>{L["reads"]}</h2><ul class="reads">{lis}</ul>' if lis else ''
    body = f'''<main>
<div class="kicker"><a href="{L['home']}" style="text-decoration:none">Azrim Studio</a> · {html.escape(d['kicker'])}</div>
<h1>{html.escape(d['title'])}</h1>
<div class="meta"><a href="{o['path']}" hreflang="{L['other'][1]}">{L['other'][0]}</a></div>
<p class="lead" style="margin-top:24px">{html.escape(d['lead'])}</p>
<article>
{d['body']}
{gallery}
{reads}
<h2>{L['faq']}</h2>
<div class="faq">{faq}</div>
</article>
<div class="cta"><b>{html.escape(d['cta'])}</b>{L['cta_text']}<br><a class="btn" href="https://wa.me/36705738870">{L['wa']}</a><a class="btn2" href="{contact}">{L['contact']}</a></div>
<div class="related"><span style="color:var(--tm);align-self:center">{L['more']}:</span>{related}<a href="{'/hu/blog/' if lang == 'hu' else '/blog/'}">{L['blog']}</a></div>
</main>
'''
    return head(d['title'], d['desc'], url, lang, [('en', en_url), ('hu', hu_url), ('x-default', en_url)], f'{SITE}/og.jpg', extra, og_type='website') + body + (FOOT_HU if lang == 'hu' else FOOT)


def load():
    p = os.path.join(ROOT, 'pages', 'services.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []


def urls():
    """(en_url, hu_url) pairs for the sitemap."""
    return [(SITE + i['en']['path'], SITE + i['hu']['path']) for i in load()]


def main():
    items = load()
    for it in items:
        for lang in ('en', 'hu'):
            d = os.path.join(ROOT, it[lang]['path'].strip('/'))
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(it, lang, items))
    print(f'built {len(items)} service page pair(s)')


if __name__ == '__main__':
    main()
