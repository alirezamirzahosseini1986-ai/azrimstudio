"""Logo Stories — 'These o's are Christmas baubles.' Fictional gift shop 'toboz' (pine cone): both o's drop on strings and swing."""
from reelbase import build, run, INK, PAPER, RED, GOLD, GREEN
BRED, BGLD = "#B3261E", "#C9A84C"
def bauble(sz, col, hang=True):
    s = (f'<svg width={sz} height={int(sz*1.35)} viewBox="-50 -78 100 135">'
         + ('<line x1="0" y1="-78" x2="0" y2="-52" stroke="#151515" stroke-width="3"/>' if hang else '')
         + f'<rect x="-11" y="-54" width="22" height="12" rx="2" fill="#8a7a55"/>'
         f'<circle r="44" fill="{col}"/><path d="M-26,-22 A32,32 0 0 1 -6,-36" stroke="#fff" stroke-opacity=".55" stroke-width="7" fill="none" stroke-linecap="round"/></svg>')
    return s
stage = f"""
<div id=wmw class=x style="left:0;top:880px;width:1080px;height:420px">
 <div id=wm style="position:absolute;left:0;right:0;top:0;text-align:center;font-family:BG;font-weight:800;font-size:250px;line-height:1.2;color:{INK};white-space:nowrap">
  <span>t</span><span id=o1 style="display:inline-block">o</span><span>b</span><span id=o2 style="display:inline-block">o</span><span>z</span></div>
 <svg id=ov class=x data-qa="overlap" style="left:0;top:-600px;overflow:visible" width=1080 height=1100></svg>
</div>
<div id=g1 class=x style="border:9px solid {RED};border-radius:50%;opacity:0"></div>
<div id=g2 class=x style="border:9px solid {RED};border-radius:50%;opacity:0"></div>
<div id=sub class="x lab" style="left:0;right:0;top:1300px;text-align:center;color:#7a6a55;font-size:28px;opacity:0">ajándékbolt · Budapest</div>
<div id=apps class=x style="left:72px;top:1420px;width:936px;height:330px">
 <div id=a0 class=x style="left:0;top:0;width:290px;height:290px;display:flex;align-items:center;justify-content:center">
  <div style="width:200px;height:270px;background:#C9A77C;clip-path:polygon(50% 0,100% 18%,100% 100%,0 100%,0 18%);display:flex;flex-direction:column;align-items:center;justify-content:center">
   <div style="width:20px;height:20px;border-radius:50%;background:{PAPER};margin-bottom:40px"></div>
   <div style="font-family:BG;font-weight:800;font-size:58px;line-height:1.1;color:{INK}">toboz</div></div></div>
 <div id=a1 class=x style="left:323px;top:0;width:290px;height:290px;display:flex;align-items:center;justify-content:center;gap:10px">
   {bauble(110, BRED)}{bauble(110, BGLD)}</div>
 <div id=a2 class=x style="left:646px;top:0;width:290px;height:290px;display:flex;flex-direction:column;align-items:center;justify-content:center">
   <div style="width:48px;height:48px;border-radius:50%;background:{BRED};position:relative;overflow:hidden"><div style="position:absolute;left:9px;top:8px;width:14px;height:8px;border-top:4px solid rgba(255,255,255,.6);border-radius:50% 50% 0 0;transform:rotate(-30deg)"></div></div>
   <div class=lab style="color:{INK};margin-top:24px;font-size:26px">48 px ✓</div></div>
</div>"""
heads = [("h1", "These o’s are<br>Christmas baubles.", 112), ("h2", "Look at the<br>round letters.", 116),
         ("h3", "Now <span style='color:#B3261E'>hang</span><br>them up.", 120), ("h4", "Two letters.<br><span style='color:#1E7A4B'>Whole brand.</span>", 116)]
scene = r"""
 const A=1.7, H=3.6, Z=6.6;
 const wr=$('wmw').getBoundingClientRect();
 const os=[$('o1').getBoundingClientRect(),$('o2').getBoundingClientRect()];
 // rings on the o's
 os.forEach((r,i)=>{const el=$('g'+(i+1)),on=t>A+.4+i*.25&&t<H,k=BK((t-A-.4-i*.25)/.35),R=r.width*.6;
   el.style.left=(r.left+r.width/2-R)+'px';el.style.top=(r.top+r.height*.62-R)+'px';el.style.width=2*R+'px';el.style.height=2*R+'px';
   el.style.opacity=on?1:0;el.style.scale=on?(.6+.4*k):1});
 // baubles: drop on a string from y=0 (svg top) and swing
 let s='';
 os.forEach((r,i)=>{const cx=r.left+r.width/2-wr.left, cy0=r.top+r.height*.62-wr.top+600, R=r.width*.40;
   const st=H+i*.35, d=E((t-st)/.6), drop=40*BK((t-st)/.7);
   const tt=Math.max(0,t-st-.4), ang=(i?-1:1)*2.2*Math.exp(-tt*1.1)*Math.sin(tt*5.2);
   const col=i?'#C9A84C':'#B3261E', cy=cy0+drop, top=cy0-500;
   const on=t>=st;
   if(on){s+=`<g transform="rotate(${ang.toFixed(2)} ${cx} ${top})" opacity="${cl((t-st)/.15)}">`+
     `<line x1="${cx}" y1="${top}" x2="${cx}" y2="${cy-R-10}" stroke="#151515" stroke-width="4" stroke-dasharray="${500}" stroke-dashoffset="${500*(1-d)}"/>`+
     `<rect x="${cx-R*.28}" y="${cy-R-16}" width="${R*.56}" height="${R*.3}" rx="3" fill="#8a7a55" opacity="${d}"/>`+
     `<circle cx="${cx}" cy="${cy}" r="${R}" fill="${col}"/>`+
     `<path d="M${cx-R*.6},${cy-R*.45} A${R*.75},${R*.75} 0 0 1 ${cx-R*.12},${cy-R*.8}" stroke="#fff" stroke-opacity=".55" stroke-width="${R*.14}" fill="none" stroke-linecap="round" opacity="${d}"/></g>`}
 });
 $('ov').innerHTML=s;
 $('o1').style.opacity=t<H?1:0; $('o2').style.opacity=t<H+.35?1:0;
 $('sub').style.opacity=E((t-Z+.2)/.4);
 [0,1,2].forEach(i=>{const st=Z+.5+i*.45,k=BK((t-st)/.4),el=$('a'+i);el.style.opacity=cl((t-st)/.1);el.style.scale=.5+.5*k});
 inout('h1',0,A-.1,.25,60);inout('h2',A+.05,H,.25,60);inout('h3',H+.1,Z,.25,60);inout('h4',Z+.15,T4-.1,.25,60);
 if(t<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("tb", "Logo stories · Nº07", heads, stage, scene,
             ["Look for round letters.", "Make one move.", "Use it as the icon."], "How a name<br>becomes a logo",
             "Which letter is<br>hiding in yours?", "Comment 1 if you’d buy from toboz, 2 if not. Or comment LOGO with your shop’s name and I’ll sketch the idea. Free.",
             "1 or 2?", "Írd meg: 1 vagy 2? Vagy írd kommentbe: LOGO — és a boltod nevét.")
if __name__ == "__main__":
    run("tb", html)
