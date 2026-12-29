#!/usr/bin/env python3
"""Build the Azrim Studio blog from blog/posts/*.json.

Each JSON post has: slug, date (YYYY-MM-DD), category_en, category_hu, read_min,
title_en, desc_en, body_en (HTML), title_hu, desc_hu, body_hu (HTML).

Run from the repo root:  python3 tools/build_blog.py
It writes blog/<slug>/index.html (EN), blog/<slug>/hu/index.html (HU),
blog/<slug>/cover.jpg (if missing), blog/index.html, the homepage blog cards
between <!-- BLOG:START --> and <!-- BLOG:END -->, the Blog JSON-LD, and sitemap.xml.
"""
import glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://azrimstudio.com'
GA = '''<script async src="https://www.googletagmanager.com/gtag/js?id=G-X6B1VZHJMV"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-X6B1VZHJMV');</script>'''
MONTHS_EN = ['JANUARY', 'FEBRUARY', 'MARCH', 'APRIL', 'MAY', 'JUNE', 'JULY', 'AUGUST', 'SEPTEMBER', 'OCTOBER', 'NOVEMBER', 'DECEMBER']
MONTHS_HU = ['január', 'február', 'március', 'április', 'május', 'június', 'július', 'augusztus', 'szeptember', 'október', 'november', 'december']

CSS = '''
:root{--gold:#C9A84C;--gl:#E8C97A;--bg:#07070A;--bd:rgba(201,168,76,.15);--t:rgba(255,255,255,.88);--tm:rgba(255,255,255,.6)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--t);font-family:'Segoe UI',system-ui,-apple-system,sans-serif;line-height:1.75;font-size:18px}
a{color:var(--gold)}a:hover{color:var(--gl)}
.top{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;max-width:1100px;margin:0 auto;padding:24px 20px;border-bottom:1px solid var(--bd)}
.brand{display:flex;align-items:center;gap:12px;color:var(--t);text-decoration:none;font-weight:700;letter-spacing:3px;font-size:14px}
.mark{width:30px;height:30px;border:2px solid var(--gold);transform:rotate(45deg);display:inline-flex;align-items:center;justify-content:center}
.mark span{transform:rotate(-45deg);color:var(--gold);font-family:Georgia,serif;font-weight:700}
.nav{display:flex;gap:18px;font-size:14px;letter-spacing:1px;flex-wrap:wrap}.nav a{text-decoration:none}
main{max-width:760px;margin:0 auto;padding:48px 20px 80px}
.crumb{font-size:13px;letter-spacing:2px;color:var(--tm);text-transform:uppercase}.crumb a{text-decoration:none}
h1{font-family:Georgia,'Times New Roman',serif;font-weight:400;font-size:clamp(34px,6vw,54px);line-height:1.1;margin:18px 0 18px;color:#fff}
.meta{font-size:14px;color:var(--tm);letter-spacing:1px;display:flex;gap:14px;flex-wrap:wrap}
.cover{width:100%;height:auto;display:block;margin:32px 0;border:1px solid var(--bd)}
article h2{font-family:Georgia,serif;font-weight:400;font-size:30px;color:#fff;margin:44px 0 12px;line-height:1.25}
article p{margin:0 0 18px}article strong{color:#fff}
.cta{margin:48px 0 0;padding:28px;border:1px solid var(--gold);background:rgba(201,168,76,.05)}
.cta b{display:block;font-family:Georgia,serif;font-weight:400;font-size:24px;color:#fff;margin-bottom:8px}
.btn{display:inline-block;margin-top:14px;padding:12px 22px;background:var(--gold);color:#07070A;text-decoration:none;font-weight:700;letter-spacing:1px;font-size:14px}
.btn:hover{background:var(--gl);color:#07070A}
.list{display:grid;gap:20px;margin-top:32px}
.card{display:block;border:1px solid var(--bd);text-decoration:none;color:inherit;overflow:hidden}
.card:hover{border-color:var(--gold)}
.card img{width:100%;height:auto;display:block}
.card div{padding:20px}.card h2{margin:6px 0 8px;font-size:24px}.card p{margin:0;color:var(--tm);font-size:16px}
footer{border-top:1px solid var(--bd);text-align:center;padding:28px 20px;font-size:13px;color:var(--tm)}
'''


FAVICON = '<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="96x96" href="/favicon-96.png"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#07070A">'


def full_title(title):
    # keep titles short enough for search results; add the brand only when it fits
    return title if len(title) > 50 or 'Azrim' in title else f'{title} | Azrim Studio'


def head(title, desc, url, lang, alternates, image, extra='', og_type='article', robots=''):
    alt = ''.join(f'<link rel="alternate" hreflang="{l}" href="{u}">' for l, u in alternates)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title(title))}</title>
<meta name="description" content="{html.escape(desc)}">
{f'<meta name="robots" content="{robots}">' if robots else ''}
<link rel="canonical" href="{url}">
{alt}
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="{'hu_HU' if lang == 'hu' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if lang == 'hu' else 'hu_HU'}">
<meta property="og:site_name" content="Azrim Studio">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
{FAVICON}
{GA}
{extra}
<style>{CSS}</style>
</head>
<body>
{NAV_HU if lang == 'hu' else NAV_EN}
'''


NAV_EN = '<header class="top"><a class="brand" href="/"><span class="mark"><span>A</span></span>AZRIM STUDIO</a>\n<nav class="nav"><a href="/#services">Services</a><a href="/work/">Work</a><a href="/about/">About</a><a href="/blog/">Blog</a><a href="/#contact">Contact</a></nav></header>'
NAV_HU = '<header class="top"><a class="brand" href="/hu/"><span class="mark"><span>A</span></span>AZRIM STUDIO</a>\n<nav class="nav"><a href="/hu/#services">Szolgáltatások</a><a href="/hu/munkaink/">Munkáink</a><a href="/hu/rolunk/">Rólunk</a><a href="/hu/blog/">Blog</a><a href="/hu/#contact">Kapcsolat</a></nav></header>'
FOOT_HU = ('<footer><div style="margin-bottom:10px"><a href="/hu/arculattervezes-budapest/">Arculattervezés</a> · <a href="/hu/logotervezes-budapest/">Logótervezés</a> · '
           '<a href="/hu/csomagolastervezes-budapest/">Csomagolástervezés</a> · <a href="/hu/grafikai-tervezes-budapest/">Grafikai tervezés</a> · <a href="/hu/menutervezes-budapest/">Étlaptervezés</a> · '
           '<a href="/hu/kozossegi-media-kezeles-budapest/">Közösségimédia-kezelés</a> · <a href="/hu/weboldal-keszites-budapest/">Weboldal-készítés</a></div>'
           '<div style="margin-bottom:10px"><a href="/hu/munkaink/">Munkáink</a> · <a href="/hu/rolunk/">Rólunk</a> · <a href="/hu/blog/">Blog</a> · <a href="/">English</a></div>'
           '© 2026 Azrim Studio · Lechner Ödön fasor 1, 1095 Budapest · <a href="mailto:alireza@azrimstudio.com">alireza@azrimstudio.com</a> · <a href="https://wa.me/36705738870">+36 70 573 8870</a> · <a href="https://www.instagram.com/azrimstudio_bp">Instagram</a></footer>\n</body>\n</html>\n')
FOOT = ('<footer><div style="margin-bottom:10px"><a href="/branding-budapest/">Brand identity</a> · <a href="/logo-design-budapest/">Logo design</a> · '
        '<a href="/packaging-design-budapest/">Packaging design</a> · <a href="/graphic-design-budapest/">Graphic design</a> · <a href="/menu-design-budapest/">Menu design</a> · '
        '<a href="/social-media-management-budapest/">Social media management</a> · <a href="/web-design-budapest/">Web design</a></div>'
        '<div style="margin-bottom:10px">International: <a href="/remote-design-studio/">Remote design studio</a> · <a href="/eu-market-entry-packaging-design/">EU market entry packaging</a> · <a href="/arabic-persian-bilingual-branding/">Arabic &amp; Persian bilingual branding</a></div><div style="margin-bottom:10px"><a href="/work/">Work</a> · <a href="/about/">About</a> · <a href="/blog/">Blog</a> · <a href="/hu/">Magyarul</a></div>'
        '© 2026 Azrim Studio · Lechner Ödön fasor 1, 1095 Budapest · <a href="mailto:alireza@azrimstudio.com">alireza@azrimstudio.com</a> · <a href="https://wa.me/36705738870">+36 70 573 8870</a> · <a href="https://www.instagram.com/azrimstudio_bp">Instagram</a></footer>\n</body>\n</html>\n')


def fmt_date(d, lang):
    y, m, dd = map(int, d.split('-'))
    return f'{y}. {MONTHS_HU[m-1]} {dd}.' if lang == 'hu' else f'{dd} {MONTHS_EN[m-1].title()} {y}'


def post_page(p, lang):
    slug = p['slug']
    en_url = f'{SITE}/blog/{slug}/'
    hu_url = f'{SITE}/blog/{slug}/hu/'
    url = hu_url if lang == 'hu' else en_url
    t, d, body, cat = (p['title_hu'], p['desc_hu'], p['body_hu'], p['category_hu']) if lang == 'hu' else (p['title_en'], p['desc_en'], p['body_en'], p['category_en'])
    img = f'{SITE}/blog/{slug}/cover.jpg'
    ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": t, "description": d,
           "datePublished": p['date'], "dateModified": p.get('updated', p['date']), "inLanguage": lang,
           "image": {"@type": "ImageObject", "url": img, "width": 1200, "height": 630}, "mainEntityOfPage": url,
           "articleSection": cat, "wordCount": len(re.sub('<[^>]+>', ' ', body).split()),
           "author": {"@type": "Person", "@id": f"{SITE}/about/#alireza", "name": "Alireza Mirzahosseini", "url": f"{SITE}/about/"},
           "publisher": {"@type": "Organization", "@id": f"{SITE}/#agency", "name": "Azrim Studio", "url": f"{SITE}/",
                         "logo": {"@type": "ImageObject", "url": f"{SITE}/img/logo-512.png"}}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Azrim Studio", "item": SITE + ('/hu/' if lang == 'hu' else '/')},
              {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + ('/hu/blog/' if lang == 'hu' else '/blog/')},
              {"@type": "ListItem", "position": 3, "name": t, "item": url}]}]
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    other = ('English', en_url) if lang == 'hu' else ('Magyarul', hu_url)
    cta = ('<div class="cta"><b>Szeretnél egy külső szemet a márkádra?</b>Írj nekünk – megmondjuk, mit látunk elsőként.<br><a class="btn" href="https://wa.me/36705738870">Írj WhatsAppon</a></div>'
           if lang == 'hu' else
           '<div class="cta"><b>Want a second pair of eyes on your brand?</b>Send us a message — we’ll tell you what we notice first.<br><a class="btn" href="https://wa.me/36705738870">Message us on WhatsApp</a></div>')
    crumb = 'Blog' if lang == 'en' else 'Blog'
    return (head(t, d, url, lang, [('en', en_url), ('hu', hu_url), ('x-default', en_url)], img, extra) +
            f'''<main>
<div class="crumb"><a href="{'/hu/blog/' if lang == 'hu' else '/blog/'}">{crumb}</a> · {html.escape(cat)}</div>
<h1>{html.escape(t)}</h1>
<div class="meta"><span>{fmt_date(p['date'], lang)}</span><span>{p['read_min']} {'perc olvasás' if lang == 'hu' else 'min read'}</span><a href="{'/hu/rolunk/' if lang == 'hu' else '/about/'}" rel="author">Alireza Mirzahosseini</a><a href="{other[1]}" hreflang="{'en' if lang == 'hu' else 'hu'}">{other[0]}</a></div>
<img class="cover" src="/blog/{slug}/cover.jpg" alt="{html.escape(t)}" width="1200" height="630">
<article>
{body}
</article>
{cta}
{related_services(p, lang)}
</main>
''' + (FOOT_HU if lang == 'hu' else FOOT))


SERVICE_FOR_CAT = {'brand strategy': ['branding', 'logo'], 'branding': ['branding', 'logo'], 'logo': ['logo', 'branding'],
                   'packaging': ['packaging', 'branding'], 'print design': ['graphic', 'branding'], 'graphic design': ['graphic', 'branding'],
                   'signage': ['graphic', 'branding'], 'menu design': ['menu', 'graphic'], 'local seo': ['web', 'social'],
                   'social media': ['social', 'graphic'], 'web design': ['web', 'branding']}


def related_services(p, lang):
    """Two service links under every article, chosen from the post's 'services' list or its category."""
    import build_pages
    items = {i['key']: i for i in build_pages.load()}
    keys = p.get('services') or SERVICE_FOR_CAT.get(p.get('category_en', '').lower(), ['branding', 'graphic'])
    keys = [k for k in dict.fromkeys(keys) if k in items][:2]
    if not keys:
        return ''
    label = 'Kapcsolódó szolgáltatások' if lang == 'hu' else 'Related services'
    links = ''.join(f'<a href="{items[k][lang]["path"]}" style="border:1px solid var(--bd);padding:10px 14px;text-decoration:none">{html.escape(items[k][lang]["title"])}</a>' for k in keys)
    return f'<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:32px;font-size:15px"><span style="color:var(--tm);align-self:center">{label}:</span>{links}</div>'


def list_page(posts, lang='en'):
    hu = lang == 'hu'
    def card(p):
        t, d, cat = (p['title_hu'], p['desc_hu'], p['category_hu']) if hu else (p['title_en'], p['desc_en'], p['category_en'])
        href = f"/blog/{p['slug']}/hu/" if hu else f"/blog/{p['slug']}/"
        return (f'<a class="card" href="{href}"><img src="/blog/{p["slug"]}/cover.jpg" alt="{html.escape(t, quote=True)}" width="1200" height="630" loading="lazy">'
                f'<div><div class="crumb">{html.escape(cat)} · {fmt_date(p["date"], lang)}</div><h2>{html.escape(t)}</h2><p>{html.escape(d)}</p></div></a>')
    cards = ''.join(card(p) for p in posts)
    en_u, hu_u = f'{SITE}/blog/', f'{SITE}/hu/blog/'
    alts = [('en', en_u), ('hu', hu_u), ('x-default', en_u)]
    if hu:
        title, desc = 'Blog – arculat, grafika és közösségi média kisvállalkozásoknak', 'Gyakorlati tanácsok arculatról, grafikáról, weboldalról és közösségi médiáról kisvállalkozásoknak – az Azrim Studio blogja.'
        intro = 'Gyakorlati tanácsok arculatról, grafikáról és közösségi médiáról kisvállalkozásoknak. Rendszeresen új cikkekkel.'
    else:
        title, desc = 'Blog — branding, design & social media advice', 'Practical branding, graphic design, website and social media advice for small businesses, from Azrim Studio in Budapest.'
        intro = 'Practical branding, design and social media advice for small businesses, with new articles regularly.'
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Azrim Studio Blog", "url": hu_u if hu else en_u, "inLanguage": lang,
          "publisher": {"@id": f"{SITE}/#agency"},
          "blogPost": [{"@type": "BlogPosting", "headline": p['title_hu'] if hu else p['title_en'], "datePublished": p['date'],
                        "url": f"{SITE}/blog/{p['slug']}/" + ('hu/' if hu else '')} for p in posts]}
    extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'
    return (head(title, desc, hu_u if hu else en_u, lang, alts, f'{SITE}/og.jpg', extra, og_type='website') +
            f'<main><div class="crumb"><a href="{"/hu/" if hu else "/"}" style="text-decoration:none">Azrim Studio</a></div><h1>Blog</h1><p style="color:var(--tm)">{intro}</p><div class="list">{cards}</div></main>\n' + (FOOT_HU if hu else FOOT))


def cover(p, path):
    from playwright.sync_api import sync_playwright
    t = html.escape(p['title_en'])
    page = f'''<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}
.c{{width:1200px;height:630px;background:#1C1C1E;color:#F5F5F0;position:relative;overflow:hidden;padding:64px 80px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between;font-family:'DejaVu Sans',sans-serif}}
.r{{position:absolute;right:-200px;top:-200px;width:600px;height:600px;border:2px solid #C9A84C;border-radius:50%;opacity:.35}}
.k{{font-family:'DejaVu Sans Mono',monospace;letter-spacing:4px;font-size:18px;color:#C9A84C;text-align:right;position:relative}}
h1{{margin:0;font-family:'DejaVu Serif',Georgia,serif;font-weight:400;font-size:58px;line-height:1.12;max-width:980px;position:relative}}
.f{{display:flex;justify-content:space-between;font-size:20px;color:#CFCBC0}}</style></head><body><div class="c"><div class="r"></div>
<div class="k">AZRIM STUDIO · {html.escape(p['category_en'].upper())}</div><h1>{t}</h1><div class="f"><span>Blog · {fmt_date(p['date'], 'en')}</span><b style="color:#fff">azrimstudio.com/blog</b></div></div></body></html>'''
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={'width': 1200, 'height': 630})
        pg.set_content(page)
        pg.screenshot(path=path, type='jpeg', quality=88)
        b.close()


def homepage_cards(posts):
    out = []
    for i, p in enumerate(posts[:3]):
        y, m, _ = p['date'].split('-')
        dt = f'{MONTHS_EN[int(m)-1]} {y}'
        te, th = html.escape(p['title_en'], quote=True), html.escape(p['title_hu'], quote=True)
        de, dh = html.escape(p['desc_en'], quote=True), html.escape(p['desc_hu'], quote=True)
        out.append(f'''
      <a class="blog-card rv d{i+1}" href="/blog/{p['slug']}/">
        <div class="blog-img">
          <img src="/blog/{p['slug']}/cover.jpg" alt="{te}" loading="lazy">
          <span class="blog-cat">{html.escape(p['category_en'])}</span>
        </div>
        <div class="blog-body">
          <div class="blog-date">{dt}</div>
          <h3 class="blog-title" data-en="{te}" data-hu="{th}" data-fa="{te}" data-ar="{te}">{te}</h3>
          <p class="blog-excerpt" data-en="{de}" data-hu="{dh}" data-fa="{de}" data-ar="{de}">{de}</p>
          <span class="blog-read" data-en="READ MORE →" data-hu="TOVÁBB OLVASOM →" data-fa="← ادامه مطلب" data-ar="← اقرأ المزيد">READ MORE →</span>
        </div>
      </a>''')
    out.append('''
      <a class="blog-card rv" href="/blog/" style="display:flex;align-items:center;justify-content:center;min-height:200px">
        <span class="blog-read" data-en="ALL ARTICLES →" data-hu="ÖSSZES CIKK →" data-fa="← همهٔ مقالات" data-ar="← جميع المقالات">ALL ARTICLES →</span>
      </a>''')
    return ''.join(out) + '\n'


def main():
    posts = []
    for f in glob.glob(os.path.join(ROOT, 'blog', 'posts', '*.json')):
        posts.append(json.load(open(f, encoding='utf-8')))
    posts.sort(key=lambda p: p['date'], reverse=True)
    for p in posts:
        d = os.path.join(ROOT, 'blog', p['slug'])
        os.makedirs(os.path.join(d, 'hu'), exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(post_page(p, 'en'))
        open(os.path.join(d, 'hu', 'index.html'), 'w', encoding='utf-8').write(post_page(p, 'hu'))
        cp = os.path.join(d, 'cover.jpg')
        if not os.path.exists(cp):
            cover(p, cp)
    open(os.path.join(ROOT, 'blog', 'index.html'), 'w', encoding='utf-8').write(list_page(posts))
    os.makedirs(os.path.join(ROOT, 'hu', 'blog'), exist_ok=True)
    open(os.path.join(ROOT, 'hu', 'blog', 'index.html'), 'w', encoding='utf-8').write(list_page(posts, 'hu'))

    ip = os.path.join(ROOT, 'index.html')
    s = open(ip, encoding='utf-8').read()
    s, n = re.subn(r'(<!-- BLOG:START -->).*?(<!-- BLOG:END -->)', lambda m: m.group(1) + homepage_cards(posts) + '      ' + m.group(2), s, flags=re.S)
    if n != 1:
        sys.exit('BLOG markers not found in index.html')
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Azrim Studio Blog", "url": f"{SITE}/blog/",
          "description": "Branding, design and social media advice for small businesses from Azrim Studio Budapest",
          "blogPost": [{"@type": "BlogPosting", "headline": p['title_en'], "datePublished": p['date'], "url": f"{SITE}/blog/{p['slug']}/",
                        "author": {"@type": "Person", "name": "Alireza Mirzahosseini"}} for p in posts[:10]]}
    s, n = re.subn(r'<script type="application/ld\+json">\{"@context": ?"https://schema.org", ?"@type": ?"Blog".*?</script>',
                   lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + '</script>', s, flags=re.S)
    if n != 1:
        sys.exit('Blog JSON-LD not found in index.html')
    open(ip, 'w', encoding='utf-8').write(s)

    import build_pages, build_site
    latest = posts[0]['date'] if posts else date.today().isoformat()
    def alt_pair(en, hu):
        return f'    <xhtml:link rel="alternate" hreflang="en" href="{en}"/>\n    <xhtml:link rel="alternate" hreflang="hu" href="{hu}"/>\n    <xhtml:link rel="alternate" hreflang="x-default" href="{en}"/>'
    def entry(u, lastmod, en, hu, extra=''):
        return f'  <url>\n    <loc>{u}</loc>\n    <lastmod>{lastmod}</lastmod>\n{extra}{alt_pair(en, hu)}\n  </url>'
    urls = []
    home_mod = max(latest, build_site.HOME_UPDATED)
    for u in (f'{SITE}/', f'{SITE}/hu/'):
        urls.append(entry(u, home_mod, SITE + '/', SITE + '/hu/'))
    for it in build_pages.load():
        en, hu = SITE + it['en']['path'], SITE + it['hu']['path']
        for u in (en, hu):
            urls.append(entry(u, it.get('updated', latest), en, hu))
    for en, hu, mod in build_site.urls():
        for u in (en, hu):
            urls.append(entry(u, mod, en, hu))
    for u in (f'{SITE}/blog/', f'{SITE}/hu/blog/'):
        urls.append(entry(u, latest, f'{SITE}/blog/', f'{SITE}/hu/blog/'))
    for p in posts:
        en, hu = f'{SITE}/blog/{p["slug"]}/', f'{SITE}/blog/{p["slug"]}/hu/'
        img = f'    <image:image><image:loc>{SITE}/blog/{p["slug"]}/cover.jpg</image:loc></image:image>\n'
        for u in (en, hu):
            urls.append(entry(u, p.get('updated', p['date']), en, hu, img))
    for u, mod in build_site.single_urls():
        urls.append(f'  <url>\n    <loc>{u}</loc>\n    <lastmod>{mod}</lastmod>\n  </url>')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<!-- Azrim Studio XML sitemap: every public, indexable page in English and Hungarian. Plain-text guide for AI assistants: https://azrimstudio.com/llms.txt -->\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n        xmlns:xhtml="http://www.w3.org/1999/xhtml"\n        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + '\n'.join(urls) + '\n</urlset>\n')
    print(f'built {len(posts)} post(s)')
    build_pages.main()
    build_site.main(posts)
    import build_hu
    build_hu.main()
    build_site.after_all(posts)


if __name__ == '__main__':
    main()
