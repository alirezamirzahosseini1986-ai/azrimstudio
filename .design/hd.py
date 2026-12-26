"""Logo Stories Nº12 — 'This o is the moon.' Fictional night café 'hold' (= moon). A shadow slides over the o and leaves a gold crescent."""
from reelbase import build, run, INK, PAPER, RED, GOLD
NIGHT = "#14163A"
def moon(sz, bg=NIGHT):
    return (f'<svg width={sz} height={sz} viewBox="-50 -50 100 100"><defs><mask id=mm{sz}><rect x=-50 y=-50 width=100 height=100 fill="#fff"/><circle cx="18" cy="-10" r="34" fill="#000"/></mask></defs>'
            f'<circle r="40" fill="{GOLD}" mask="url(#mm{sz})"/></svg>')
stage = f"""
<div id=wm class=x style="left:0;right:0;top:880px;text-align:center;font-family:FR;font-weight:900;font-size:300px;line-height:1.1;color:{INK};white-space:nowrap"><span id=wi>h<span id=oo style="display:inline-block">o</span>ld</span></div>
<svg id=ov class=x data-qa="overlap" style="left:0;top:0;z-index:5" width=1080 height=1920></svg>
<div id=sub class="x lab" style="left:0;right:0;top:1300px;text-align:center;color:#7a6a55;font-size:28px;opacity:0">éjszakai kávézó · Budapest · open till 2</div>
<div id=apps class=x style="left:72px;top:1420px;width:936px;height:320px">
 <div id=a0 class=x style="left:0;top:0;width:290px;height:290px;display:flex;align-items:center;justify-content:center">
  <div style="width:260px;height:160px;border-radius:20px;background:{NIGHT};display:flex;align-items:center;justify-content:center;gap:4px;box-shadow:0 0 30px rgba(201,168,76,.35)">
   <div style="font-family:FR;font-weight:900;font-size:64px;color:#F4EEDF">h</div>{moon(58)}<div style="font-family:FR;font-weight:900;font-size:64px;color:#F4EEDF">ld</div></div></div>
 <div id=a1 class=x style="left:323px;top:0;width:290px;height:290px;display:flex;align-items:center;justify-content:center">
  <div style="width:150px;height:200px;background:#F4EEDF;border-radius:10px 10px 30px 30px;box-shadow:0 10px 26px rgba(0,0,0,.16);display:flex;flex-direction:column;align-items:center;justify-content:center">
   <div style="width:110px;height:110px;border-radius:50%;background:{NIGHT};display:flex;align-items:center;justify-content:center">{moon(80)}</div></div></div>
 <div id=a2 class=x style="left:646px;top:0;width:290px;height:290px;display:flex;flex-direction:column;align-items:center;justify-content:center">
  <div style="width:48px;height:48px;border-radius:12px;background:{NIGHT};display:flex;align-items:center;justify-content:center">{moon(40)}</div><div class=lab style="color:{INK};margin-top:24px;font-size:26px">48 px ✓</div></div>
</div>"""
heads = [("h1", "This o is<br>the moon.", 150), ("h2", "A night café<br>called <span style='color:#B3261E'>hold</span>.", 116),
         ("h3", "One shadow.<br><span style='color:#C9A84C'>Whole brand.</span>", 124), ("h4", "Open<br><span style='color:#1E7A4B'>till 2 am.</span>", 124)]
scene = r"""
 const A=1.9, B=3.4, S=4.2, Z=6.9;
 const o=$('oo').getBoundingClientRect(), cx=o.left+o.width/2, cy=o.top+o.height*0.62, R=o.width*0.47;
 let s='';
 if(T>A+.3&&T<B){const k=E((T-A-.3)/.35),RR=R*1.45,LL=2*Math.PI*RR; s+=`<circle cx="${cx}" cy="${cy}" r="${RR}" fill="none" stroke="#D7261E" stroke-width="9" stroke-dasharray="${LL}" stroke-dashoffset="${LL*(1-k)}" transform="rotate(-90 ${cx} ${cy})" opacity="${1-cl((T-B+.2)/.2)}"/>`}
 const on=T>=B; $('oo').style.opacity=on?0:1;
 if(on){ const g=E((T-B)/.5);   // o fills gold
   const sh=IO((T-S)/1.0);      // shadow slides in from the right
   const sx=cx+R*2.6-(R*2.6-R*0.42)*sh, sy=cy-R*0.24*sh, sr=R*0.86;
   const col=`rgb(${Math.round(21+(201-21)*g)},${Math.round(21+(168-21)*g)},${Math.round(21+(76-21)*g)})`;
   s+=`<defs><mask id=mk><rect x="0" y="0" width="1080" height="1920" fill="#fff"/><circle cx="${sx}" cy="${sy}" r="${sr}" fill="#000"/></mask></defs>`+
      `<circle cx="${cx}" cy="${cy}" r="${R}" fill="${col}" mask="url(#mk)"/>`;
   // tiny glow when the crescent locks
   const gl=E((T-S-1.0)/.4)*(1-cl((T-S-1.6)/.6)); if(gl>0) s+=`<circle cx="${cx}" cy="${cy}" r="${R*1.25}" fill="none" stroke="#C9A84C" stroke-width="6" opacity="${(gl*.6).toFixed(2)}"/>`;
 }
 $('ov').innerHTML=s;
 const z=IO((T-Z)/.6); $('wm').style.translate=`0 ${-120*z}px`; $('ov').style.transform=`translateY(${-120*z}px)`;
 $('sub').style.opacity=E((T-Z-.2)/.4); $('sub').style.translate=`0 ${-60*z}px`;
 [0,1,2].forEach(i=>{const st=Z+.5+i*.45,q=BK((T-st)/.4),el=$('a'+i);el.style.opacity=cl((T-st)/.1);el.style.scale=.5+.5*q});
 inout('h1',0,A-.1,.25,60);inout('h2',A+.05,S,.25,60);inout('h3',S+.1,Z,.25,60);inout('h4',Z+.15,T4-.1,.25,60);
 if(T<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("hd", "Logo stories · Nº12", heads, stage, scene,
             ["Say the name out loud.", "Picture the object.", "Hide it in one letter."], "How a name<br>becomes a logo",
             "Would you<br>stay till 2?", "Comment 1 for yes, 2 for no. Or comment LOGO with your café’s name and I’ll sketch the idea. Free.",
             "1 or 2?", "Írd meg: 1 vagy 2? Vagy írd kommentbe: LOGO — és a kávézód nevét.", css="#h2{line-height:1.2!important}")
if __name__ == "__main__":
    run("hd", html)
