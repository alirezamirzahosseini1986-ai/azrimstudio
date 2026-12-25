"""Test Nº06 — 'Your Instagram bio has one job.' Fictional bakery 'Morzsa'. Before: 3 lines that say nothing get crossed out. After: what · where/when · next tap, typed in."""
from reelbase import build, run, INK, PAPER, RED, GOLD
GREEN = "#1E7A4B"
BEF = ["Welcome to our page!", "Love · Coffee · Life", "DM for info"]
AFT = ["Sourdough bakery · Budapest XI", "Open Tue–Sun 7–15", "Order tomorrow’s bread ↓"]
TAGS = ["WHAT", "WHERE + WHEN", "NEXT TAP"]
bef = "".join(f'<div id=b{i} class=x style="left:36px;top:{300+i*58}px;font-family:IT;font-size:34px;color:#333;white-space:nowrap">{t}</div>' for i, t in enumerate(BEF))
aft = "".join(f'<div id=a{i} class=x style="left:36px;top:{300+i*58}px;font-family:IT;font-weight:600;font-size:34px;color:{INK};white-space:nowrap;overflow:hidden;width:0">{t}</div>' for i, t in enumerate(AFT))
tags = "".join(f'<div id=t{i} class="x lab" style="left:720px;top:{700+300+i*58+8}px;color:#fff;background:{GREEN};font-size:20px;padding:6px 12px;opacity:0">{t}</div>' for i, t in enumerate(TAGS))
stage = f"""
<div id=ph class=x style="left:70px;top:700px;width:620px;height:820px;border-radius:44px;background:{INK};padding:16px">
 <div class=x data-qa="overlap" style="left:16px;top:16px;right:16px;bottom:16px;border-radius:30px;background:#fff;overflow:hidden">
  <div class=x style="left:36px;top:40px;width:150px;height:150px;border-radius:50%;background:#E9D3A8;display:flex;align-items:center;justify-content:center;font-family:FR;font-style:italic;font-weight:900;font-size:54px;color:#7A4A1E">M</div>
  <div class=x style="left:220px;top:70px;width:340px;display:flex;justify-content:space-between;font-family:IT;text-align:center">
   <div><b style="font-size:34px">128</b><br><span style="font-size:20px;color:#555">posts</span></div><div><b style="font-size:34px">1,204</b><br><span style="font-size:20px;color:#555">followers</span></div><div><b style="font-size:34px">310</b><br><span style="font-size:20px;color:#555">following</span></div></div>
  <div class=x style="left:36px;top:230px;font-family:IT;font-weight:800;font-size:36px;color:{INK}">Morzsa Pékség</div>
  <svg id=st class=x style="left:0;top:0;overflow:visible" width=588 height=788></svg>
  {bef}{aft}
  <div id=bt class=x style="left:36px;top:520px;width:516px;height:76px;border-radius:14px;background:#2F6FED;color:#fff;font-family:IT;font-weight:700;font-size:30px;display:flex;align-items:center;justify-content:center">Follow</div>
  <div class=x style="left:36px;top:640px;display:flex;gap:18px">{''.join('<div style="width:160px;height:120px;background:#eee;border-radius:6px"></div>' for _ in range(3))}</div>
 </div></div>
{tags}
<div id=vd class="x big" style="left:700px;top:1420px;width:340px;text-align:center;font-size:58px;line-height:1.05;opacity:0"></div>"""
heads = [("h1", "Your Instagram bio<br>has one job.", 110), ("h2", "This one does<br><span style='color:#D7261E'>nothing.</span>", 124),
         ("h3", "Same bakery.<br><span style='color:#1E7A4B'>3 lines, 3 jobs.</span>", 112), ("h4", "Would you<br>follow now?", 124)]
scene = r"""
 const A=1.9, B=4.0, C=7.6;
 // strike out the empty lines
 let s=''; [0,1,2].forEach(i=>{const st=A+.4+i*.45, el=$('b'+i); if(T<st||T>B) return; const k=E((T-st)/.3);
   const x0=parseFloat(el.style.left), y=parseFloat(el.style.top)+24, w=el.getBoundingClientRect().width;
   s+=`<line x1="${x0-6}" y1="${y}" x2="${x0-6+(w+12)*k}" y2="${y}" stroke="#D7261E" stroke-width="6" stroke-linecap="round"/>`});
 $('st').innerHTML=s;
 [0,1,2].forEach(i=>{$('b'+i).style.opacity=1-cl((T-B)/.3)});
 // type the new lines
 [0,1,2].forEach(i=>{const st=B+.4+i*.9, k=cl((T-st)/.7), el=$('a'+i); el.style.width=(560*k)+'px';
   const tg=$('t'+i); tg.style.opacity=cl((T-st-.5)/.15); tg.style.translate=`${30*(1-E((T-st-.5)/.3))}px 0`});
 {const el=$('vd'); el.innerHTML = T<B ? '0 / 3' : '3 / 3'; el.style.color = T<B?'#D7261E':'#1E7A4B';
  el.style.opacity = T<B ? E((T-A-1.6)/.3)*(1-cl((T-B+.1)/.1)) : E((T-B-3.0)/.3)}
 // the follow button gets tapped at the end
 {const k=T>C+.6&&T<C+1.0?1:0; $('bt').style.scale = 1-0.05*k; $('bt').style.background = T>C+.8?'#e9e9e9':'#2F6FED'; $('bt').style.color=T>C+.8?'#111':'#fff'; $('bt').textContent = T>C+.8?'Following':'Follow'}
 inout('h1',0,A-.1,.25,60);inout('h2',A+.05,B,.25,60);inout('h3',B+.1,C,.25,60);inout('h4',C+.15,T4-.1,.25,60);
 if(T<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("bi", "Test · Nº06", heads, stage, scene,
             ["Line 1: what you make.", "Line 2: where and when.", "Line 3: the next tap."], "A bio that<br>gets the follow",
             "Does yours<br>pass?", "Comment 1 for yes, 2 for not yet. Or comment BIO and send me your @. I’ll rewrite your bio. Free.",
             "BIO", "Írd meg: 1 vagy 2? Vagy írd kommentbe: BIO — és megírom az újat.")
if __name__ == "__main__":
    run("bi", html)
