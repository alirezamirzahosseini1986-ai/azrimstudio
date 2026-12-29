#!/usr/bin/env python3
"""Case-study pages (EN + HU): /work/<slug>/ and /hu/munkaink/<slug>/.

Only projects with enough verified detail get a page; facts come from the founder's portfolio
and the studio's own client work. Called from build_site.main().
"""
import html, json, os

from build_blog import head, FOOT, FOOT_HU, SITE, ROOT
import build_pages

UPDATED = '2026-12-29'

CASES = [
    dict(slug='organic-food-brand-eu-launch', img='1lC3rrKiIECE0PUguiW79o7gvyqYg3V0k', services=['packaging', 'branding'], founder=True,
         client='New Way Group Kft.',
         en=dict(title='Organic food brand for the EU market — New Way Group',
                 desc='Case study: brand identity and packaging for a 17-product organic food range launched in France, Germany and Sweden, by Azrim Studio’s founder.',
                 market='Budapest → France, Germany, Sweden', role='Senior brand consultant & graphic designer',
                 svc='Brand identity · Packaging · Launch campaign',
                 brief='New Way Group was preparing a new line of 17 organic food products for European shelves. The range needed one recognisable identity, and packaging that would work for shoppers in three different markets: France, Germany and Sweden.',
                 did=['Led the branding and visual identity of the whole 17-product range.',
                      'Designed packaging based on shopper psychology and local preferences in each target market.',
                      'Designed print and digital launch materials: catalogues, posters and video ads.',
                      'Managed the marketing strategy, including advertising, social media content and launch campaigns.'],
                 result='The range was established in high-end organic markets in Europe. The organic food branding work also received 2nd place for graphic design and creativity in advertising in Dubai (2014).'),
         hu=dict(title='Bioélelmiszer-márka az uniós piacra – New Way Group',
                 desc='Esettanulmány: arculat és csomagolás egy 17 termékes bioélelmiszer-családhoz Franciaország, Németország és Svédország piacára.',
                 market='Budapest → Franciaország, Németország, Svédország', role='Vezető márkatanácsadó és grafikus',
                 svc='Arculat · Csomagolás · Bevezető kampány',
                 brief='A New Way Group 17 termékes új bioélelmiszer-családot készített elő az európai polcokra. A termékcsaládnak egységes, felismerhető arculatra volt szüksége, és olyan csomagolásra, amely három különböző piacon – Franciaországban, Németországban és Svédországban – is működik.',
                 did=['A teljes, 17 termékes család arculatának és vizuális identitásának vezetése.',
                      'Csomagolástervezés a vásárlói pszichológia és az egyes célpiacok helyi szokásai alapján.',
                      'Nyomtatott és digitális bevezető anyagok: katalógusok, plakátok és videóhirdetések.',
                      'A marketingstratégia irányítása: hirdetések, közösségimédia-tartalom és bevezető kampányok.'],
                 result='A termékcsalád bekerült az európai prémium biopiacokra. A bioélelmiszer-márkáért végzett munka 2014-ben Dubajban 2. helyezést ért el a reklámgrafika és kreativitás kategóriában.')),
    dict(slug='luxury-fashion-brand-identity', img='1IH4KTEUbDfRFr_7o5sWucNozpPfmJiHM', services=['branding', 'logo', 'packaging'], founder=True,
         client='Turanna Fashion',
         en=dict(title='Luxury fashion brand identity — Turanna Fashion',
                 desc='Case study: a complete luxury identity built from scratch for Turanna Fashion — logo, packaging, tags, catalogues and campaigns, by Azrim Studio’s founder.',
                 market='Azerbaijan → European boutiques', role='Advertising consultant & visual brand director',
                 svc='Logo · Packaging · Catalogues · Campaigns',
                 brief='Turanna is a high-end, limited-edition fashion label. It needed a brand identity from scratch that would match its luxury positioning, and an advertising approach for the fashion markets of the Caucasus and Eastern Europe.',
                 did=['Developed the brand identity from scratch, including the logo.',
                      'Designed packaging, clothing tags, catalogues and all print materials in line with the luxury positioning.',
                      'Built an advertising strategy based on market research and audience insights.',
                      'Worked with creative teams on targeted social media and video campaigns.'],
                 result='Turanna became a competitive name in Azerbaijan’s luxury fashion scene, with a growing presence in European boutiques.'),
         hu=dict(title='Luxus divatmárka arculata – Turanna Fashion',
                 desc='Esettanulmány: teljes luxusarculat a nulláról a Turanna Fashionnek – logó, csomagolás, címkék, katalógusok és kampányok.',
                 market='Azerbajdzsán → európai butikok', role='Reklámtanácsadó és vizuális márkaigazgató',
                 svc='Logó · Csomagolás · Katalógusok · Kampányok',
                 brief='A Turanna prémium, limitált szériás divatmárka. A nulláról kellett felépíteni a luxuspozicionáláshoz illő arculatát, valamint reklámstratégiát a kaukázusi és kelet-európai divatpiacokra.',
                 did=['Az arculat felépítése a nulláról, a logóval együtt.',
                      'Csomagolás, ruhacímkék, katalógusok és minden nyomtatott anyag a luxuspozicionáláshoz igazítva.',
                      'Piackutatásra és célcsoport-elemzésre épülő reklámstratégia.',
                      'Célzott közösségimédia- és videókampányok kreatív csapatokkal együttműködve.'],
                 result='A Turanna versenyképes szereplővé vált Azerbajdzsán luxusdivat-piacán, és egyre több európai butikban jelen van.')),
    dict(slug='international-college-campaigns', img='1KwB6F32k2BfAmWq0VDXbIwj2xM47GzCJ', services=['graphic', 'social'], founder=True,
         client='Avicenna International College',
         en=dict(title='College marketing campaigns — Avicenna International College',
                 desc='Case study: creative direction, brochures, exhibition booths and social media campaigns for a Budapest college with students from 30+ countries.',
                 market='Budapest · international fairs in Europe', role='Head of graphic design & advertising',
                 svc='Creative direction · Print · Exhibitions · Social media',
                 brief='Avicenna International College in Budapest has students from more than 30 countries. It needed one consistent visual voice across print, social media and international education fairs, aimed at prospective students in many countries.',
                 did=['Directed the creative and visual strategy of the college.',
                      'Designed brochures, catalogues, bilingual educational books and other marketing materials.',
                      'Designed the visual identity of exhibition booths for international fairs across Europe.',
                      'Led the visual social media campaigns and prepared performance reports twice a year.'],
                 result='The consistent branding and storytelling increased audience engagement and student inquiries, and the reports showed growth in digital visibility and brand awareness.'),
         hu=dict(title='Oktatási kampányok – Avicenna International College',
                 desc='Esettanulmány: kreatív irányítás, prospektusok, kiállítási standok és közösségimédia-kampányok egy 30+ ország diákjait oktató budapesti főiskolának.',
                 market='Budapest · nemzetközi vásárok Európában', role='Grafikai és reklámvezető',
                 svc='Kreatív irányítás · Nyomtatvány · Kiállítás · Közösségi média',
                 brief='A budapesti Avicenna International College-ban több mint 30 ország diákjai tanulnak. A főiskolának egységes vizuális hangra volt szüksége a nyomtatott anyagokban, a közösségi médiában és a nemzetközi oktatási vásárokon, sok ország leendő diákjait megszólítva.',
                 did=['A főiskola kreatív és vizuális stratégiájának irányítása.',
                      'Prospektusok, katalógusok, kétnyelvű oktatási könyvek és más marketinganyagok tervezése.',
                      'Kiállítási standok vizuális arculata európai nemzetközi vásárokra.',
                      'Vizuális közösségimédia-kampányok vezetése és félévente teljesítményriport.'],
                 result='Az egységes arculat és történetmesélés növelte a közönség aktivitását és a diákok érdeklődését, a riportok pedig a digitális láthatóság és a márkaismertség növekedését mutatták.')),
    dict(slug='aradi-market-marketing-web', img='1zsPvIaHVDWI5hvJk_5-eJ-qYuMIGQt-L', services=['social', 'web'], founder=False,
         client='Arádi Market',
         en=dict(title='Marketing, website and automation — Arádi Market, Budapest',
                 desc='Case study: Azrim Studio runs marketing for Arádi Market in Budapest — a trilingual website with product search, social content, video ads and automation.',
                 market='Budapest, District IX', role='Marketing management (ongoing)',
                 svc='Marketing · Website · Social media · Video ads · Automation',
                 brief='Arádi Market is a specialty supermarket in Budapest’s District IX with customers who speak Hungarian, English and Persian. It needed one partner to handle its whole marketing: online presence, regular content and simpler day-to-day operations.',
                 did=['Manages the store’s marketing as an ongoing partner.',
                      'Built a trilingual website (Hungarian, English, Persian) with a product catalogue, product search and a loyalty club sign-up.',
                      'Produces social media posts and video ads, including AI-assisted video content.',
                      'Set up automation for social media publishing and a point-of-sale system with customer loyalty points.'],
                 result='The store now has one consistent presence across its website, social media and in-store tools, managed by a single team.'),
         hu=dict(title='Marketing, weboldal és automatizálás – Arádi Market, Budapest',
                 desc='Esettanulmány: az Azrim Studio viszi az Arádi Market marketingjét – háromnyelvű weboldal termékkeresővel, közösségimédia-tartalom, videóhirdetés, automatizálás.',
                 market='Budapest, IX. kerület', role='Marketingmenedzsment (folyamatos)',
                 svc='Marketing · Weboldal · Közösségi média · Videóhirdetés · Automatizálás',
                 brief='Az Arádi Market különleges élelmiszereket kínáló szupermarket Budapest IX. kerületében, magyar, angol és perzsa anyanyelvű vásárlókkal. Egyetlen partnert keresett a teljes marketinghez: online jelenléthez, rendszeres tartalomhoz és egyszerűbb napi működéshez.',
                 did=['Folyamatos partnerként viszi az üzlet marketingjét.',
                      'Háromnyelvű (magyar, angol, perzsa) weboldal termékkatalógussal, termékkeresővel és hűségklub-regisztrációval.',
                      'Közösségimédia-posztok és videóhirdetések, köztük MI-vel támogatott videótartalom.',
                      'Automatizált közösségimédia-közzététel és pénztárrendszer hűségpontokkal.'],
                 result='Az üzlet weboldala, közösségi médiája és bolti eszközei most egységesek, és egyetlen csapat kezeli őket.')),
    dict(slug='dental-clinic-social-media', img='1UXy97ohNVk8o_I5ZmQS83Csr1VibkceW', services=['social', 'graphic'], founder=False,
         client='Dunakeszi Violin Fogászat',
         en=dict(title='Social media for a dental clinic — Violindent, Dunakeszi',
                 desc='Case study: ongoing Instagram and TikTok content for Dunakeszi Violin Fogászat — a template system, Hungarian captions and regular patient-friendly posts.',
                 market='Dunakeszi, Pest County', role='Social media content & design (ongoing)',
                 svc='Social media · Post design · Templates',
                 brief='Dunakeszi Violin Fogászat is a family dental clinic. It needed regular, trustworthy social media content in Hungarian that explains dental care simply and keeps the clinic visible to local families.',
                 did=['Built a numbered set of reusable post templates: before/after, warning-sign lists, quick facts, team introductions and children’s Q&A.',
                      'Designs and writes ongoing Instagram and TikTok posts with Hungarian captions.',
                      'Uses the clinic’s own photos, so every post shows the real team and rooms.',
                      'Checks every design three times for layout, spacing and text before it is published.'],
                 result='The clinic posts regularly in one recognisable style, and new posts can be produced quickly from the template system.'),
         hu=dict(title='Közösségi média egy fogászatnak – Violin Fogászat, Dunakeszi',
                 desc='Esettanulmány: folyamatos Instagram- és TikTok-tartalom a Dunakeszi Violin Fogászatnak – sablonrendszer, magyar szövegek, rendszeres posztok.',
                 market='Dunakeszi, Pest megye', role='Közösségimédia-tartalom és grafika (folyamatos)',
                 svc='Közösségi média · Poszttervezés · Sablonok',
                 brief='A Dunakeszi Violin Fogászat családi fogorvosi rendelő. Rendszeres, hiteles, magyar nyelvű közösségimédia-tartalomra volt szüksége, amely egyszerűen magyarázza el a fogápolást, és a helyi családok számára is láthatóvá teszi a rendelőt.',
                 did=['Számozott, újrahasznosítható posztsablonok: előtte–utána, figyelmeztető jelek, gyors tények, csapatbemutató és gyerekeknek szóló kérdés–válasz.',
                      'Folyamatos Instagram- és TikTok-posztok tervezése és magyar nyelvű szövegezése.',
                      'A rendelő saját fotóinak használata, hogy minden poszt a valódi csapatot és rendelőt mutassa.',
                      'Minden terv háromszori ellenőrzése (elrendezés, térközök, szöveg) a közzététel előtt.'],
                 result='A rendelő rendszeresen, egységes és felismerhető stílusban posztol, az új posztok pedig a sablonrendszerből gyorsan elkészülnek.')),
]

L = {'en': dict(base='/work/', work='Work', client='Client', market='Market', role='Role', svc='Services', brief='The brief', did='What we did',
                result='Result', founder='This project was led by Alireza Mirzahosseini, founder of Azrim Studio, before the studio was founded.',
                more='Related services', cta_q='Planning something similar?', cta='Message us on WhatsApp', other='Magyarul', all='← All work', home='/'),
     'hu': dict(base='/hu/munkaink/', work='Munkáink', client='Ügyfél', market='Piac', role='Szerep', svc='Szolgáltatások', brief='A feladat', did='Amit csináltunk',
                result='Eredmény', founder='A projektet Alireza Mirzahosseini, az Azrim Studio alapítója vezette, még a stúdió megalapítása előtt.',
                more='Kapcsolódó szolgáltatások', cta_q='Hasonlót terveznél?', cta='Írj WhatsAppon', other='English', all='← Összes munkánk', home='/hu/')}

CSS = '''<style>
.kicker{font-size:13px;letter-spacing:2px;color:var(--gold);text-transform:uppercase}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:24px 0}
.facts div{border:1px solid var(--bd);padding:12px 14px}.facts b{display:block;font-size:12px;letter-spacing:1px;color:var(--gold);text-transform:uppercase;margin-bottom:4px}
.hero img{width:100%;height:auto;max-height:480px;object-fit:cover;border:1px solid var(--bd)}
.related{display:flex;gap:12px;flex-wrap:wrap;margin-top:16px;font-size:15px}
.related a{border:1px solid var(--bd);padding:10px 14px;text-decoration:none}.related a:hover{border-color:var(--gold)}
.note{color:var(--tm);font-size:15px;border-left:2px solid var(--gold);padding-left:12px}
</style>'''


def path(c, lang):
    return L[lang]['base'] + c['slug'] + '/'


def page(c, lang):
    d, t, hu = c[lang], L[lang], lang == 'hu'
    url = SITE + path(c, lang)
    en_url, hu_url = SITE + path(c, 'en'), SITE + path(c, 'hu')
    items = {i['key']: i for i in build_pages.load()}
    creator = {"@id": f"{SITE}/about/#alireza"} if c['founder'] else {"@id": f"{SITE}/#agency"}
    ld = [{"@context": "https://schema.org", "@type": "CreativeWork", "name": d['title'], "headline": d['title'], "description": d['desc'],
           "url": url, "inLanguage": lang, "image": f"{SITE}/img/p/{c['img']}.webp", "creator": creator,
           "publisher": {"@id": f"{SITE}/#agency"}, "about": {"@type": "Organization", "name": c['client']},
           "keywords": d['svc'].replace(' · ', ', '), "dateModified": UPDATED},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Azrim Studio", "item": SITE + t['home']},
              {"@type": "ListItem", "position": 2, "name": t['work'], "item": SITE + t['base']},
              {"@type": "ListItem", "position": 3, "name": d['title'], "item": url}]}]
    extra = CSS + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + '</script>'
    other_l = 'en' if hu else 'hu'
    facts = ''.join(f'<div><b>{k}</b>{html.escape(v)}</div>' for k, v in
                    ((t['client'], c['client']), (t['market'], d['market']), (t['role'], d['role']), (t['svc'], d['svc'])))
    did = ''.join(f'<li>{html.escape(x)}</li>' for x in d['did'])
    rel = ''.join(f'<a href="{items[k][lang]["path"]}">{html.escape(items[k][lang]["title"])}</a>' for k in c['services'] if k in items)
    note = f'<p class="note">{t["founder"]}</p>' if c['founder'] else ''
    body = f'''<main style="max-width:900px">
<div class="kicker"><a href="{t['home']}" style="text-decoration:none">Azrim Studio</a> · <a href="{t['base']}" style="text-decoration:none">{t['work']}</a></div>
<h1>{html.escape(d['title'])}</h1>
<div class="meta"><a href="{SITE + path(c, other_l)}" hreflang="{other_l}">{t['other']}</a></div>
<div class="hero">{build_pages.img_tag(c['img'], d['title'], sizes='(max-width:960px) 92vw, 900px')}</div>
<div class="facts">{facts}</div>
<h2>{t['brief']}</h2><p>{html.escape(d['brief'])}</p>
<h2>{t['did']}</h2><ul>{did}</ul>
<h2>{t['result']}</h2><p>{html.escape(d['result'])}</p>
{note}
<h2>{t['more']}</h2><div class="related">{rel}</div>
<div class="cta"><b>{t['cta_q']}</b><a class="btn" href="https://wa.me/36705738870">{t['cta']}</a></div>
<p><a href="{t['base']}">{t['all']}</a></p>
</main>
'''
    alts = [('en', en_url), ('hu', hu_url), ('x-default', en_url)]
    return head(d['title'], d['desc'], url, lang, alts, f"{SITE}/img/p/{c['img']}.webp", extra, og_type='article') + body + (FOOT_HU if hu else FOOT)


def by_img():
    return {c['img']: c for c in CASES}


def urls():
    return [(SITE + path(c, 'en'), SITE + path(c, 'hu'), UPDATED) for c in CASES]


def main():
    for c in CASES:
        for lang in ('en', 'hu'):
            assert len(c[lang]['desc']) <= 160, (c['slug'], lang, len(c[lang]['desc']))
            p = os.path.join(ROOT, path(c, lang).strip('/'))
            os.makedirs(p, exist_ok=True)
            open(os.path.join(p, 'index.html'), 'w', encoding='utf-8').write(page(c, lang))
    print(f'built {len(CASES)} case study pair(s)')


if __name__ == '__main__':
    main()
