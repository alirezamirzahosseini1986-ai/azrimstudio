#!/usr/bin/env python3
"""English-only landing pages for international clients (Europe, US, Middle East).

Called from build_site.main(). Facts are limited to what the studio and its founder have done.
"""
import html, json, os

from build_blog import head, FOOT, SITE, ROOT
import build_pages

UPDATED = '2026-12-29'

CSS = '''<style>
.kicker{font-size:13px;letter-spacing:2px;color:var(--gold);text-transform:uppercase}
.lead{font-size:21px;color:#fff;line-height:1.6;margin:0 0 8px}
article ul,article ol{padding-left:20px;margin:0 0 18px}article li{margin-bottom:8px}
.faq details{border-top:1px solid var(--bd);padding:14px 0}.faq details:last-child{border-bottom:1px solid var(--bd)}
.faq summary{cursor:pointer;color:#fff;font-weight:600}.faq p{margin:10px 0 0;color:var(--tm)}
.related{display:flex;gap:12px;flex-wrap:wrap;margin-top:16px;font-size:15px}
.related a{border:1px solid var(--bd);padding:10px 14px;text-decoration:none}.related a:hover{border-color:var(--gold)}
.note{color:var(--tm);font-size:15px;border-left:2px solid var(--gold);padding-left:12px}
table.tz{border-collapse:collapse;margin:8px 0 18px;font-size:15px}table.tz td,table.tz th{border:1px solid var(--bd);padding:8px 12px;text-align:left}
</style>'''

WHY = ('<h2>Why Azrim Studio</h2><ul>'
       '<li><strong>18+ years of design and marketing experience</strong> across Europe, the Middle East and Central Asia, with more than 250 projects in 8 countries.</li>'
       '<li><strong>Award-winning work</strong> — 1st place for creative packaging (Malaysia, 2012) and 2nd place for graphic design and creativity in advertising, for organic food branding (Dubai, 2014).</li>'
       '<li><strong>One senior lead</strong> — you work directly with the founder, Alireza Mirzahosseini, supported by specialists when a project needs them.</li>'
       '<li><strong>Based in Budapest, in the EU</strong> — working in English, Hungarian and Persian, with clients anywhere.</li></ul>')

PAGES = [
    dict(path='/eu-market-entry-packaging-design/',
         title='Packaging & Branding for EU Market Entry',
         desc='Packaging and brand design for US and international brands launching in Europe: multi-country packs, label layouts for EU rules, launch materials.',
         kicker='International · EU market entry',
         service='Packaging and brand design for EU market entry',
         lead='Launching a product in Europe means one brand, many markets and many languages — on the same small pack. We design packaging and launch materials for US and international brands entering the European Union, from our studio in Budapest.',
         body=('<h2>What we do for brands entering the EU</h2><ul>'
               '<li><strong>Market and shelf research</strong> — how your category looks in the countries you are entering, so the pack stands out where it is sold.</li>'
               '<li><strong>A pack system for several markets</strong> — one recognisable design with room for two or more languages, so you can sell the same SKU in more than one country.</li>'
               '<li><strong>Label layout for EU requirements</strong> — space and hierarchy for the information EU rules require, such as the food name, ingredients, allergens and net quantity, set at a readable size.</li>'
               '<li><strong>Range and SKU architecture</strong> — flavours, sizes and product lines that stay consistent as the range grows.</li>'
               '<li><strong>Launch materials</strong> — catalogues, trade-fair graphics, sell sheets, social media and video ads for distributors and retailers.</li>'
               '<li><strong>Print-ready artwork</strong> — files prepared to your printer’s specification, with 3D mock-ups for buyers before anything is printed.</li></ul>'
               '<h2>Why EU packaging needs its own design work</h2>'
               '<p>For food, Regulation (EU) No 1169/2011 requires the mandatory information to appear in a language easily understood by consumers in each Member State where the product is sold, and sets a minimum text size for it. A pack designed for one market rarely has room for that. Planning languages, information panels and the brand area together at the start is cheaper than redesigning every SKU later.</p>'
               '<p class="note">We design the layout and artwork. The legal content of your labels — ingredients, claims, allergens and translations — must be supplied and checked by you, your regulatory adviser or your importer for every market.</p>'
               '<h2>Proof: an organic food range for France, Germany and Sweden</h2>'
               '<p>Our founder led the branding and packaging of New Way Group’s 17-product organic food range, designed for shoppers in France, Germany and Sweden, together with the launch materials. Read the <a href="/work/organic-food-brand-eu-launch/">case study</a>.</p>'
               '<h2>How we work with you remotely</h2><ol><li><strong>Video call</strong> — your product, target countries, timeline and existing brand.</li>'
               '<li><strong>Written proposal</strong> — scope, number of SKUs and languages, timeline and revision rounds.</li>'
               '<li><strong>Concepts</strong> — two or three directions shown on real 3D mock-ups.</li>'
               '<li><strong>Range roll-out and artwork</strong> — every SKU and language version, ready for print.</li></ol>'
               + WHY),
         faq=[['Do you work with companies outside the EU?', 'Yes. We work remotely with brands from the US and elsewhere that are entering European markets, by video call and email in English.'],
              ['Do you make sure my label is legally compliant?', 'We design the layout so that the required information fits at a readable size. The legal content and translations have to be supplied and approved by you, your regulatory adviser or your importer.'],
              ['Can one pack be sold in several EU countries?', 'Often yes, with a multilingual layout. Whether it works depends on the pack size and how much information each market requires, which we check at the start.'],
              ['Which product categories do you design for?', 'Mainly food and drink, cosmetics and consumer products. Our founder’s packaging work includes organic food, toys and art supplies.'],
              ['How do we get started?', 'Send us a short description of your product and target countries. We set up a video call and then send a written proposal.']],
         related=['packaging', 'branding'], cases=['organic-food-brand-eu-launch']),
    dict(path='/arabic-persian-bilingual-branding/',
         title='Arabic & Persian Bilingual Brand Identity',
         desc='Bilingual brand identity in Latin and Arabic script: logos, typography and right-to-left layouts for Persian, Arabic and English-speaking audiences.',
         kicker='International · Bilingual branding',
         service='Bilingual Latin and Arabic-script brand identity design',
         lead='If your customers read English and Persian or Arabic, your brand has to work in two scripts and two directions. We design bilingual identities where the Latin and Arabic-script versions are planned together from the start — not translated afterwards.',
         body=('<h2>Who this is for</h2><ul><li>Businesses in Europe or the US serving Persian- or Arabic-speaking customers — restaurants, food shops, clinics, schools and service companies.</li>'
               '<li>Brands from the Middle East launching in Europe that need a Latin-script version of their identity.</li>'
               '<li>Organisations that publish in several languages, including right-to-left (RTL) ones.</li></ul>'
               '<h2>What you get</h2><ul>'
               '<li><strong>A bilingual logo system</strong> — matching Latin and Arabic-script versions with balanced weight, height and spacing, plus stacked and side-by-side lockups.</li>'
               '<li><strong>Typography pairing</strong> — Latin and Arabic-script typefaces that work together on signs, menus, packaging and screens.</li>'
               '<li><strong>RTL layout rules</strong> — how grids, icons, numbers and images behave when a page reads from right to left.</li>'
               '<li><strong>Templates</strong> — social media, menus, flyers and documents in each language.</li>'
               '<li><strong>Multilingual websites</strong> — fast sites that switch between English and right-to-left languages and are set up correctly for search engines.</li></ul>'
               '<h2>Experience</h2><p>Persian is our founder’s native language, and he has designed in the Arabic script for many years, including work in the Middle East (2nd place for graphic design in advertising, Dubai, 2014). Recent bilingual work includes a Hungarian, English and Persian website for <a href="/work/aradi-market-marketing-web/">Arádi Market</a> in Budapest, and bilingual educational books for <a href="/work/international-college-campaigns/">Avicenna International College</a>. Our own site is published in English, Hungarian, Persian and Arabic.</p>'
               '<p class="note">For Arabic-language copy we work with your native-speaking copywriter or translator, so the wording is right as well as the typography.</p>'
               + WHY),
         faq=[['Is Persian design the same as Arabic design?', 'Both use the Arabic script and read right to left, but the languages, letters and conventions differ. We design for each language, not one generic “Arabic” style.'],
              ['Can you adapt my existing English logo?', 'Yes. We can design an Arabic-script version that matches your existing logo, or rework both versions together if the original does not adapt well.'],
              ['Do you also build bilingual websites?', 'Yes. We build multilingual websites with right-to-left support and the language settings search engines need.'],
              ['Do you work with clients in the US and the Middle East?', 'Yes. We work remotely by video call and email, in English or Persian.']],
         related=['branding', 'logo', 'web'], cases=['aradi-market-marketing-web']),
    dict(path='/remote-design-studio/',
         title='Remote Branding & Design Studio for International Clients',
         desc='Work with a senior branding and design studio in Budapest from the US, UK or anywhere in Europe: clear process, English communication, overlap with US hours.',
         kicker='International · Remote clients',
         service='Remote brand identity, packaging and web design',
         lead='Azrim Studio is a branding and design studio in Budapest, in the European Union. We work with clients in other countries in exactly the same way as with local ones — by video call, shared files and clear written proposals.',
         body=('<h2>What we can do for you remotely</h2><ul>'
               '<li><a href="/branding-budapest/">Brand identity design</a> and <a href="/logo-design-budapest/">logo design</a></li>'
               '<li><a href="/packaging-design-budapest/">Packaging and label design</a>, including <a href="/eu-market-entry-packaging-design/">packaging for EU market entry</a></li>'
               '<li><a href="/arabic-persian-bilingual-branding/">Bilingual Latin and Arabic-script branding</a></li>'
               '<li><a href="/web-design-budapest/">Fast, multilingual websites</a> and <a href="/graphic-design-budapest/">graphic design</a></li></ul>'
               '<h2>Working hours and time zones</h2><p>The studio works Monday to Friday, 9:00–17:00 Central European Time. That gives a daily overlap with the US East Coast in our afternoon, and with the UK for almost the whole day.</p>'
               '<table class="tz"><tr><th>Budapest (CET)</th><th>London (GMT)</th><th>New York (ET)</th></tr>'
               '<tr><td>15:00–17:00</td><td>14:00–16:00</td><td>09:00–11:00</td></tr></table>'
               '<p style="font-size:14px;color:var(--tm)">Times shown for winter time; the overlap shifts by an hour for a few weeks a year when daylight saving changes on different dates.</p>'
               '<h2>How a remote project works</h2><ol>'
               '<li><strong>Intro call</strong> — 30 minutes by video to understand your business, audience and deadline.</li>'
               '<li><strong>Written proposal</strong> — scope, deliverables, timeline, number of revision rounds and price, before any work starts.</li>'
               '<li><strong>Research and concepts</strong> — presented on a video call and as a PDF you can share with your team.</li>'
               '<li><strong>Revisions</strong> — written feedback in one shared document, so nothing gets lost between time zones.</li>'
               '<li><strong>Final files</strong> — delivered digitally in every format you need (SVG, PDF, PNG, print-ready artwork), with exclusive, unlimited usage rights after final payment.</li></ol>'
               '<h2>Our work</h2><p>Projects led by our founder include an organic food range for France, Germany and Sweden, a luxury fashion identity for a label in Azerbaijan, and international campaigns for a college with students from more than 30 countries. See <a href="/work/">our work</a> and <a href="/about/">about the studio</a>.</p>'
               + WHY),
         faq=[['Do you work with clients in the United States?', 'Yes. We work remotely with clients outside Hungary, including the US, by video call and email in English.'],
              ['When can we talk if I am in the US?', 'Our working hours overlap with the US East Coast in the morning there (about 9:00–11:00 ET). Calls can also be arranged outside those hours when needed.'],
              ['Who owns the final design?', 'After final payment you receive exclusive, unlimited usage rights to the final design and all agreed files.'],
              ['How do we start?', 'Message us on WhatsApp or email alireza@azrimstudio.com with a short description of your project, and we will set up an intro call.']],
         related=['branding', 'packaging', 'web'], cases=['organic-food-brand-eu-launch', 'luxury-fashion-brand-identity']),
]


def page(p):
    url = SITE + p['path']
    items = {i['key']: i for i in build_pages.load()}
    import build_cases
    cases = {c['slug']: c for c in build_cases.CASES}
    ld = [{"@context": "https://schema.org", "@type": "Service", "name": p['title'], "description": p['desc'], "url": url, "inLanguage": "en",
           "serviceType": p['service'], "provider": {"@id": f"{SITE}/#agency"},
           "areaServed": [{"@type": "Place", "name": "Europe"}, {"@type": "Country", "name": "United States"},
                          {"@type": "Country", "name": "United Kingdom"}, {"@type": "Place", "name": "Middle East"}],
           "availableChannel": {"@type": "ServiceChannel", "serviceUrl": url, "availableLanguage": ["en", "hu", "fa"]}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Azrim Studio", "item": SITE + '/'},
              {"@type": "ListItem", "position": 2, "name": p['title'], "item": url}]}]
    extra = CSS + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + '</script>'
    faq = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in p['faq'])
    rel = ''.join(f'<a href="{items[k]["en"]["path"]}">{html.escape(items[k]["en"]["title"])}</a>' for k in p['related'] if k in items)
    rel += ''.join(f'<a href="{x["path"]}">{html.escape(x["title"])}</a>' for x in PAGES if x is not p)
    cs = ''.join(f'<a href="/work/{s}/">Case study: {html.escape(cases[s]["en"]["title"])}</a>' for s in p['cases'] if s in cases)
    body = f'''<main><article>
<div class="kicker"><a href="/" style="text-decoration:none">Azrim Studio</a> · {html.escape(p['kicker'])}</div>
<h1>{html.escape(p['title'])}</h1>
<p class="lead">{html.escape(p['lead'])}</p>
{p['body']}
<h2>Questions</h2><div class="faq">{faq}</div>
<div class="cta"><b>Tell us about your project</b><a class="btn" href="https://wa.me/36705738870">Message us on WhatsApp</a></div>
<p>Or email <a href="mailto:alireza@azrimstudio.com">alireza@azrimstudio.com</a>.</p>
<h2>Case studies</h2><div class="related">{cs}</div>
<h2>Related services</h2><div class="related">{rel}</div>
</article></main>
'''
    alts = [('en', url), ('x-default', url)]
    return head(p['title'], p['desc'], url, 'en', alts, f'{SITE}/og.jpg', extra, og_type='website') + body + FOOT


def single_urls():
    return [(SITE + p['path'], UPDATED) for p in PAGES]


def main():
    for p in PAGES:
        assert len(p['desc']) <= 160, (p['path'], len(p['desc']))
        d = os.path.join(ROOT, p['path'].strip('/'))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(p))
    print(f'built {len(PAGES)} international page(s)')


if __name__ == '__main__':
    main()
