"""Brand Doctor Nº04 — 'Your January sale post is invisible.' Fictional knitwear shop 'gyapjú'. Before: 4 discounts, 6 fonts, 0 products. After: one number, one product, one date."""
from reelbase import build, run, INK, PAPER, RED, GOLD
YEL, PINE = "#F3DE2C", "#1F3D30"
SCARF = """<svg width=420 height=300 viewBox="0 0 420 300" data-qa="shape">
 <defs><clipPath id=sc><rect x="20" y="30" width="380" height="96" rx="40"/><rect x="290" y="100" width="84" height="164" rx="10"/></clipPath></defs>
 <g clip-path="url(#sc)"><rect width=420 height=300 fill="#B3261E"/>
  <rect y=60 width=420 height=16 fill="#EFEBE1"/><rect y=92 width=420 height=10 fill="#EFEBE1"/>
  <rect x=300 y=150 width=90 height=14 fill="#EFEBE1"/><rect x=300 y=180 width=90 height=10 fill="#EFEBE1"/></g>
 <g stroke="#B3261E" stroke-width="5" stroke-linecap="round">""" + "".join(f'<line x1="{312+i*11}" y1="262" x2="{310+i*11}" y2="292"/>' for i in range(7)) + "</g></svg>"
stage = f"""
<div id=pw class=x style="left:140px;top:720px;width:800px;height:1000px">
 <div id=pb class=x data-qa="overlap" style="left:0;top:0;width:800px;height:1000px;background:{YEL};overflow:hidden;transform-origin:0 0">
  <div class=x style="left:40px;top:40px;font-family:AN;font-size:150px;line-height:1;color:{RED};transform:rotate(-4deg)">MEGA SALE!!!</div>
  <div id=d0 class=x style="left:50px;top:240px;font-family:SY;font-weight:800;font-size:104px;color:#2433C2">-10%</div>
  <div id=d1 class=x style="left:480px;top:270px;font-family:BG;font-weight:700;font-size:96px;color:#E0217D">-20%</div>
  <div id=d2 class=x style="left:50px;top:470px;font-family:FR;font-style:italic;font-weight:900;font-size:118px;color:#0F8A4A">-30%</div>
  <div id=d3 class=x style="left:420px;top:490px;font-family:UB;font-size:92px;color:{INK}">-50%*</div>
  <div class=x style="left:60px;top:720px;width:680px;font-family:BM;font-size:64px;line-height:1;color:#fff;background:{RED};padding:22px 30px;text-align:center">BUY NOW!!</div>
  <div class=x style="left:60px;top:880px;font-family:IT;font-size:26px;color:#555">*selected items only. Not valid with other offers. T&amp;C apply.</div>
 </div>
 <svg id=mk class=x data-qa="overlap" style="left:0;top:0;overflow:visible" width=800 height=1000></svg>
 <div id=pa class=x data-qa="overlap" style="left:0;top:0;width:800px;height:1000px;background:{PINE};overflow:hidden;clip-path:inset(0 0 0 100%);transform-origin:0 0">
  <div class=x style="left:0;right:0;top:70px;text-align:center;font-family:FR;font-weight:900;font-size:260px;line-height:1;color:{GOLD}">−30%</div>
  <div class=x style="left:0;right:0;top:350px;text-align:center;font-family:IT;font-weight:600;font-size:46px;color:#F4EEDF">on every scarf</div>
  <div class=x style="left:190px;top:440px">{SCARF}</div>
  <div class=x style="left:0;right:0;top:790px;text-align:center" ><span class=lab style="display:inline-block;border:3px solid {GOLD};color:#F4EEDF;font-size:30px;padding:16px 28px">until 10 January</span></div>
  <div class=x style="left:0;right:0;top:900px;text-align:center;font-family:FR;font-style:italic;font-weight:700;font-size:48px;color:#F4EEDF">gyapjú</div>
 </div>
 <div id=n1 class="x big" style="left:0;width:440px;top:600px;text-align:center;font-size:120px;opacity:0">1</div>
 <div id=n2 class="x big" style="left:360px;width:440px;top:600px;text-align:center;font-size:120px;opacity:0;color:{GOLD}">2</div>
</div>"""
heads = [("h1", "Your January sale<br>post is invisible.", 108), ("h2", "4 discounts. 6 fonts.<br><span style='color:#D7261E'>0 products.</span>", 108),
         ("h3", "Same shop.<br><span style='color:#1E7A4B'>One offer.</span>", 120), ("h4", "Which one would<br>you stop for?", 112)]
scene = r"""
 const A=1.9, B=4.1, C=7.0;
 // red marks: count the discounts
 const pw=$('pw').getBoundingClientRect(); let s='';
 [0,1,2,3].forEach(i=>{const st=A+.35+i*.3; if(T<st||T>B+.6) return; const r=$('d'+i).getBoundingClientRect();
   const k=E((T-st)/.3), cx=r.left+r.width/2-pw.left, cy=r.top+r.height/2-pw.top, rx=r.width*.62, ry=r.height*.62, L=2*Math.PI*Math.max(rx,ry);
   s+=`<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="none" stroke="#D7261E" stroke-width="8" stroke-dasharray="${L}" stroke-dashoffset="${L*(1-k)}" transform="rotate(-6 ${cx} ${cy})"/>`+
      `<circle cx="${cx+rx*.9}" cy="${cy-ry*.9}" r="${30*BK((T-st-.2)/.3)}" fill="#D7261E"/><text x="${cx+rx*.9}" y="${cy-ry*.9+13}" text-anchor="middle" font-family="AN" font-size="40" fill="#fff" opacity="${cl((T-st-.3)/.1)}">${i+1}</text>`});
 $('mk').innerHTML=s; $('mk').style.opacity=1-cl((T-B)/.3);
 // wipe to after
 {const k=IO((T-B)/.7); $('pa').style.clipPath=`inset(0 0 0 ${100*(1-k)}%)`}
 // split: 1 | 2
 {const k=IO((T-C)/.6), sc=1-.45*k;
  $('pb').style.transform=`translate(${-80*k}px,${40*k}px) scale(${sc})`;
  $('pa').style.transform=`translate(${440*k}px,${40*k}px) scale(${sc})`;
  $('pa').style.clipPath = T>=C?'none':$('pa').style.clipPath;
  [['n1',C+.5],['n2',C+.7]].forEach(([id,st])=>{const q=BK((T-st)/.35),el=$(id);el.style.opacity=cl((T-st)/.1);el.style.scale=.5+.5*q})}
 $('n1').style.translate='-80px 0';$('n2').style.translate='80px 0';
 inout('h1',0,A-.1,.25,60);inout('h2',A+.05,B,.25,60);inout('h3',B+.1,C,.25,60);inout('h4',C+.15,T4-.1,.25,60);
 if(T<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("sp", "Brand Doctor · Nº04", heads, stage, scene,
             ["One number.", "One product.", "One date."], "A sale post<br>people read",
             "1 or 2?<br>Be honest.", "Comment 1 or 2. Or comment SALE and send me your January post. I’ll show you what to cut. Free.",
             "SALE", "Írd meg: 1 vagy 2? Vagy írd kommentbe: SALE — és küldd el a januári posztod.")
if __name__ == "__main__":
    run("sp", html)
