"""Find an ellipse (rotated -3deg) that fully encloses target text lines and crosses no text ink.
usage: python3 fitcircle.py page.html t 'substr1|substr2' """
import asyncio, sys, pathlib, math, json
from playwright.async_api import async_playwright
sys.path.insert(0, str(pathlib.Path(__file__).parent))
QA = (pathlib.Path(__file__).parent/"qa.py").read_text()
JS = QA[QA.index('JS = r"""')+9:QA.index('"""\n\nasync def run')]
# reuse collector: expose lines via a variant
JS2 = JS.replace("  const out = [];", "  window.__lines = lines.map(L=>({txt:L.txt, ink:L.ink})); const out = [];", 1)
async def main(f, t, targets):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto(pathlib.Path(f).resolve().as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
        await pg.evaluate(f"setT({t})")
        await pg.evaluate(JS2, {"w":1080,"h":1920})
        L = await pg.evaluate("window.__lines")
        await b.close()
    tg = [l for l in L if any(s in l["txt"] for s in targets.split("|"))]
    others = [l for l in L if l not in tg]
    assert tg, "no target"
    x0 = min(l["ink"]["l"] for l in tg); x1 = max(l["ink"]["r"] for l in tg)
    y0 = min(l["ink"]["t"] for l in tg); y1 = max(l["ink"]["b"] for l in tg)
    th = math.radians(-3); best = None
    def pts(cx, cy, rx, ry):
        for k in range(360):
            a = math.radians(k); x, y = rx*math.cos(a), ry*math.sin(a)
            yield cx + x*math.cos(th) - y*math.sin(th), cy + x*math.sin(th) + y*math.cos(th)
    def inside(cx, cy, rx, ry, x, y):
        dx, dy = x-cx, y-cy; u = dx*math.cos(-th) - dy*math.sin(-th); v = dx*math.sin(-th) + dy*math.cos(-th)
        return (u/rx)**2 + (v/ry)**2 < 1
    for cx in range(int(x0)-60, int(x1)+60, 6):
        for cy in range(int(y0)-40, int(y1)+40, 4):
            for rx in range(int((x1-x0)/2)+10, 520, 8):
                if cx-rx < 20 or cx+rx > 1060: continue
                for ry in range(int((y1-y0)/2)+8, 260, 4):
                    # all target corners inside (with 10px margin)
                    if not all(inside(cx,cy,rx-10,ry-6,x,y) for l in tg for x in (l["ink"]["l"],l["ink"]["r"]) for y in (l["ink"]["t"],l["ink"]["b"])): continue
                    bad = False
                    for x, y in pts(cx, cy, rx, ry):
                        for l in L:
                            k = l["ink"]
                            if k["l"]-6 < x < k["r"]+6 and k["t"]-6 < y < k["b"]+6: bad = True; break
                        if bad: break
                    if not bad:
                        area = rx*ry
                        if best is None or area < best[0]: best = (area, cx, cy, rx, ry)
                    break  # smallest ry that encloses for this rx
    print(json.dumps(best[1:] if best else None))
asyncio.run(main(sys.argv[1], float(sys.argv[2]), sys.argv[3]))
