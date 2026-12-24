"""Logo Stories Nº10 — 'This o is a button.' Fictional tailor shop 'gomb' (= button). The o becomes a 4-hole button; a gold thread stitches an X and runs on as the underline."""
from reelbase import build, run, INK, PAPER, RED, GOLD
IVORY = "#EADFC8"
def btn(sz, col=IVORY, rim="#C9B48E", hole=INK):
    return (f'<svg width={sz} height={sz} viewBox="-50 -50 100 100"><circle r="46" fill="{col}" stroke="{rim}" stroke-width="5"/><circle r="34" fill="none" stroke="{rim}" stroke-width="2"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="6.5" fill="{hole}"/>' for x, y in ((-12, -12), (12, -12), (-12, 12), (12, 12)))
            + f'<path d="M-12,-12 L12,12 M12,-12 L-12,12" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/></svg>')
stage = f"""
<div id=wm class=x style="left:0;right:0;top:880px;text-align:center;font-family:FR;font-weight:900;font-size:270px;line-height:1.1;color:{INK};white-space:nowrap"><span id=wi>g<span id=oo style="display:inline-block">o</span>mb</span></div>
<svg id=ov class=x data-qa="overlap" style="left:0;top:0;z-index:5" width=1080 height=1920></svg>
<div id=sub class="x lab" style="left:0;right:0;top:1290px;text-align:center;color:#7a6a55;font-size:28px;opacity:0">szabóság · Budapest</div>
<div id=apps class=x style="left:72px;top:1420px;width:936px;height:320px">
 <div id=a0 class=x style="left:0;top:0;width:290px;height:290px;display:flex;align-items:center;justify-content:center">
  <div style="width:270px;height:120px;background:{INK};border-left:10px solid {GOLD};border-right:10px solid {GOLD};display:flex;align-items:center;justify-content:center;gap:14px">
   {btn(62)}<div style="font-family:FR;font-weight:900;font-size:56px;color:#F4EEDF">gomb</div></div></div>
 <div id=a1 class=x style="left:323px;top:0;width:290px;height:290px;display:flex;align-items:center;justify-content:center">
  <div style="width:200px;height:250px;background:#fff;box-shadow:0 10px 26px rgba(0,0,0,.16);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px">
   {btn(110)}<div class=lab style="font-size:20px;color:{INK}">gomb · tailor</div></div></div>
 <div id=a2 class=x style="left:646px;top:0;width:290px;height:290px;display:flex;flex-direction:column;align-items:center;justify-content:center">
  <div style="width:48px;height:48px;border-radius:12px;background:{INK};display:flex;align-items:center;justify-content:center">{btn(40)}</div><div class=lab style="color:{INK};margin-top:24px;font-size:26px">48 px ✓</div></div>
</div>"""
heads = [("h1", "This o is<br>a button.", 140), ("h2", "A tailor shop<br>called <span style='color:#B3261E'>gomb</span>.", 116),
         ("h3", "The stitch<br>is the underline.", 116), ("h4", "Sewn into<br><span style='color:#1E7A4B'>the name.</span>", 124)]
scene = r"""
 const A=1.9, B=3.4, S=4.3, Z=6.9;
 const o=$('oo').getBoundingClientRect(), cx=o.left+o.width/2, cy=o.top+o.height*0.62, R=o.width*0.47;
 let s='';
 // red ring while naming the shop
 if(T>A+.3&&T<B+.2){const k=E((T-A-.3)/.35),L=2*Math.PI*R*1.35;
   s+=`<circle cx="${cx}" cy="${cy}" r="${R*1.35}" fill="none" stroke="#D7261E" stroke-width="9" stroke-dasharray="${L}" stroke-dashoffset="${L*(1-k)}" transform="rotate(-90 ${cx} ${cy})" opacity="${1-cl((T-B)/.2)}"/>`}
 // the o turns into a button
 const b=BK((T-B)/.5), bon=T>=B;
 $('oo').style.opacity=bon?0:1;
 if(bon){const r=R*(.5+.5*b), h=r*.27;
   s+=`<g opacity="${cl((T-B)/.1)}"><circle cx="${cx}" cy="${cy}" r="${r}" fill="#EADFC8" stroke="#151515" stroke-width="${r*.12}"/><circle cx="${cx}" cy="${cy}" r="${r*.72}" fill="none" stroke="#C9B48E" stroke-width="4"/>`+
      [[-1,-1],[1,-1],[-1,1],[1,1]].map(([x,y])=>`<circle cx="${cx+x*h}" cy="${cy+y*h}" r="${r*.13}" fill="#151515"/>`).join('')+`</g>`;
   // gold thread: X stitch, then out to the right and back under the word
   const w=$('wi').getBoundingClientRect(), base=w.top+w.height*.95;
   const t1=`M${cx-h},${cy-h} L${cx+h},${cy+h}`, t2=`M${cx+h},${cy-h} L${cx-h},${cy+h}`;
   const tail=`M${cx-h},${cy+h} C ${cx-h-60},${cy+h+90} ${w.right-40},${base+14} ${w.right},${base} S ${w.left+60},${base+26} ${w.left+20},${base+6}`;
   const k1=E((T-S)/.35), k2=E((T-S-.35)/.35), k3=IO((T-S-.7)/1.0);
   s+=`<path d="${t1}" stroke="#C9A84C" stroke-width="10" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="${1-k1}" fill="none"/>`+
      `<path d="${t2}" stroke="#C9A84C" stroke-width="10" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="${1-k2}" fill="none"/>`+
      `<path d="${tail}" stroke="#C9A84C" stroke-width="7" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="${1-k3}" fill="none"/>`;
 }
 $('ov').innerHTML=s;
 // after Z: word moves up a little to make room
 const z=IO((T-Z)/.6); $('wm').style.translate=`0 ${-120*z}px`; $('ov').style.transform=`translateY(${-120*z}px)`;
 $('sub').style.opacity=E((T-Z-.2)/.4); $('sub').style.translate=`0 ${-60*z}px`;
 [0,1,2].forEach(i=>{const st=Z+.5+i*.45,q=BK((T-st)/.4),el=$('a'+i);el.style.opacity=cl((T-st)/.1);el.style.scale=.5+.5*q});
 inout('h1',0,A-.1,.25,60);inout('h2',A+.05,S,.25,60);inout('h3',S+.1,Z,.25,60);inout('h4',Z+.15,T4-.1,.25,60);
 if(T<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("gm", "Logo stories · Nº10", heads, stage, scene,
             ["Find the object in the name.", "Change one letter only.", "Keep the rest quiet."], "How a name<br>becomes a logo",
             "Would you<br>shop here?", "Comment 1 for yes, 2 for no. Or comment LOGO with your shop’s name and I’ll sketch the idea. Free.",
             "1 or 2?", "Írd meg: 1 vagy 2? Vagy írd kommentbe: LOGO — és a boltod nevét.", css="#h2{line-height:1.16!important}")
if __name__ == "__main__":
    run("gm", html)
