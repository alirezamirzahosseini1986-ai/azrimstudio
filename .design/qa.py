"""Azrim QA — layout checker for stills and motion frames.

Usage:
  python3 qa.py page.html [page2.html ...]            # stills
  python3 qa.py reel.html --sec 23 --step 0.1          # motion: samples setT(t) for t in [0, sec)
Options:
  --w 1080 --h 1920   canvas size (auto-detected from .s if omitted)
  --shots DIR         save annotated screenshots of failing frames

Checks (per frame):
  E1 text-on-text     ink boxes of two different visible text lines overlap
  E2 off-canvas       visible text ink leaves the canvas (or is clipped by an overflow:hidden box)
  W1 stroke-on-text   an SVG stroke (path/line/polyline/circle...) passes through a text ink box
  W2 tight-edge       text ink closer than 40px to canvas edge (safe-zone)
Elements with data-qa="ok" (or inside one) are skipped for the matching check.
Exit code 1 when any E* found.
"""
import asyncio, sys, json, pathlib, argparse
from playwright.async_api import async_playwright

JS = r"""
(opts) => {
  const W = opts.w, H = opts.h, INK = 0.17, SAFE = 40;
  const vis = el => {
    let o = 1;
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
      const cs = getComputedStyle(e);
      if (cs.display === 'none' || cs.visibility === 'hidden') return 0;
      o *= parseFloat(cs.opacity);
      if (o < 0.12) return 0;
    }
    return o;
  };
  // clip-path: inset(t r b l) → is point (x,y) inside every ancestor's clip?
  const clipOK = (el, x, y) => { for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
      const cp = getComputedStyle(e).clipPath; if (!cp || !cp.startsWith('inset(')) continue;
      const v = cp.slice(6, cp.indexOf(')')).trim().split(/\s+/).map(String); const r = e.getBoundingClientRect();
      const val = (q, L) => q.endsWith('%') ? parseFloat(q) / 100 * L : parseFloat(q) || 0;
      const [t, rr, b, l] = [v[0], v[1] ?? v[0], v[2] ?? v[0], v[3] ?? v[1] ?? v[0]];
      const T = r.top + val(t, r.height), R = r.right - val(rr, r.width), B = r.bottom - val(b, r.height), Lx = r.left + val(l, r.width);
      if (!(x >= Lx && x <= R && y >= T && y <= B)) return false; } return true; };
  const skip = (el, k) => { for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const q = e.getAttribute && e.getAttribute('data-qa'); if (q === 'ok' || q === k) return true; } return false; };
  const ctx = document.createElement('canvas').getContext('2d');
  const collect = () => { const lines = [];
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n, id = 0;
  while ((n = tw.nextNode())) {
    const txt = n.textContent.trim();
    if (!txt) continue;
    const el = n.parentElement;
    if (!el || el.closest('script,style,svg')) continue;
    const o = vis(el); if (!o) continue;
    const cs = getComputedStyle(el);
    ctx.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
    // split the text node into visual lines by character rects
    const raw = n.textContent, segs = []; const r = document.createRange();
    let cur = null, lastTop = null;
    for (let i = 0; i < raw.length; i++) {
      r.setStart(n, i); r.setEnd(n, i + 1);
      const q = r.getClientRects()[0]; if (!q || q.width === 0) continue;
      if (!cur || Math.abs(q.top - lastTop) > q.height * 0.5) { cur = { top: q.top, l: q.left, r: q.right, b: q.bottom, t: '' }; segs.push(cur); }
      lastTop = q.top; cur.top = Math.min(cur.top, q.top);
      cur.l = Math.min(cur.l, q.left); cur.r = Math.max(cur.r, q.right); cur.b = Math.max(cur.b, q.bottom); cur.t += raw[i];
    }
    for (const g of segs) {
      const lt = g.t.trim(); if (!lt) continue;
      const m = ctx.measureText(cs.textTransform === 'uppercase' ? lt.toUpperCase() : lt);
      const fa = m.fontBoundingBoxAscent, fd = m.fontBoundingBoxDescent, aa = m.actualBoundingBoxAscent, ad = m.actualBoundingBoxDescent;
      const h = g.b - g.top, k = h / (fa + fd || h);
      const ink = { l: g.l, r: g.r, t: g.top + (fa - aa) * k, b: g.top + (fa + ad) * k };
      lines.push({ id: id + ':' + lines.length, key: id + ':' + segs.indexOf(g), el, txt: lt.slice(0, 40), ink, o, fs: parseFloat(cs.fontSize) * k });
    }
    id++;
  }
  return lines; };
  const lines = collect();
  const nt = document.createElement('style'); nt.textContent='*{transform:none!important;rotate:none!important;scale:none!important;translate:none!important}'; document.head.appendChild(nt);
  const flat = new Map(collect().map(L => [L.key, L.ink])); nt.remove();
  const frame = el => { for (let e = el; e && e !== document.body; e = e.parentElement) if (getComputedStyle(e).transform !== 'none') return e; return null; };
  const out = [];
  const st = document.createElement('style'); st.textContent='*{pointer-events:auto!important}'; document.head.appendChild(st);
  const opaque = e => { if (['IMG','VIDEO','CANVAS'].includes(e.tagName)) return true; const cs = getComputedStyle(e);
    if (cs.backgroundImage && cs.backgroundImage !== 'none') return true;
    const m = cs.backgroundColor.match(/rgba?\(([^)]+)\)/); if (!m) return false; const v = m[1].split(',').map(parseFloat); return (v.length < 4 ? 1 : v[3]) * parseFloat(cs.opacity) > 0.6; };
  // which of the given elements are seen at (x,y), walking down the stack until an opaque blocker
  const seenAt = (x, y, els) => { const got = new Set(); if (x < 0 || y < 0 || x > innerWidth || y > innerHeight) return got;
    for (const e of document.elementsFromPoint(x, y)) { if (!clipOK(e, x, y)) continue; els.forEach((t, i) => { if ((e === t || t.contains(e) || e.contains(t)) && clipOK(t, x, y)) got.add(i); });
      if (got.size === els.length) break; if (!els.some(t => e.contains(t)) && opaque(e)) break; } return got; };
  const gVis = (g, x, y) => { if (x < 0 || y < 0 || x > innerWidth || y > innerHeight) return false; const svg = g.ownerSVGElement || g;
    for (const e of document.elementsFromPoint(x, y)) { if (e === g || e === svg || svg.contains(e)) return true; if (opaque(e)) return false; } return true; };
  const shown = L => { const k = L.ink; for (const [fx, fy] of [[.5,.5],[.2,.5],[.8,.5],[.5,.3],[.5,.7]]) if (seenAt(k.l + (k.r-k.l)*fx, k.t + (k.b-k.t)*fy, [L.el]).size) return true; return false; };
  const V = lines.filter(shown); lines.length = 0; lines.push(...V);
  const ov = (a, b) => Math.max(0, Math.min(a.r, b.r) - Math.max(a.l, b.l)) * Math.max(0, Math.min(a.b, b.b) - Math.max(a.t, b.t));
  for (let i = 0; i < lines.length; i++) for (let j = i + 1; j < lines.length; j++) {
    const A = lines[i], B = lines[j];
    if (A.id === B.id) continue;
    if (A.el.contains(B.el) || B.el.contains(A.el)) { /* nested spans: same flow, still check */ }
    const fa = frame(A.el), sameF = fa && fa === frame(B.el) && flat.has(A.key) && flat.has(B.key);
    if (sameF) { const fA = flat.get(A.key), fB = flat.get(B.key); if (ov(fA, fB) < 24) { continue; } }
    const a = ov(A.ink, B.ink);
    const oh = Math.min(A.ink.b, B.ink.b) - Math.max(A.ink.t, B.ink.t), ow = Math.min(A.ink.r, B.ink.r) - Math.max(A.ink.l, B.ink.l);
    if (a < 24 || oh < 3 || ow < 3) {
      // touching / cramped: horizontally overlapping, vertical gap < 6px
      const hx = Math.min(A.ink.r, B.ink.r) - Math.max(A.ink.l, B.ink.l);
      const gap = Math.max(A.ink.t, B.ink.t) - Math.min(A.ink.b, B.ink.b);
      if (hx > 10 && gap >= -2 && gap < Math.min(6, 0.05 * Math.max(A.fs, B.fs)) && !skip(A.el,'overlap') && !skip(B.el,'overlap')) out.push({ code: 'W3', msg: `cramped (${gap.toFixed(1)}px gap): "${A.txt}" / "${B.txt}"`, box: A.ink, box2: B.ink });
      continue;
    }
    const ix = (Math.max(A.ink.l,B.ink.l)+Math.min(A.ink.r,B.ink.r))/2, iy = (Math.max(A.ink.t,B.ink.t)+Math.min(A.ink.b,B.ink.b))/2;
    if (seenAt(ix, iy, [A.el, B.el]).size < 2) continue;
    if (skip(A.el, 'overlap') || skip(B.el, 'overlap')) continue;
    out.push({ code: 'E1', msg: `text-on-text: "${A.txt}" × "${B.txt}" (${Math.round(a)}px²)`, box: A.ink, box2: B.ink });
  }
  for (const L of lines) {
    const k = L.ink;
    if (skip(L.el, 'edge')) continue;
    if (k.l < 0 || k.t < 0 || k.r > W || k.b > H) out.push({ code: 'E2', msg: `off-canvas: "${L.txt}"`, box: k });
    else if (k.l < SAFE || k.r > W - SAFE || k.t < SAFE || k.b > H - SAFE) out.push({ code: 'W2', msg: `near edge: "${L.txt}"`, box: k });
    for (let e = L.el.parentElement; e && e !== document.body; e = e.parentElement) {
      const cs = getComputedStyle(e);
      if (cs.overflow === 'hidden' || cs.overflowX === 'hidden' || cs.overflowY === 'hidden') {
        const c = e.getBoundingClientRect();
        if (k.l < c.left - 1 || k.r > c.right + 1 || k.t < c.top - 1 || k.b > c.bottom + 1) { out.push({ code: 'E2', msg: `clipped: "${L.txt}"`, box: k }); }
        break;
      }
    }
  }
  // strokes through text
  const geos = [...document.querySelectorAll('svg path, svg line, svg polyline, svg polygon, svg circle, svg ellipse, svg rect')];
  for (const g of geos) {
    if (skip(g, 'stroke') || !vis(g)) continue;
    const cs = getComputedStyle(g);
    if (cs.stroke === 'none' || parseFloat(cs.strokeWidth) === 0) continue;
    let len; try { len = g.getTotalLength(); } catch (e) { continue; }
    if (!len) continue;
    const m = g.getScreenCTM(); if (!m) continue;
    const da = cs.strokeDasharray, doff = parseFloat(cs.strokeDashoffset) || 0;
    // honour draw-on animation (dasharray L, dashoffset d → visible [0, L-d])
    let visEnd = len;
    if (da && da !== 'none') { const d0 = parseFloat(da); if (d0 >= len * 0.95) visEnd = Math.max(0, len - doff); }
    const hits = new Set(); const hw = Math.max(0, parseFloat(cs.strokeWidth) * Math.hypot(m.a, m.b) / 2 - 2);
    for (let s = 0; s <= visEnd; s += 3) {
      const p = g.getPointAtLength(s), x = m.a * p.x + m.c * p.y + m.e, y = m.b * p.x + m.d * p.y + m.f;
      for (let i = 0; i < lines.length; i++) { const k = lines[i].ink; if (!hits.has(i) && x > k.l + 2 - hw && x < k.r - 2 + hw && y > k.t + 2 - hw && y < k.b - 2 + hw && gVis(g, Math.min(Math.max(x, k.l), k.r), Math.min(Math.max(y, k.t), k.b))) hits.add(i); }
    }
    for (const i of hits) out.push({ code: 'W1', msg: `stroke through text: "${lines[i].txt}"`, box: lines[i].ink });
  }
  // W4: text ink over solid SVG shapes (logos, letters drawn as SVG, icons)
  for (const g of geos) {
    if (skip(g, 'shape') || !vis(g)) continue;
    const cs = getComputedStyle(g); if (cs.fill === 'none' || cs.fillOpacity === '0' || parseFloat(cs.opacity) === 0) continue;
    const r = g.getBoundingClientRect(); if (r.width * r.height > 0.4 * W * H || r.width < 3 || r.height < 3) continue;
    for (const L of lines) { const k = L.ink;
      const ox = Math.min(k.r, r.right) - Math.max(k.l, r.left), oy = Math.min(k.b, r.bottom) - Math.max(k.t, r.top);
      if (ox > 4 && oy > 4) { const cx = Math.max(k.l, r.left) + ox/2, cy = Math.max(k.t, r.top) + oy/2;
        if (gVis(g, cx, cy))
          out.push({ code: 'W4', msg: `text over graphic <${g.tagName}>: "${L.txt}"`, box: k }); } }
  }
  // W5: text ink straddles the edge of an opaque box it is not inside (touching a card / product / frame)
  const boxes = [...document.querySelectorAll('body *')].filter(e => !e.closest('svg') && !skip(e, 'box') && vis(e) && opaque(e)).map(e => [e, e.getBoundingClientRect()])
    .filter(([e, r]) => r.width * r.height < 0.6 * W * H && r.width > 8 && r.height > 8);
  for (const L of lines) { const k = L.ink; if (skip(L.el, 'box')) continue;
    for (const [e, r] of boxes) { if (e.contains(L.el)) continue;
      const cxp = Math.min(Math.max((k.l + k.r) / 2, r.left + 1), r.right - 1), cyp = Math.min(Math.max((k.t + k.b) / 2, r.top + 1), r.bottom - 1);
      if (!gVis(e, cxp, cyp)) continue;
      const ox = Math.min(k.r, r.right) - Math.max(k.l, r.left), oy = Math.min(k.b, r.bottom) - Math.max(k.t, r.top);
      if (ox <= 2 || oy <= 2) { // near-miss: closer than 8px
        const gx = Math.max(r.left - k.r, k.l - r.right), gy = Math.max(r.top - k.b, k.t - r.bottom);
        if (gx < 8 && gy < 8 && Math.max(gx, gy) >= -2 && Math.max(gx, gy) < 8 && (ox > 0 || oy > 0)) out.push({ code: 'W5', msg: `text touching box <${e.tagName.toLowerCase()}${e.id ? '#' + e.id : ''}>: "${L.txt}"`, box: k });
        continue; }
      const inside = k.l >= r.left && k.r <= r.right && k.t >= r.top && k.b <= r.bottom;
      if (!inside) out.push({ code: 'W5', msg: `text crosses box edge <${e.tagName.toLowerCase()}${e.id ? '#' + e.id : ''}>: "${L.txt}"`, box: k });
    } }
  st.remove();
  return out;
}
"""

async def run(files, sec, step, w, h, shots):
    bad = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for f in files:
            pg = await b.new_page(viewport={"width": w or 1080, "height": h or 1920})
            await pg.goto(pathlib.Path(f).resolve().as_uri())
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(400)
            if not w or not h:
                dims = await pg.evaluate("(()=>{const s=document.querySelector('.s')||document.body;const r=s.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height)]})()")
                W, H = dims
                await pg.set_viewport_size({"width": W, "height": H})
            else:
                W, H = w, h
            has_t = await pg.evaluate("typeof window.setT==='function'")
            ts = [round(i * step, 3) for i in range(int(sec / step) + 1)] if (sec and has_t) else [None]
            seen = {}
            for t in ts:
                if t is not None:
                    await pg.evaluate(f"setT({t})")
                res = await pg.evaluate(JS, {"w": W, "h": H})
                for r in res:
                    key = (r["code"], r["msg"])
                    if key not in seen:
                        seen[key] = [t, t]
                    else:
                        seen[key][1] = t
                if shots and any(r["code"].startswith("E") for r in res):
                    pathlib.Path(shots).mkdir(parents=True, exist_ok=True)
                    boxes = [r["box"] for r in res] + [r["box2"] for r in res if "box2" in r]
                    await pg.evaluate("""(bs)=>{document.querySelectorAll('.__qa').forEach(e=>e.remove());for(const k of bs){const d=document.createElement('div');d.className='__qa';Object.assign(d.style,{position:'fixed',left:k.l+'px',top:k.t+'px',width:(k.r-k.l)+'px',height:(k.b-k.t)+'px',outline:'4px solid #ff00ff',zIndex:99999,pointerEvents:'none'});document.body.appendChild(d)}}""", boxes)
                    await pg.screenshot(path=f"{shots}/{pathlib.Path(f).stem}_{t if t is not None else 0}.png")
                    await pg.evaluate("document.querySelectorAll('.__qa').forEach(e=>e.remove())")
            errs = [k for k in seen if k[0].startswith("E")]
            bad += len(errs)
            print(f"\n== {f}  ({W}x{H}, {len(ts)} frame{'s' if len(ts)>1 else ''})  errors={len(errs)} warnings={len(seen)-len(errs)}")
            for (code, msg), (t0, t1) in sorted(seen.items()):
                when = "" if t0 is None else f"  t={t0}–{t1}s"
                print(f"  {code} {msg}{when}")
            await pg.close()
        await b.close()
    return bad

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--sec", type=float, default=0)
    ap.add_argument("--step", type=float, default=0.1)
    ap.add_argument("--w", type=int, default=0)
    ap.add_argument("--h", type=int, default=0)
    ap.add_argument("--shots", default="")
    a = ap.parse_args()
    sys.exit(1 if asyncio.run(run(a.files, a.sec, a.step, a.w, a.h, a.shots)) else 0)
