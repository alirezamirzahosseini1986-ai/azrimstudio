#!/usr/bin/env python3
"""Build the About, Work, 404 pages, llms.txt and the Markdown copies of every public page.

build_blog.py calls main(posts) before build_hu.py and after_all(posts) at the very end,
so a normal weekly blog build keeps everything here up to date.
Run alone with: python3 tools/build_site.py
"""
import glob, html, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_blog import head, FOOT, FOOT_HU, SITE, ROOT  # noqa: E402
import build_pages
import build_cases
import build_intl  # noqa: E402

HOME_UPDATED = '2026-12-10'   # change when the homepage itself is edited
ABOUT_UPDATED = '2026-12-10'
WORK_UPDATED = '2026-12-10'

CSS = '''<style>
.kicker{font-size:13px;letter-spacing:2px;color:var(--gold);text-transform:uppercase}
.lead{font-size:21px;color:#fff;line-height:1.6;margin:24px 0 8px}
article ul{padding-left:20px}article li{margin-bottom:8px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:28px 0}
.facts div{border:1px solid var(--bd);padding:16px}.facts b{display:block;font-family:Georgia,serif;font-size:34px;font-weight:400;color:var(--gold)}
.facts span{font-size:14px;color:var(--tm)}
.portrait{float:right;width:220px;height:auto;margin:6px 0 16px 24px;border:1px solid var(--bd)}
@media(max-width:640px){.portrait{float:none;width:100%;margin:0 0 20px}}
.works{display:grid;gap:22px;margin-top:28px}
.work{display:grid;grid-template-columns:240px 1fr;gap:20px;border:1px solid var(--bd);padding:16px}
.work img{width:240px;height:240px;object-fit:cover;display:block}
.work h2{font-family:Georgia,serif;font-weight:400;font-size:24px;color:#fff;margin:4px 0 8px}
.work p{margin:0 0 8px}.work .tags{font-size:13px;letter-spacing:1px;color:var(--gold);text-transform:uppercase}
@media(max-width:640px){.work{grid-template-columns:1fr}.work img{width:100%;height:auto}}
</style>'''

AWARDS = [
    ('2009', 'Best Graphic Designer of the Year — National Graphic Design Competition, Iran',
     'az év grafikusa – országos grafikai tervezőverseny, Irán'),
    ('2012', '1st place, Best Creative Packaging (stationery products) — Malaysia Packaging Exhibition',
     '1. hely, legjobb kreatív csomagolás (írószerek) – malajziai csomagolási kiállítás'),
    ('2014', '2nd place, Best Graphic Design & Creativity in Advertising (organic food branding) — Dubai International Exhibition',
     '2. hely, legjobb grafikai tervezés és kreativitás a reklámban (bioélelmiszer-márkázás) – dubaji nemzetközi kiállítás'),
]

# Portfolio entries: (image id, EN title, HU title, client/place, EN text, HU text, EN tags, HU tags)
WORKS = [
    ('1lC3rrKiIECE0PUguiW79o7gvyqYg3V0k', 'Organic food brand — EU launch', 'Bioélelmiszer-márka – uniós piacra lépés', 'New Way Group Kft. · Budapest',
     'Branding and visual identity for 17 organic food products prepared for France, Germany and Sweden, including packaging and launch materials.',
     'Arculat és vizuális identitás 17 bioélelmiszer-termékhez, Franciaországba, Németországba és Svédországba – csomagolással és bevezető anyagokkal.',
     'Packaging · Brand identity · EU market', 'Csomagolás · Arculat · Uniós piac'),
    ('1IH4KTEUbDfRFr_7o5sWucNozpPfmJiHM', 'Luxury fashion brand identity', 'Luxus divatmárka arculata', 'Turanna Fashion · Azerbaijan|Turanna Fashion · Azerbajdzsán',
     'A complete identity built from scratch — logo, packaging, catalogues and video campaigns for a luxury label.',
     'Teljes arculat a nulláról – logó, csomagolás, katalógusok és videókampányok egy luxus divatmárkának.',
     'Logo · Packaging · Video', 'Logó · Csomagolás · Videó'),
    ('1zsPvIaHVDWI5hvJk_5-eJ-qYuMIGQt-L', 'Marketing, web and automation', 'Marketing, web és automatizálás', 'Arádi Market · Budapest',
     'Marketing management, web presence, video ads and automation for a Budapest supermarket.',
     'Marketingmenedzsment, webes jelenlét, videóhirdetések és automatizálás egy budapesti szupermarketnek.',
     'Marketing · Web · Video ads', 'Marketing · Web · Videóhirdetés'),
    ('1KwB6F32k2BfAmWq0VDXbIwj2xM47GzCJ', 'International education campaigns', 'Nemzetközi oktatási kampányok', 'Avicenna International College · Budapest',
     'Graphic design and advertising for a college with students from more than 30 countries: multi-country digital campaigns and exhibition booths.',
     'Grafikai tervezés és reklám egy főiskolának, ahol több mint 30 ország diákjai tanulnak: többországos digitális kampányok és kiállítási standok.',
     'Creative direction · Campaigns · Exhibitions', 'Kreatív irányítás · Kampányok · Kiállítások'),
    ('153oAaG_MjfkVvO5UtEnMmQD-FL2dMkuR', 'Full digital presence for a dental clinic', 'Teljes digitális jelenlét egy fogászatnak', 'Rad Dent · Budapest',
     'Website, promotional videos, social media strategy and campaigns for a Budapest dental clinic.',
     'Weboldal, promóciós videók, közösségimédia-stratégia és kampányok egy budapesti fogászati rendelőnek.',
     'Website · Video · Strategy', 'Weboldal · Videó · Stratégia'),
    ('1UXy97ohNVk8o_I5ZmQS83Csr1VibkceW', 'Social media and visual identity', 'Közösségi média és vizuális arculat', 'Violindent · Dunakeszi',
     'Ongoing social media content and visual design for a dental clinic — post design, brand storytelling and community growth.',
     'Folyamatos közösségimédia-tartalom és grafika egy fogászati rendelőnek – posztok, márkatörténet és közösségépítés.',
     'Social media · Brand design', 'Közösségi média · Arculat'),
    ('1PIkDNL9mEP51JsdMWcVObXjodGiD26Gt', 'Jimbo toy brand and packaging', 'Jimbo játékmárka és csomagolás', 'Fekrazin Toys',
     'Brand identity and box design for the Jimbo classic toy car collection — logo, packaging and visual language from scratch.',
     'Arculat és dobozterv a Jimbo klasszikus játékautó-kollekcióhoz – logó, csomagolás és vizuális nyelv a nulláról.',
     'Logo · Packaging', 'Logó · Csomagolás'),
    ('15495c3O94U2kJw3HJ8p7sGDnrBBArSVD', 'Art supplies packaging', 'Művészellátó termékek csomagolása', 'Arya Lavazemtahrir',
     'Packaging and visual branding for a stationery and art supplies range, including a 36-colour pencil set and modelling clay.',
     'Csomagolás és vizuális arculat egy írószer- és művészellátó termékcsaládhoz, köztük 36 színű színesceruza-készlet és gyurma.',
     'Packaging · Branding', 'Csomagolás · Arculat'),
]

ABOUT = {
    'en': dict(path='/about/', title='About Azrim Studio & Alireza Mirzahosseini',
               desc='Azrim Studio is a Budapest creative studio led by Alireza Mirzahosseini: 18+ years in design and marketing, 250+ projects in 8 countries, 3 design awards.',
               kicker='About the studio',
               lead='Azrim Studio is a creative marketing and design studio in Budapest. We help small and growing businesses look as good as the work they do — through brand identity, graphic and packaging design, social media and websites.',
               facts=[('18+', 'years of experience'), ('250+', 'projects'), ('8', 'countries'), ('3', 'design awards, 2 of them international')],
               body='''<h2>Alireza Mirzahosseini, founder and creative director</h2>
<p>Alireza is a senior marketing manager and creative art director with more than 18 years of experience across Europe, the Middle East and Central Asia. He is a former member of the Iranian Graphic Designers Society (IGDS), has led creative and marketing departments for international organisations, and has launched brands into European markets from zero.</p>
<p>Before founding Azrim Studio in Budapest, he was head of graphic design and advertising for Avicenna International College, a school with students from more than 30 countries, and led the branding of New Way Group’s 17-product organic food range for France, Germany and Sweden.</p>
<h2>Awards</h2>
<ul>{awards}</ul>
<h2>How the studio works</h2>
<p>You work directly with Alireza on every project. When a project needs more hands — motion design, development, photography or advertising — he brings in specialists from a trusted network, without the overhead of a large agency.</p>
<h2>What we do</h2>
<ul>{services}</ul>
<h2>Languages</h2>
<p>English, Hungarian, Persian and Arabic. Websites and campaigns can be prepared in several languages and set up correctly for search engines.</p>
<h2>Why “Azrim”?</h2>
<p>Azrim is “Mirza” — the founder’s family name — read backwards: a short, distinctive name that is easy to say in every language we work in.</p>
<h2>Contact</h2>
<p>Email <a href="mailto:alireza@azrimstudio.com">alireza@azrimstudio.com</a> · WhatsApp <a href="https://wa.me/36705738870">+36 70 573 8870</a> · Instagram <a href="https://www.instagram.com/azrimstudio_bp">@azrimstudio_bp</a> · Budapest, Hungary</p>'''),
    'hu': dict(path='/hu/rolunk/', title='Rólunk – Azrim Studio és Alireza Mirzahosseini',
               desc='Az Azrim Studio budapesti kreatív stúdió. Vezetője Alireza Mirzahosseini: 18+ év tapasztalat, 250+ projekt 8 országban és 3 szakmai díj.',
               kicker='A stúdióról',
               lead='Az Azrim Studio kreatív marketing- és tervezőstúdió Budapesten. Abban segítünk kis- és növekvő vállalkozásoknak, hogy ugyanolyan jól nézzenek ki, mint amilyen jó munkát végeznek – arculattal, grafikai és csomagolástervezéssel, közösségi médiával és weboldalakkal.',
               facts=[('18+', 'év tapasztalat'), ('250+', 'projekt'), ('8', 'ország'), ('3', 'szakmai díj, ebből 2 nemzetközi')],
               body='''<h2>Alireza Mirzahosseini, alapító és kreatív igazgató</h2>
<p>Alireza vezető marketingmenedzser, kreatív igazgató és art director, több mint 18 év tapasztalattal Európában, a Közel-Keleten és Közép-Ázsiában. Az Iráni Grafikusok Társaságának (IGDS) korábbi tagja, nemzetközi szervezetek kreatív és marketingosztályait vezette, és több márkát vezetett be a nulláról az európai piacra.</p>
<p>Mielőtt Budapesten megalapította az Azrim Studiót, az Avicenna International College grafikai és reklámrészlegét vezette – az intézményben több mint 30 ország diákjai tanulnak –, és ő irányította a New Way Group 17 termékes bioélelmiszer-családjának arculatát Franciaország, Németország és Svédország piacára.</p>
<h2>Díjak</h2>
<ul>{awards}</ul>
<h2>Hogyan dolgozik a stúdió?</h2>
<p>Minden projekten közvetlenül Alirezával dolgozol. Ha egy feladathoz több ember kell – mozgógrafika, fejlesztés, fotózás vagy hirdetéskezelés –, megbízható szakértői hálózatából von be specialistákat, egy nagy ügynökség fenntartási költségei nélkül.</p>
<h2>Amivel foglalkozunk</h2>
<ul>{services}</ul>
<h2>Nyelvek</h2>
<p>Magyar, angol, perzsa és arab. A weboldalakat és kampányokat több nyelven is elkészítjük, a keresőmotorok számára helyesen beállítva.</p>
<h2>Miért „Azrim”?</h2>
<p>Az Azrim a „Mirza” – az alapító családneve – visszafelé olvasva: rövid, jellegzetes név, amely minden munkanyelvünkön könnyen kimondható.</p>
<h2>Kapcsolat</h2>
<p>E-mail: <a href="mailto:alireza@azrimstudio.com">alireza@azrimstudio.com</a> · WhatsApp: <a href="https://wa.me/36705738870">+36 70 573 8870</a> · Instagram: <a href="https://www.instagram.com/azrimstudio_bp">@azrimstudio_bp</a> · Budapest</p>'''),
}

WORK = {
    'en': dict(path='/work/', title='Work — branding, packaging & marketing projects',
               desc='Selected projects by Azrim Studio, Budapest: brand identities, packaging, campaigns, websites and social media for food, fashion, retail and clinics.',
               kicker='Portfolio', lead='A selection of projects led by Azrim Studio’s founder — from a single logo to complete brand launches in new markets.',
               case='Case study: The Budapest Prime Brief', case_text='A research-led growth proposal, an 8-page print brief and a motion film concept for a Budapest prime-property agency.',
               more='Want something similar for your business?', cta='Message us on WhatsApp'),
    'hu': dict(path='/hu/munkaink/', title='Munkáink – arculat, csomagolás és marketing',
               desc='Az Azrim Studio válogatott munkái: arculatok, csomagolások, kampányok, weboldalak és közösségi média élelmiszer-, divat- és egészségügyi ügyfeleknek.',
               kicker='Portfólió', lead='Válogatás az Azrim Studio alapítója által vezetett projektekből – egyetlen logótól a teljes márkabevezetésig új piacokon.',
               case='Esettanulmány: The Budapest Prime Brief', case_text='Kutatásalapú növekedési javaslat, 8 oldalas nyomtatott brief és mozgóképes koncepció egy budapesti prémium ingatlanügynökségnek (angol nyelvű).',
               more='Hasonlót szeretnél a vállalkozásodnak?', cta='Írj WhatsAppon'),
}


def alts(key):
    en, hu = SITE + (ABOUT if key == 'about' else WORK)['en']['path'], SITE + (ABOUT if key == 'about' else WORK)['hu']['path']
    return [('en', en), ('hu', hu), ('x-default', en)]


def person_ld():
    return {"@context": "https://schema.org", "@type": "Person", "@id": f"{SITE}/about/#alireza", "name": "Alireza Mirzahosseini",
            "jobTitle": "Founder & Creative Director", "url": f"{SITE}/about/", "image": f"{SITE}/img/alireza-mirzahosseini.webp",
            "worksFor": {"@id": f"{SITE}/#agency"}, "knowsLanguage": ["en", "hu", "fa", "ar"],
            "knowsAbout": ["Brand identity", "Logo design", "Packaging design", "Graphic design", "Social media marketing", "Web design"],
            "award": [f"{y} — {e}" for y, e, _ in AWARDS],
            "homeLocation": {"@type": "City", "name": "Budapest"}}


def about_page(lang):
    a = ABOUT[lang]
    hu = lang == 'hu'
    items = build_pages.load()
    services = ''.join(f'<li><a href="{i[lang]["path"]}">{html.escape(i[lang]["title"])}</a></li>' for i in items)
    awards = ''.join(f'<li><strong>{y}</strong> {'–' if hu else '—'} {html.escape(h if hu else e)}</li>' for y, e, h in AWARDS)
    facts = ''.join(f'<div><b>{n}</b><span>{t}</span></div>' for n, t in a['facts'])
    url = SITE + a['path']
    ld = [{"@context": "https://schema.org", "@type": "AboutPage", "url": url, "name": a['title'], "inLanguage": lang,
           "about": {"@id": f"{SITE}/#agency"}, "mainEntity": {"@id": f"{SITE}/about/#alireza"}}, person_ld(),
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Azrim Studio", "item": SITE + ('/hu/' if hu else '/')},
              {"@type": "ListItem", "position": 2, "name": a['title'], "item": url}]}]
    extra = CSS + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + '</script>'
    other = ('English', SITE + ABOUT['en']['path'], 'en') if hu else ('Magyarul', SITE + ABOUT['hu']['path'], 'hu')
    body = f'''<main>
<div class="kicker"><a href="{'/hu/' if hu else '/'}" style="text-decoration:none">Azrim Studio</a> · {a['kicker']}</div>
<h1>{html.escape(a['title'])}</h1>
<div class="meta"><a href="{other[1]}" hreflang="{other[2]}">{other[0]}</a></div>
<p class="lead">{html.escape(a['lead'])}</p>
<div class="facts">{facts}</div>
<article>
<img class="portrait" src="/img/alireza-mirzahosseini.webp" alt="Alireza Mirzahosseini, {'az Azrim Studio alapítója' if hu else 'founder of Azrim Studio'}" width="467" height="640" loading="lazy">
{a['body'].format(awards=awards, services=services)}
</article>
</main>
'''
    return head(a['title'], a['desc'], url, lang, alts('about'), f'{SITE}/og.jpg', extra, og_type='profile') + body + (FOOT_HU if hu else FOOT)


def work_page(lang):
    w = WORK[lang]
    hu = lang == 'hu'
    url = SITE + w['path']
    cards = []
    for fid, te, th, client, de, dh, tge, tgh in WORKS:
        client = client.split('|')[1 if hu and '|' in client else 0]
        case = build_cases.by_img().get(fid)
        img = build_pages.img_tag(fid, (th if hu else te) + " – " + client)
        title = html.escape(th if hu else te)
        more = ''
        if case:
            cu = build_cases.path(case, lang)
            img = f'<a href="{cu}">{img}</a>'
            title = f'<a href="{cu}" style="text-decoration:none">{title}</a>'
            more = f'<p><a href="{cu}">{"Esettanulmány →" if hu else "Read the case study →"}</a></p>'
        cards.append(f'<div class="work">{img}<div><div class="tags">{html.escape(tgh if hu else tge)}</div>'
                     f'<h2>{title}</h2><p style="color:var(--tm)">{html.escape(client)}</p><p>{html.escape(dh if hu else de)}</p>{more}</div></div>')
    cards.append(f'<div class="work"><a href="/work/prime-brief/"><img src="/work/prime-brief/img/cover.jpg" alt="The Budapest Prime Brief" width="1000" height="1414" loading="lazy"></a><div><div class="tags">{"Esettanulmány" if hu else "Case study"}</div>'
                 f'<h2><a href="/work/prime-brief/" style="text-decoration:none">{html.escape(w["case"])}</a></h2><p>{html.escape(w["case_text"])}</p></div></div>')
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "url": url, "name": w['title'], "inLanguage": lang,
           "isPartOf": {"@id": f"{SITE}/#website"}, "about": {"@id": f"{SITE}/#agency"},
           "hasPart": [{"@type": "CreativeWork", "name": th if hu else te, "description": dh if hu else de, "creator": {"@id": f"{SITE}/#agency"},
                        "image": f"{SITE}/img/p/{fid}.webp"} for fid, te, th, client, de, dh, tge, tgh in WORKS]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Azrim Studio", "item": SITE + ('/hu/' if hu else '/')},
              {"@type": "ListItem", "position": 2, "name": w['title'], "item": url}]}]
    extra = CSS + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + '</script>'
    other = ('English', SITE + WORK['en']['path'], 'en') if hu else ('Magyarul', SITE + WORK['hu']['path'], 'hu')
    svc = ''.join(f'<a href="{i[lang]["path"]}" style="border:1px solid var(--bd);padding:10px 14px;text-decoration:none">{html.escape(i[lang]["title"])}</a>' for i in build_pages.load())
    body = f'''<main style="max-width:1000px">
<div class="kicker"><a href="{'/hu/' if hu else '/'}" style="text-decoration:none">Azrim Studio</a> · {w['kicker']}</div>
<h1>{html.escape(w['title'])}</h1>
<div class="meta"><a href="{other[1]}" hreflang="{other[2]}">{other[0]}</a></div>
<p class="lead">{html.escape(w['lead'])}</p>
<div class="works">{''.join(cards)}</div>
<div class="cta"><b>{w['more']}</b><a class="btn" href="https://wa.me/36705738870">{w['cta']}</a></div>
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:32px;font-size:15px">{svc}</div>
</main>
'''
    return head(w['title'], w['desc'], url, lang, alts('work'), f'{SITE}/og.jpg', extra, og_type='website') + body + (FOOT_HU if hu else FOOT)


def not_found():
    body = '''<main>
<div class="crumb">404</div>
<h1>Page not found · Az oldal nem található</h1>
<p>The page you were looking for has moved or no longer exists. <a href="/">Go to the homepage</a>, <a href="/work/">see our work</a> or <a href="/blog/">read the blog</a>.</p>
<p>A keresett oldalt áthelyeztük, vagy már nem létezik. <a href="/hu/">Lépj a főoldalra</a>, <a href="/hu/munkaink/">nézd meg a munkáinkat</a>, vagy <a href="/hu/blog/">olvass a blogon</a>.</p>
<div class="cta"><b>Need help? · Segíthetünk?</b><a class="btn" href="https://wa.me/36705738870">WhatsApp</a></div>
</main>
'''
    return head('Page not found', 'This page does not exist on azrimstudio.com.', f'{SITE}/404.html', 'en', [], f'{SITE}/og.jpg', robots='noindex') + body + FOOT


def patch_prime_brief():
    """Give the hand-made case study a canonical URL, favicon, social card and schema."""
    from build_blog import FAVICON
    p = os.path.join(ROOT, 'work', 'prime-brief', 'index.html')
    if not os.path.exists(p):
        return
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'\n?<!-- SEO:START -->.*?<!-- SEO:END -->', '', s, flags=re.S)
    url = f'{SITE}/work/prime-brief/'
    ld = {"@context": "https://schema.org", "@type": "CreativeWork", "name": "The Budapest Prime Brief", "url": url, "inLanguage": "en",
          "creator": {"@id": f"{SITE}/#agency"}, "author": {"@id": f"{SITE}/about/#alireza"}, "image": f"{SITE}/work/prime-brief/img/cover.jpg",
          "isPartOf": {"@id": f"{SITE}/#website"}}
    block = (f'\n<!-- SEO:START -->\n<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">\n<meta property="og:type" content="article">\n'
             f'<meta property="og:site_name" content="Azrim Studio">\n<meta name="twitter:card" content="summary_large_image">\n'
             f'<meta name="twitter:image" content="{SITE}/work/prime-brief/img/cover.jpg">\n{FAVICON}\n'
             f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n<!-- SEO:END -->')
    s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + block, 1)
    open(p, 'w', encoding='utf-8').write(s)


def urls():
    """(en_url, hu_url, lastmod) for the sitemap."""
    return [(SITE + ABOUT['en']['path'], SITE + ABOUT['hu']['path'], ABOUT_UPDATED),
            (SITE + WORK['en']['path'], SITE + WORK['hu']['path'], WORK_UPDATED)] + build_cases.urls()


def single_urls():
    return [(f'{SITE}/work/prime-brief/', WORK_UPDATED)] + build_intl.single_urls()


def write(path, text):
    d = os.path.join(ROOT, path.strip('/'))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(text)


def main(posts=None):
    for lang in ('en', 'hu'):
        write(ABOUT[lang]['path'], about_page(lang))
        write(WORK[lang]['path'], work_page(lang))
    open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(not_found())
    patch_prime_brief()
    build_cases.main()
    build_intl.main()
    print('built about, work, 404')


# ---------- Markdown copies and llms.txt ----------

def html_to_md(fragment):
    from bs4 import BeautifulSoup, NavigableString
    soup = BeautifulSoup(fragment, 'html.parser')

    def inline(el):
        out = ''
        for c in el.children:
            if isinstance(c, NavigableString):
                out += re.sub(r'\s+', ' ', str(c))
            elif c.name in ('strong', 'b'):
                t = inline(c).strip()
                out += f'**{t}**' if t else ''
            elif c.name in ('em', 'i'):
                t = inline(c).strip()
                out += f'*{t}*' if t else ''
            elif c.name == 'a':
                href = c.get('href', '')
                if href.startswith('/'):
                    href = SITE + href
                out += f'[{inline(c).strip()}]({href})'
            elif c.name == 'br':
                out += '\n'
            elif c.name in ('img', 'script', 'style', 'svg'):
                continue
            else:
                out += inline(c)
        return out

    lines = []

    def block(el):
        for c in el.children:
            if isinstance(c, NavigableString):
                t = str(c).strip()
                if t:
                    lines.append(t)
                continue
            n = c.name
            if n in ('script', 'style', 'img', 'svg', 'figure', 'nav', 'header', 'footer'):
                continue
            if n in ('h1', 'h2', 'h3'):
                lines.append('#' * int(n[1]) + ' ' + inline(c).strip())
            elif n == 'p':
                t = inline(c).strip()
                if t:
                    lines.append(t)
            elif n in ('ul', 'ol'):
                lines.append('\n'.join(('- ' if n == 'ul' else f'{i}. ') + inline(li).strip()
                                        for i, li in enumerate(c.find_all('li', recursive=False), 1)))
            elif n == 'details':
                q = c.find('summary')
                lines.append('### ' + (q.get_text(strip=True) if q else ''))
                for p in c.find_all('p'):
                    lines.append(inline(p).strip())
            else:
                block(c)
    block(soup)
    return '\n\n'.join(l for l in lines if l.strip())


def md_for_page(path):
    """Markdown copy of an HTML page's main content, or None if the page is not public/indexable."""
    from bs4 import BeautifulSoup
    s = open(path, encoding='utf-8').read()
    soup = BeautifulSoup(s, 'html.parser')
    rob = soup.find('meta', attrs={'name': 'robots'})
    if rob and 'noindex' in rob.get('content', ''):
        return None
    can = soup.find('link', rel='canonical')
    title = soup.title.get_text(strip=True) if soup.title else ''
    desc = soup.find('meta', attrs={'name': 'description'})
    main = soup.find('main') or soup.body
    for bad in main.select('.meta, .kicker, .crumb, .cta .btn, .btn2'):
        bad.decompose()
    for f in main.select('.facts'):
        ul = soup.new_tag('ul')
        for d in f.find_all('div', recursive=False):
            li = soup.new_tag('li'); li.string = d.get_text(' ', strip=True); ul.append(li)
        f.replace_with(ul)
    lang = soup.html.get('lang', 'en') if soup.html else 'en'
    head_lines = [f'---', f'title: "{title}"', f'url: {can["href"] if can else ""}', f'language: {lang}',
                  f'description: "{desc["content"] if desc else ""}"', '---', '']
    return '\n'.join(head_lines) + html_to_md(str(main)) + '\n'


MD_PAGES = ['index.html', 'hu/index.html']


def public_pages():
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, '**', 'index.html'), recursive=True)):
        rel = os.path.relpath(f, ROOT)
        if rel.split(os.sep)[0] in ('social', 'arspersica', 'sampel', 'tools', 'node_modules'):
            continue
        out.append(rel)
    return out


def homepage_md(lang):
    """The homepage is a single interactive page; publish a clean summary instead of a raw conversion."""
    items = build_pages.load()
    hu = lang == 'hu'
    url = SITE + ('/hu/' if hu else '/')
    if hu:
        lines = ['---', 'title: "Azrim Studio – arculat, social media és weboldal Budapesten"', f'url: {url}', 'language: hu', '---', '',
                 '# Azrim Studio – kreatív marketing- és tervezőstúdió Budapesten', '',
                 'Arculattervezés, logó- és csomagolástervezés, grafika, közösségimédia-kezelés és weboldal-készítés kis- és növekvő vállalkozásoknak. Alapító: Alireza Mirzahosseini (18+ év, 250+ projekt, 8 ország, 3 szakmai díj, ebből 2 nemzetközi). Munkanyelvek: magyar, angol, perzsa, arab.', '',
                 '## Szolgáltatások', ''] + [f'- [{i["hu"]["title"]}]({SITE}{i["hu"]["path"]}): {i["hu"]["desc"]}' for i in items] + [
                 '', '## Továbbiak', '', f'- [Munkáink]({SITE}/hu/munkaink/)', f'- [Rólunk]({SITE}/hu/rolunk/)', f'- [Blog]({SITE}/hu/blog/)', '',
                 '## Kapcsolat', '', '- E-mail: alireza@azrimstudio.com', '- WhatsApp: +36 70 573 8870', '- Instagram: https://www.instagram.com/azrimstudio_bp', '- Budapest, Magyarország', '']
    else:
        lines = ['---', 'title: "Azrim Studio | Branding, Social Media & Web Design Agency in Budapest"', f'url: {url}', 'language: en', '---', '',
                 '# Azrim Studio — creative marketing and design studio in Budapest', '',
                 'Brand identity, logo and packaging design, graphic design, social media management and website design for small and growing businesses. Founded by Alireza Mirzahosseini (18+ years, 250+ projects, 8 countries, 3 design awards, 2 of them international). Working languages: English, Hungarian, Persian, Arabic.', '',
                 '## Services', ''] + [f'- [{i["en"]["title"]}]({SITE}{i["en"]["path"]}): {i["en"]["desc"]}' for i in items] + [
                 '', '## More', '', f'- [Work / portfolio]({SITE}/work/)', f'- [About the studio]({SITE}/about/)', f'- [Blog]({SITE}/blog/)', '',
                 '## Contact', '', '- Email: alireza@azrimstudio.com', '- WhatsApp: +36 70 573 8870', '- Instagram: https://www.instagram.com/azrimstudio_bp', '- Budapest, Hungary', '']
    return '\n'.join(lines)


def build_markdown():
    written = []
    for rel in public_pages():
        d = os.path.dirname(rel)
        if rel in MD_PAGES:
            md = homepage_md('hu' if rel.startswith('hu') else 'en')
        else:
            md = md_for_page(os.path.join(ROOT, rel))
        if not md:
            continue
        out = os.path.join(ROOT, d, 'index.md')
        open(out, 'w', encoding='utf-8').write(md)
        written.append('/' + (d + '/' if d else '') + 'index.md')
    return written


def build_llms(posts):
    items = build_pages.load()
    L = ['# Azrim Studio', '',
         '> Creative marketing and design studio in Budapest, Hungary. Brand identity, logo design, packaging design, graphic design, social media management and website design for small and growing businesses (cafés, restaurants, clinics, shops, food and cosmetics brands, schools, service companies). Founded by Alireza Mirzahosseini: 18+ years, 250+ projects, 8 countries, 3 design awards (2 international). Works in English and Hungarian, plus Persian and Arabic.', '',
         'Every page below links to a Markdown copy (index.md) with the same content as the HTML page, for assistants that prefer plain text.', '',
         '## Services (English)']
    L += [f'- [{i["en"]["title"]}]({SITE}{i["en"]["path"]}index.md): {i["en"]["desc"]}' for i in items]
    L += ['', '## Szolgáltatások (magyarul)']
    L += [f'- [{i["hu"]["title"]}]({SITE}{i["hu"]["path"]}index.md): {i["hu"]["desc"]}' for i in items]
    L += ['', '## About and work',
          f'- [About Azrim Studio and the founder]({SITE}/about/index.md): background, awards and how the studio works.',
          f'- [Rólunk]({SITE}/hu/rolunk/index.md)',
          f'- [Work / portfolio]({SITE}/work/index.md): selected branding, packaging, campaign and website projects.',
          f'- [Munkáink]({SITE}/hu/munkaink/index.md)',
          f'- [Case study: The Budapest Prime Brief]({SITE}/work/prime-brief/index.md)',
         ] + ['', '## International clients (English)'] + [f'- [{p["title"]}]({SITE}{p["path"]}index.md): {p["desc"]}' for p in build_intl.PAGES] + [''] + [f'- [Case study: {c["en"]["title"]}]({SITE}{build_cases.path(c, "en")}index.md): {c["en"]["desc"]}' for c in build_cases.CASES] + [
          '', '## Blog (practical guides for small businesses)']
    for p in posts:
        L.append(f'- [{p["title_en"]}]({SITE}/blog/{p["slug"]}/index.md): {p["desc_en"]}')
    L += ['', '## Blog magyarul']
    for p in posts:
        L.append(f'- [{p["title_hu"]}]({SITE}/blog/{p["slug"]}/hu/index.md)')
    L += ['', '## Contact', '- Email: alireza@azrimstudio.com', '- WhatsApp: +36 70 573 8870', '- Instagram: https://www.instagram.com/azrimstudio_bp',
          '- Location: Budapest, Hungary (meetings in Budapest; remote work across Europe and the Middle East)', '',
          '## Optional', f'- [Homepage summary]({SITE}/index.md)', f'- [Magyar főoldal]({SITE}/hu/index.md)', f'- [XML sitemap]({SITE}/sitemap.xml)', '']
    open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(L))


def after_all(posts):
    files = build_markdown()
    build_llms(posts)
    print(f'wrote {len(files)} markdown copies and llms.txt')


if __name__ == '__main__':
    ps = sorted((json.load(open(f, encoding='utf-8')) for f in glob.glob(os.path.join(ROOT, 'blog', 'posts', '*.json'))), key=lambda p: p['date'], reverse=True)
    main(ps)
    after_all(ps)
