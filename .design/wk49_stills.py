import asyncio, pathlib
from playwright.async_api import async_playwright
D=pathlib.Path(__file__).parent
src=(D/"pr01.py").read_text().split("html = f")[0]; ns={"__file__":str(D/"pr01.py")}; exec(src, ns)
bar, PATTERN, NAVY, CREAM, INK, GOLD, RED, YEL, LOGO = [ns[k] for k in ("bar","PATTERN","NAVY","CREAM","INK","GOLD","RED","YEL","LOGO")]
c3=(D/"c03.py").read_text().split("\nS = []\n")[0]; n3={"__file__":str(D/"c03.py")}; exec(c3, n3); menu, ITEMS = n3['menu'], n3['ITEMS']
Y=1536
BOW=f"M-5 {Y} L 690 {Y} C 740 {Y}, 740 1450, 810 1500 C 740 1420, 650 1430, 670 1480 C 680 1520, 770 1520, 810 1500 C 850 1520, 940 1520, 950 1480 C 970 1430, 880 1420, 810 1500 C 880 1450, 880 {Y}, 930 {Y} L 1085 {Y} M 810 1500 L 770 1600 M 810 1500 L 855 1605"
css="""<link rel=stylesheet href="v2.css"><style>html,body{width:1080px;height:1920px} .s{height:1920px} .x{position:absolute}</style>"""
cover=f"""<!doctype html><html><head>{css}</head><body><div class=s>
<div class=meta style="top:270px;left:72px;font-size:24px">Azrim Studio — Reel · Premium Rebrand Nº 01</div>
<div class=x style="left:90px;top:360px">{bar(900, 470, True, -3)}</div>
<div class="x it" style="top:930px;left:72px;font-size:104px;line-height:.95">What if a Hungarian<br>chocolate wore</div>
<div class="x an" style="top:1150px;left:72px;font-size:220px;line-height:.9">KALOCSA?</div>
<svg width=1080 height=1920 style="position:absolute;inset:0;z-index:3"><path d="{BOW}" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class=x style="top:1600px;left:72px;font-size:30px;color:#6E6A60">Mi lenne, ha egy magyar csoki kalocsait viselne? (koncepció)</div>
<img class=logo src="{LOGO}" style="top:258px;right:72px;width:46px">
</div></body></html>"""
st_fri=f"""<!doctype html><html><head>{css}</head><body><div class="s dark">
<div class=meta style="top:250px;left:84px;font-size:24px;color:#EFEBE1">Azrim Studio — Mikulás makeover</div>
<div class="x it" style="top:320px;left:84px;font-size:100px;line-height:.98;color:#EFEBE1">This chocolate is<br>getting dressed up.</div>
<div class=x style="left:140px;top:760px">{bar(800, 420, False, -3)}</div>
<div class="x hw" style="top:1320px;left:120px;font-size:62px;color:{YEL};transform:rotate(-3deg)">guess the pattern → today's reel</div>
<div class=x style="top:1600px;left:84px;font-size:30px;color:#9C978B">Ez a csoki ünneplőbe öltözik. A mai reelben.</div>
</div></body></html>"""
st_thu=f"""<!doctype html><html><head>{css}</head><body><div class="s dark">
<div class=meta style="top:250px;left:84px;font-size:24px;color:#EFEBE1">Azrim Studio — 3 December</div>
<div class="x it" style="top:320px;left:84px;font-size:100px;line-height:.98;color:#EFEBE1">Can you read<br>this menu?</div>
<div class=x style="left:160px;top:680px;width:760px;transform:rotate(-2deg);box-shadow:0 30px 50px -20px rgba(0,0,0,.7)">{menu(ITEMS, font="HW", size=40, col="#bdb7aa", bg="#efe9dc")}</div>
<div class="x hw" style="top:1380px;left:120px;font-size:62px;color:#C9A84C;transform:rotate(-3deg)">5 cheap fixes in today's post</div>
<div class=x style="top:1600px;left:84px;font-size:30px;color:#9C978B">El tudja olvasni mindenki a menüdet?</div>
</div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1080,"height":1920})
        for name,h,out in (("pr01_cover",cover,"/home/claude/work/pr01"),("st1204",st_fri,"/home/claude/work/pr01"),("st1203",st_thu,"/home/claude/work/pr01")):
            f=D/f"_{name}.html"; f.write_text(h); await pg.goto(f.as_uri()); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f"{out}/{name}.png")
        await b.close()
asyncio.run(main())
