"""Carousel 03 — Can everyone read your menu? (3 Dec, International Day of Persons with Disabilities). 8 slides."""
import asyncio, pathlib
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
_src = (D/"c02.py").read_text().split("S = []")[0]
ns = {"__file__": str(D/"c02.py")}; exec(_src, ns)
page, LOGO, ALI, RED, GOLD, Y = ns['page'], ns['LOGO'], ns['ALI'], ns['RED'], ns['GOLD'], ns['Y']
ns['N'] = 8

def menu(items, font="IT", size=30, col="#151515", bg="#FBFAF6", title_font="IS", extra=""):
    rows = "".join(f'<div style="display:flex;justify-content:space-between;gap:16px;margin-top:14px"><span>{a}</span><span>{b}</span></div>' for a, b in items)
    return f'<div style="background:{bg};color:{col};padding:34px 34px 40px;font-family:{font};font-size:{size}px;line-height:1.2;{extra}"><div style="font-family:{title_font};font-size:{size*1.9:.0f}px;margin-bottom:10px">Menu</div>{rows}</div>'

ITEMS = [("Espresso", "690"), ("Flat white", "990"), ("Croissant", "790"), ("Soup of the day", "1 890")]

def compare(i, n, title, why, bad, good, fix, dark, label):
    c = "#EFEBE1" if dark else "#151515"
    return page(i, f"""
<div class=num style="position:absolute;top:120px;left:56px;font-size:150px;color:{GOLD if dark else '#151515'}">{n}</div>
<div class=ttl style="position:absolute;top:130px;left:290px;width:740px;font-size:68px">{title}</div>
<div class=why style="position:absolute;top:300px;left:64px;width:950px;font-size:30px;color:{'#cfcac0' if dark else '#3a3833'}">{why}</div>
<div style="position:absolute;top:470px;left:64px;width:450px;transform:rotate(-2deg);box-shadow:0 20px 36px -16px rgba(0,0,0,.45)">{bad}</div>
<div style="position:absolute;top:470px;left:566px;width:450px;transform:rotate(1.5deg);box-shadow:0 20px 36px -16px rgba(0,0,0,.45)">{good}</div>
<div class=an style="position:absolute;top:400px;left:64px;font-size:60px;color:{RED}">✕</div>
<div class=an style="position:absolute;top:400px;left:566px;font-size:60px;color:{GOLD}">✓</div>
<div class=fix style="top:930px;width:950px;color:{c}"><b>THE FIX</b><br>{fix}</div>
""", dark=dark, label=label)

S = []
S.append(page(1, f"""
<div class=meta style="top:120px;left:64px;color:{RED}">3 December · International Day of Persons with Disabilities</div>
<div class=an style="position:absolute;top:190px;left:56px;font-size:170px;line-height:.88">Can everyone<br>read your<br>menu?</div>
<div style="position:absolute;top:760px;left:560px;width:420px;transform:rotate(4deg);box-shadow:0 24px 40px -16px rgba(0,0,0,.45)">{menu(ITEMS, font="HW", size=22, col="#b8b2a6")}</div>
<div class=it style="position:absolute;top:790px;left:64px;width:440px;font-size:56px;line-height:1.05">5 fixes that cost almost nothing.</div>
<div class=hw style="position:absolute;top:1080px;left:70px;font-size:46px;transform:rotate(-4deg)">swipe →</div>
""", label="Menus, explained",
 th=f"M-5 {Y} C 200 {Y}, 380 1180, 520 1120 C 560 1100, 520 1020, 540 940 C 560 820, 700 720, 860 730 C 1020 740, 1040 920, 960 1030 C 900 1110, 760 1100, 760 1160 C 760 {Y-20}, 900 {Y}, 1085 {Y}"))
S.append(compare(2, "01", "Grey on beige looks elegant. Nobody can read it.", "Low contrast is one of the most common menu problems — and it gets worse in dim café light and for anyone with low vision.",
 menu(ITEMS, col="#bdb7aa", bg="#efe9dc"), menu(ITEMS), "Dark text on a light background (or the reverse). Test it at your darkest table.", True, "Fix 01 · contrast"))
S.append(compare(3, "02", "If you need glasses to proof it, it's too small.", "Tiny type fits more on the page and loses readers — older guests, tired eyes, anyone reading from across a counter.",
 menu(ITEMS, size=18), menu(ITEMS, size=34), "Fewer items, bigger type. Print one copy and read it at arm's length before you order 500.", False, "Fix 02 · size"))
S.append(compare(4, "03", "Script fonts are for the logo, not the prices.", "Handwritten and decorative fonts are hard to read for many people, including dyslexic readers.",
 menu(ITEMS, font="HW", size=30), menu(ITEMS, font="IT", size=30, title_font="HW"), "Keep the personality in the title. Set items and prices in a plain, open font.", True, "Fix 03 · fonts"))
S.append(compare(5, "04", "Allergens as tiny icons only.", "A symbol key at the bottom of page 2 doesn't help anyone. Icons alone are easy to miss and easy to misread.",
 menu([("Croissant ◆●", "790"), ("Brownie ◆▲●", "890"), ("Soup ▲", "1 890"), ("Salad ●", "2 290")], size=28),
 menu([("Croissant", "790"), ("<i style='font-size:20px;color:#8b6a2b'>gluten · milk</i>", ""), ("Brownie", "890"), ("<i style='font-size:20px;color:#8b6a2b'>gluten · nuts · egg</i>", "")], size=28),
 "Icon + word, right next to the dish. And train staff to answer “what's in it?” with a smile.", False, "Fix 04 · allergens"))
S.append(compare(6, "05", "Your online menu is a photo.", "Screen readers can't read text inside an image or a scanned PDF. Search engines struggle with it too.",
 f'<div style="background:#ddd;padding:20px"><div style="filter:blur(1.2px);transform:rotate(-1deg)">{menu(ITEMS, size=22)}</div><div style="font-family:RC;font-size:18px;color:#666;margin-top:10px">menu_photo_final.jpg</div></div>',
 f'<div style="background:#FBFAF6;padding:26px 30px;font-family:RC;font-size:22px;line-height:1.55;color:#151515">&lt;h2&gt;Menu&lt;/h2&gt;<br>Espresso — 690 Ft<br>Flat white — 990 Ft<br>Croissant — 790 Ft<br><span style="color:#8b6a2b">alt="Our winter menu: espresso…"</span></div>',
 "Put the menu on your site as real text. On Instagram, write the alt text (Advanced settings → Accessibility).", True, "Fix 05 · online"))
items = ["Strong contrast, even in dim light", "Type you can read at arm's length", "Plain font for items &amp; prices", "Allergens in words, next to the dish", "Menu online as real text + alt text"]
rows = "".join(f'<div style="display:flex;align-items:center;gap:26px;margin-top:34px"><div style="width:58px;height:58px;border:4px solid #151515;flex:none"></div><span style="font-size:42px">{t}</span></div>' for t in items)
S.append(page(7, f"""
<div class=an style="position:absolute;top:140px;left:64px;font-size:150px;line-height:.9">The readable<br>menu check</div>
<div style="position:absolute;top:470px;left:64px">{rows}</div>
<div class=hw style="position:absolute;top:1090px;left:560px;font-size:56px;color:{RED};transform:rotate(-5deg)">save this ↓</div>
""", label="Checklist"))
S.append(page(8, f"""
<img src="{ALI}" style="position:absolute;right:-60px;bottom:0;height:980px;filter:grayscale(1) contrast(1.2) brightness(.9) sepia(.25);-webkit-mask:linear-gradient(90deg,transparent 0,#000 30%),linear-gradient(transparent 0,#000 18%);-webkit-mask-composite:source-in">
<div style="position:absolute;top:170px;left:64px;width:640px">
<div class=serif style="font-size:108px;line-height:.95">Send me<br>your <span class=it style="color:{GOLD}">menu.</span></div>
<div style="font-size:34px;line-height:1.35;margin-top:44px;color:#d8d3c8">Comment MENU and I'll tell you the one change that makes it easier for everyone to read. Free.</div>
<div class=an style="font-size:150px;color:{GOLD};margin-top:30px">MENU</div>
<div class=hw style="font-size:46px;margin-top:6px;transform:rotate(-3deg)">— Ali, founder</div>
<div style="font-size:24px;color:#8c877c;margin-top:36px;width:540px">Írd kommentbe: MENU — megmondom, mitől lesz mindenkinek olvasható.</div></div>
""", dark=True, label="Free menu check"))

async def main():
    out = D/"out"/"c03"; out.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        for i, h in enumerate(S, 1):
            f = D/f"_c03_{i}.html"; f.write_text(h)
            await pg.goto(f.as_uri()); await pg.wait_for_timeout(500)
            await pg.screenshot(path=str(out/f"slide-{i}.png"))
        await b.close()
    from PIL import Image
    w, h = 540, 675; sh = Image.new('RGB', (w*4, h*2))
    for i in range(8): sh.paste(Image.open(out/f"slide-{i+1}.png").resize((w, h)), ((i%4)*w, (i//4)*h))
    sh.save(out/"contact.jpg", quality=85)
asyncio.run(main())
