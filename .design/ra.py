"""Logo Stories Nº11 — 'This ó is a clock.' Fictional watchmaker 'óra' (= clock/watch). The o becomes the dial, the accent becomes the minute hand; it sweeps to midnight."""
from reelbase import build, run, INK, PAPER, RED, GOLD
IVORY = "#F4EEDF"
def dial(sz, face=IVORY, ink=INK):
    ticks = "".join(f'<line x1="0" y1="-30" x2="0" y2="-36" stroke="{ink}" stroke-width="3" transform="rotate({a})"/>' for a in range(0, 360, 30))
    return (f'<svg width={sz} height={sz} viewBox="-50 -50 100 100"><circle r="42" fill="{face}" stroke="{ink}" stroke-width="10"/>{ticks}'
            f'<line x1="0" y1="0" x2="0" y2="-28" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/><line x1="0" y1="0" x2="0" y2="-18" stroke="{ink}" stroke-width="7" stroke-linecap="round"/><circle r="5" fill="{GOLD}"/></svg>')
stage = f"""
<div id=wm class=x style="left:0;right:0;top:880px;text-align:center;font-family:FR;font-weight:900;font-size:300px;line-height:1.1;color:{INK};white-space:nowrap"><span id=wi><span id=oo style="display:inline-block">o</span>ra</span></div>
<svg id=ov class=x data-qa="overlap" style="left:0;top:0;z-index:5" width=1080 height=1920></svg>
<div id=sub class="x lab" style="left:0;right:0;top:1300px;text-align:center;color:#7a6a55;font-size:28px;opacity:0">órásmester · Budapest</div>
<div id=apps class=x style="left:72px;top:1420px;width:936px;height:320px">
 <div id=a0 class=x style="left:0;top:0;width:290px;height:290px;display:flex;align-items:center;justify-content:center">
  <div style="width:250px;height:250px;border-radius:50%;background:{INK};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px">
   {dial(96, IVORY, INK)}<div style="font-family:FR;font-weight:900;font-size:46px;color:{IVORY}">óra</div></div></div>
 <div id=a1 class=x style="left:323px;top:0;width:290px;height:290px;display:flex;align-items:center;justify-content:center">
  <div style="width:230px;height:180px;background:#1F3D30;border:4px solid {GOLD};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px">
   {dial(80, IVORY, INK)}<div class=lab style="font-size:18px;color:{IVORY}">óra · since 2027</div></div></div>
 <div id=a2 class=x style="left:646px;top:0;width:290px;height:290px;display:flex;flex-direction:column;align-items:center;justify-content:center">
  <div style="width:48px;height:48px;border-radius:12px;background:{INK};display:flex;align-items:center;justify-content:center">{dial(42, IVORY, INK)}</div><div class=lab style="color:{INK};margin-top:24px;font-size:26px">48 px ✓</div></div>
</div>"""
heads = [("h1", "This ó is<br>a clock.", 150), ("h2", "A watchmaker<br>called <span style='color:#B3261E'>óra</span>.", 116),
         ("h3", "The accent is<br>the minute hand.", 116), ("h4", "Midnight.<br><span style='color:#C9A84C'>Hello, 2027.</span>", 124)]
scene = r"""
 const A=1.9, B=3.4, S=4.2, Z=6.9;
 const o=$('oo').getBoundingClientRect(), cx=o.left+o.width/2, cy=o.top+o.height*0.62, R=o.width*0.43;
 const L=(a,b,k)=>a+(b-a)*k;
 // accent: a slash above the o (word state) -> minute hand on the dial
 const m=IO((T-B)/.8);
 const p0=[L(cx+R*0.05,cx,m), L(cy-R*1.45,cy,m)], p1=[L(cx+R*0.55,cx,m), L(cy-R*2.05,cy-R*0.78,m)];
 // after it lands, the hand sweeps one full turn and stops at 12
 const sw = T>S ? 360*IO((T-S)/1.4) : 0, th=sw*Math.PI/180;
 const hx=cx+(p1[0]-cx)*Math.cos(th)-(p1[1]-cy)*Math.sin(th), hy=cy+(p1[0]-cx)*Math.sin(th)+(p1[1]-cy)*Math.cos(th);
 let s='';
 const dialOn=T>=B, f=cl((T-B)/.4);
 $('oo').style.opacity=dialOn?0:1;
 if(dialOn){ s+=`<circle cx="${cx}" cy="${cy}" r="${R}" fill="rgba(244,238,223,${f})" stroke="#151515" stroke-width="${R*0.36}"/>`;
   for(let i=0;i<12;i++){const a=i*Math.PI/6, r1=R*0.62, r2=R*0.74; s+=`<line x1="${cx+Math.sin(a)*r1}" y1="${cy-Math.cos(a)*r1}" x2="${cx+Math.sin(a)*r2}" y2="${cy-Math.cos(a)*r2}" stroke="#151515" stroke-width="5" opacity="${f}"/>`}
   const hk=E((T-S-1.2)/.4); s+=`<line x1="${cx}" y1="${cy}" x2="${cx}" y2="${cy-R*0.5*hk}" stroke="#151515" stroke-width="${R*0.16}" stroke-linecap="round"/>`; }
 const hw=L(R*0.3,R*0.13,m), col=m>.5?'#C9A84C':'#151515';
 s+=`<line x1="${p0[0]}" y1="${p0[1]}" x2="${T>S?hx:p1[0]}" y2="${T>S?hy:p1[1]}" stroke="${col}" stroke-width="${hw}" stroke-linecap="round"/>`;
 if(dialOn) s+=`<circle cx="${cx}" cy="${cy}" r="${R*0.12*f}" fill="#C9A84C"/>`;
 // red ring while naming the shop
 if(T>A+.3&&T<B){const k=E((T-A-.3)/.35),RR=R*1.5,LL=2*Math.PI*RR; s+=`<circle cx="${cx}" cy="${cy-R*0.3}" r="${RR}" fill="none" stroke="#D7261E" stroke-width="9" stroke-dasharray="${LL}" stroke-dashoffset="${LL*(1-k)}" transform="rotate(-90 ${cx} ${cy-R*0.3})" opacity="${1-cl((T-B+.2)/.2)}"/>`}
 $('ov').innerHTML=s;
 const z=IO((T-Z)/.6); $('wm').style.translate=`0 ${-120*z}px`; $('ov').style.transform=`translateY(${-120*z}px)`;
 $('sub').style.opacity=E((T-Z-.2)/.4); $('sub').style.translate=`0 ${-60*z}px`;
 [0,1,2].forEach(i=>{const st=Z+.5+i*.45,q=BK((T-st)/.4),el=$('a'+i);el.style.opacity=cl((T-st)/.1);el.style.scale=.5+.5*q});
 inout('h1',0,A-.1,.25,60);inout('h2',A+.05,S,.25,60);inout('h3',S+.1,Z,.25,60);inout('h4',Z+.15,T4-.1,.25,60);
 if(T<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("ra", "Logo stories · Nº11", heads, stage, scene,
             ["Look at the accents, too.", "Let one detail move.", "Test it at 48 px."], "How a name<br>becomes a logo",
             "Would you buy<br>a watch here?", "Comment 1 for yes, 2 for no. Or comment LOGO with your shop’s name and I’ll sketch the idea. Free.",
             "1 or 2?", "Írd meg: 1 vagy 2? Vagy írd kommentbe: LOGO — és a boltod nevét.", css="#h2{line-height:1.24!important} #h1{line-height:1.15!important}")
if __name__ == "__main__":
    run("ra", html)
