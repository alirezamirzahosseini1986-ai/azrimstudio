import asyncio, pathlib
from playwright.async_api import async_playwright
D=pathlib.Path(__file__).parent
src=(D/"c04.py").read_text().split("\nS = []\n")[0]; ns={"__file__":str(D/"c04.py")}; exec(src, ns)
window, CLUTTER = ns['window'], ns['CLUTTER']
html=f"""<!doctype html><html><head><link rel=stylesheet href="v2.css"><style>html,body{{width:1080px;height:1920px}} .s{{height:1920px}} .x{{position:absolute}}</style></head><body><div class="s dark">
<div class=meta style="top:250px;left:84px;font-size:24px;color:#EFEBE1">Azrim Studio — window check</div>
<div class="x it" style="top:320px;left:84px;font-size:100px;line-height:.98;color:#EFEBE1">Does your window<br>look like this?</div>
<div class=x style="left:215px;top:640px;transform:rotate(-2deg) scale(1.4);transform-origin:0 0">{window(CLUTTER)}</div>
<div class="x hw" style="top:1460px;left:110px;font-size:60px;color:#C9A84C;transform:rotate(-3deg)">5 rules to fix it → today's post</div>
<div class=x style="top:1620px;left:84px;font-size:30px;color:#9C978B">Így néz ki a kirakatod? 5 szabály a mai posztban.</div>
</div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1080,"height":1920})
        f=D/"_st1207.html"; f.write_text(html); await pg.goto(f.as_uri()); await pg.wait_for_timeout(700)
        await pg.screenshot(path="/home/claude/work/st1207.png"); await b.close()
asyncio.run(main())
