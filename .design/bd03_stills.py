import asyncio, pathlib
from playwright.async_api import async_playwright
D=pathlib.Path(__file__).parent; W=pathlib.Path("/home/claude/work/bd03")
src=(D/"bd03.py").read_text().split("SCENES = [")[0]; ns={"__file__":str(D/"bd03.py")}; exec(src, ns)
B1,A1,B2,A2,LOGO,GOLD,RED=ns['B1'],ns['A1'],ns['B2'],ns['A2'],ns['LOGO'],ns['GOLD'],ns['RED']
Y=1536
HB=f"M-5 {Y} L 690 {Y} L 725 {Y-20} L 755 {Y+12} L 790 {Y-140} L 835 {Y+110} L 870 {Y-40} L 900 {Y} L 1085 {Y}"
css="""<link rel=stylesheet href="v2.css"><style>html,body{width:1080px;height:1920px} .s{height:1920px} .x{position:absolute}
.fr{position:absolute;overflow:hidden;box-shadow:0 30px 50px -18px rgba(0,0,0,.5)} .board{position:absolute;inset:0;font-family:IT;transform-origin:0 0}</style>"""
def mini(html,w,h,s): return f'<div style="position:absolute;left:0;top:0;width:900px;height:860px;transform:scale({s});transform-origin:0 0">{html}</div>'
cover=f"""<!doctype html><html><head>{css}</head><body><div class=s>
<div class=meta style="top:270px;left:72px;font-size:24px">Azrim Studio — Reel · Brand Doctor Nº 03</div>
<div class=fr style="left:60px;top:360px;width:450px;height:430px;transform:rotate(-4deg)">{mini(B1,450,430,.5)}</div>
<div class=fr style="left:570px;top:380px;width:450px;height:430px;transform:rotate(3deg)">{mini(A1,450,430,.5)}</div>
<div class="x hw" style="top:830px;left:110px;font-size:50px;color:{RED};transform:rotate(-4deg)">before</div>
<div class="x hw" style="top:840px;left:720px;font-size:50px;transform:rotate(3deg)">after</div>
<div class="x it" style="top:1000px;left:72px;font-size:112px;line-height:.92">I fixed 3</div>
<div class="x an" style="top:1120px;left:72px;font-size:150px;line-height:.9">Christmas<br>market signs.</div>
<svg width=1080 height=1920 style="position:absolute;inset:0;z-index:3"><path d="{HB}" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class=x style="top:1590px;left:72px;font-size:30px;color:#6E6A60">3 karácsonyi vásári tábla, javítva.</div>
<img class=logo src="{LOGO}" style="top:258px;right:72px;width:46px">
</div></body></html>"""
story=f"""<!doctype html><html><head>{css}</head><body><div class="s dark">
<div class=meta style="top:250px;left:84px;font-size:24px;color:#EFEBE1">Azrim Studio — 2-second test</div>
<div class="x it" style="top:320px;left:84px;font-size:100px;line-height:.98;color:#EFEBE1">Can you read this<br>in 2 seconds?</div>
<div class=fr style="left:90px;top:640px;width:900px;height:860px">{B1}</div>
<div class="x hw" style="top:1540px;left:110px;font-size:60px;color:#C9A84C;transform:rotate(-3deg)">neither can your customers → today's reel</div>
<div class=x style="top:1650px;left:84px;font-size:30px;color:#9C978B">El tudod olvasni 2 másodperc alatt?</div>
</div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1080,"height":1920})
        for name,h in (("bd03_cover",cover),("st1201",story)):
            f=D/f"_{name}.html"; f.write_text(h); await pg.goto(f.as_uri()); await pg.wait_for_timeout(700)
            await pg.screenshot(path=str(W/f"{name}.png"))
        await b.close()
asyncio.run(main())
