"""Carousel 04 — Your Christmas shop window: 5 rules. 8 slides."""
import asyncio, pathlib
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
_src = (D/"c02.py").read_text().split("\nS = []\n")[0]
ns = {"__file__": str(D/"c02.py")}; exec(_src, ns)
page, LOGO, ALI, RED, GOLD, Y = ns['page'], ns['LOGO'], ns['ALI'], ns['RED'], ns['GOLD'], ns['Y']

def window(inner, dark=False, w=450, h=520):
    glass = "#1c2430" if dark else "#dfe7ea"
    return f'''<div style="position:relative;width:{w}px;height:{h}px;background:#6d4a2d;padding:18px;box-shadow:0 20px 36px -16px rgba(0,0,0,.5)">
<div style="position:relative;width:100%;height:100%;background:{glass};overflow:hidden">{inner}</div></div>'''

def gift(x, y, s, c, r=0):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s*.8:.0f}px;background:{c};transform:rotate({r}deg)"><div style="position:absolute;left:45%;top:0;width:10%;height:100%;background:{GOLD}"></div><div style="position:absolute;top:40%;left:0;height:12%;width:100%;background:{GOLD}"></div></div>'
CLUTTER = "".join(gift(20+(i*67)%330, 250+(i*53)%170, 50+(i*13)%40, ["#c0392b","#2e7d32","#1565c0","#f9a825","#6a1b9a"][i%5], (i*17)%30-15) for i in range(14)) + \
  '<div style="position:absolute;top:20px;left:10px;right:10px;font-family:IT;font-weight:800;font-size:26px;line-height:1.3;color:#c0392b;transform:rotate(-4deg)">SALE!! -20% -30% NEW ARRIVALS GIFT CARDS OPEN SUNDAY</div>' + \
  "".join(f'<div style="position:absolute;left:{30+k*80}px;top:124px;width:14px;height:14px;border-radius:50%;background:{["#ffeb3b","#e91e63","#00e5ff"][k%3]}"></div>' for k in range(5))
HERO = gift(140, 230, 140, "#8b1e1e") + '<div style="position:absolute;top:60px;left:0;right:0;text-align:center;font-family:IS;font-style:italic;font-size:44px;color:#151515">The gift they’ll keep.</div><div style="position:absolute;top:130px;left:0;right:0;text-align:center;font-family:RC;font-size:16px;letter-spacing:.1em;color:#6e6a60">FROM 9 900 FT · INSIDE →</div>'

def compare(i, n, title, why, bad, good, fix, dark, label):
    c = "#EFEBE1" if dark else "#151515"
    return page(i, f"""
<div class=num style="position:absolute;top:120px;left:56px;font-size:150px;color:{GOLD if dark else '#151515'}">{n}</div>
<div class=ttl style="position:absolute;top:130px;left:290px;width:740px;font-size:66px">{title}</div>
<div class=why style="position:absolute;top:300px;left:64px;width:950px;font-size:30px;color:{'#cfcac0' if dark else '#3a3833'}">{why}</div>
<div style="position:absolute;top:440px;left:64px;transform:rotate(-2deg) scale(.92);transform-origin:0 0">{bad}</div>
<div style="position:absolute;top:440px;left:566px;transform:rotate(1.5deg) scale(.92);transform-origin:0 0">{good}</div>
<div class=an style="position:absolute;top:380px;left:64px;font-size:60px;color:{RED}">✕</div>
<div class=an style="position:absolute;top:380px;left:566px;font-size:60px;color:{GOLD}">✓</div>
<div class=fix style="top:960px;width:950px;color:{c}"><b>THE FIX</b><br>{fix}</div>
""", dark=dark, label=label)

S = []
S.append(page(1, f"""
<div class=an style="position:absolute;top:140px;left:56px;font-size:150px;line-height:1.02">Your Christmas<br>window.</div>
<div class=it style="position:absolute;top:470px;left:64px;width:470px;font-size:64px;line-height:1.02">5 rules that make people stop.</div>
<div style="position:absolute;top:440px;left:600px;transform:rotate(3deg) scale(.86);transform-origin:0 0">{window(HERO)}</div>
<div class=hw style="position:absolute;top:1060px;left:70px;font-size:46px;transform:rotate(-4deg)">swipe →</div>
""", label="Shop windows, explained"))
S.append(compare(2, "01", "One hero, not the whole shop.", "A window with everything in it reads as nothing. From the pavement, the eye needs one thing to land on.",
 window(CLUTTER), window(HERO), "Pick one product or one gift idea. Everything else lives inside the shop.", True, "Rule 01 · one hero"))
S.append(compare(3, "02", "It's dark by 4 pm. Light it.", "In December the sun sets around 4 in Budapest. An unlit window disappears for most of the shopping evening.",
 window(HERO, dark=True), window(HERO + '<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 55%,rgba(255,220,150,.55),transparent 60%)"></div>', dark=False),
 "A warm spotlight on the hero product, on a timer until closing. Warm white, not cold blue.", False, "Rule 02 · light"))
msg_bad = '<div style="position:absolute;bottom:20px;left:20px;font-family:HW;font-size:22px;color:#555">merry xmas from all of us at the shop, open mon-sat 10-18 sun 10-14, gift cards available</div>'
msg_good = '<div style="position:absolute;top:150px;left:0;right:0;text-align:center;font-family:AN;font-size:70px;color:#151515">GIFTS FROM<br>4 990 FT</div>'
S.append(compare(4, "03", "One big message at eye level.", "Small text at the bottom of the glass is read by nobody walking past. Big text at eye height is read by everyone.",
 window(msg_bad), window(msg_good), "One line, big enough to read from across the street. Put it where faces are, not where feet are.", True, "Rule 03 · message"))
S.append(compare(5, "04", "Empty space is the luxury.", "Premium shops show less. Space around a product tells people it's worth looking at.",
 window(CLUTTER), window(gift(160, 260, 120, "#151515") + '<div style="position:absolute;top:80px;left:0;right:0;text-align:center;font-family:IS;font-style:italic;font-size:40px;color:#151515">Less, but better.</div>'),
 "Remove half of what's in the window. Then remove a bit more.", False, "Rule 04 · space"))
S.append(compare(6, "05", "Let the window work after closing.", "People pass at night and on Sundays. Give them a next step that doesn't need the door to be open.",
 window(HERO + '<div style="position:absolute;bottom:16px;left:0;right:0;text-align:center;font-family:IT;font-size:20px;color:#555">CLOSED</div>'),
 window(HERO + '<div style="position:absolute;bottom:20px;right:20px;width:90px;height:90px;background:repeating-conic-gradient(#151515 0 25%,#fff 0 50%) 0 0/18px 18px;border:6px solid #fff"></div><div style="position:absolute;bottom:40px;left:22px;font-family:RC;font-size:16px;color:#151515">ORDER ONLINE →</div>'),
 "A QR code to your shop page or Instagram, and your opening hours, big and clear.", True, "Rule 05 · after hours"))
items = ["One hero product or gift idea", "A warm spotlight on a timer", "One big message at eye level", "Half the stuff, double the space", "QR code + opening hours"]
rows = "".join(f'<div style="display:flex;align-items:center;gap:26px;margin-top:34px"><div style="width:58px;height:58px;border:4px solid #151515;flex:none"></div><span style="font-size:42px">{t}</span></div>' for t in items)
S.append(page(7, f"""
<div class=an style="position:absolute;top:140px;left:64px;font-size:150px;line-height:1.02">The window<br>check</div>
<div style="position:absolute;top:470px;left:64px">{rows}</div>
<div class=hw style="position:absolute;top:1090px;left:560px;font-size:56px;color:{RED};transform:rotate(-5deg)">save this ↓</div>
""", label="Checklist"))
S.append(page(8, f"""
<img src="{ALI}" style="position:absolute;right:-60px;bottom:0;height:980px;filter:grayscale(1) contrast(1.2) brightness(.9) sepia(.25);-webkit-mask:linear-gradient(90deg,transparent 0,#000 30%),linear-gradient(transparent 0,#000 18%);-webkit-mask-composite:source-in">
<div style="position:absolute;top:170px;left:64px;width:640px">
<div class=serif style="font-size:108px;line-height:.95">Send me<br>your <span class=it style="color:{GOLD}">window.</span></div>
<div style="font-size:34px;line-height:1.35;margin-top:44px;color:#d8d3c8">Comment WINDOW and DM me a photo. I'll reply with the one change that makes people stop. Free.</div>
<div class=an style="font-size:140px;color:{GOLD};margin-top:30px">WINDOW</div>
<div class=hw style="font-size:46px;margin-top:6px;transform:rotate(-3deg)">— Ali, founder</div>
<div style="font-size:24px;color:#8c877c;margin-top:36px;width:540px">Írd kommentbe: WINDOW — küldd el a kirakatod fotóját.</div></div>
""", dark=True, label="Free window check"))

async def main():
    out = D/"out"/"c04"; out.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        for i, h in enumerate(S, 1):
            f = D/f"_c04_{i}.html"; f.write_text(h)
            await pg.goto(f.as_uri()); await pg.wait_for_timeout(500)
            await pg.screenshot(path=str(out/f"slide-{i}.png"))
        await b.close()
    from PIL import Image
    w, h = 540, 675; sh = Image.new('RGB', (w*4, h*2))
    for i in range(8): sh.paste(Image.open(out/f"slide-{i+1}.png").resize((w, h)), ((i%4)*w, (i//4)*h))
    sh.save(out/"contact.jpg", quality=85)
asyncio.run(main())
