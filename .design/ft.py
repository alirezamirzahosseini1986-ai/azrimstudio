"""Game Nº01 — 'How many fonts are on this poster?' Fictional bar 'Buborék' NYE poster: 7 fonts -> 2 fonts."""
from reelbase import build, run, INK, PAPER, RED, GOLD
NAVY = "#14163A"
GLASS = f"""<svg width=120 height=170 viewBox="0 0 120 170" data-qa="shape"><path d="M30,10 L90,10 L84,70 Q60,96 36,70Z" fill="none" stroke="{GOLD}" stroke-width="6"/>
 <path d="M38,40 L82,40 L80,68 Q60,86 40,68Z" fill="{GOLD}" opacity=".55"/><line x1=60 y1=88 x2=60 y2=150 stroke="{GOLD}" stroke-width="6"/><line x1=34 y1=152 x2=86 y2=152 stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>
 <circle cx=52 cy=52 r=3 fill="#fff"/><circle cx=66 cy=44 r=2.5 fill="#fff"/><circle cx=60 cy=60 r=2 fill="#fff"/></svg>"""
conf = "".join(f'<div class=x style="left:{x}px;top:{y}px;width:{w}px;height:{w*2}px;background:{c};transform:rotate({r}deg)"></div>'
               for x, y, w, c, r in ((30, 20, 10, "#E0217D", 20), (750, 24, 12, "#F3DE2C", -30), (40, 400, 9, "#2BC4E8", 45), (30, 950, 11, "#F3DE2C", -15), (755, 940, 10, "#E0217D", 60), (752, 600, 8, "#2BC4E8", 10)))
F = [("AN", "", 120, "#F3DE2C", "NEW YEAR’S EVE"), ("FR", "font-style:italic;font-weight:900;", 140, "#E0217D", "Party!"), ("BM", "", 54, "#fff", "at Buborék bar"),
     ("SY", "font-weight:800;", 60, "#2BC4E8", "31.12. · 21:00"), ("UB", "", 40, "#fff", "DJ · live music · midnight toast"), ("BG", "font-weight:700;", 64, "#F3DE2C", "Entry 8 000 Ft"), ("IT", "font-weight:800;", 52, "#E0217D", "Book now!!")]
tops = [90, 230, 430, 520, 630, 730, 850]
before = "".join(f'<div id=f{i} class=x style="left:0;right:0;top:{t}px;text-align:center;font-family:{f};{x}font-size:{s}px;line-height:1.05;color:{c};white-space:nowrap">{txt}</div>'
                 for i, ((f, x, s, c, txt), t) in enumerate(zip(F, tops)))
stage = f"""
<div id=pw class=x style="left:140px;top:700px;width:800px;height:1000px">
 <div id=pb class=x data-qa="overlap" style="left:0;top:0;width:800px;height:1000px;background:{NAVY};overflow:hidden;transform-origin:0 0">{conf}{before}</div>
 <svg id=mk class=x data-qa="overlap" style="left:0;top:0;overflow:visible" width=800 height=1000></svg>
 <div id=pa class=x data-qa="overlap" style="left:0;top:0;width:800px;height:1000px;background:{NAVY};overflow:hidden;clip-path:inset(0 0 0 100%);transform-origin:0 0">
  <div class=x style="left:340px;top:90px">{GLASS}</div>
  <div class=x style="left:0;right:0;top:300px;text-align:center;font-family:FR;font-style:italic;font-weight:900;font-size:170px;line-height:1;color:{GOLD}">Buborék</div>
  <div class=x style="left:0;right:0;top:520px;text-align:center;font-family:AN;font-size:66px;line-height:1.05;color:#F4EEDF">NEW YEAR’S EVE<br>31.12. · 21:00</div>
  <div class=x style="left:0;right:0;top:720px;text-align:center;font-family:AN;font-size:40px;color:#bfc2e0">DJ · LIVE MUSIC · ENTRY 8 000 FT</div>
  <div class=x style="left:0;right:0;top:830px;text-align:center"><span style="display:inline-block;border:3px solid {GOLD};font-family:AN;font-size:40px;color:{GOLD};padding:14px 30px">BOOK A TABLE</span></div>
 </div>
 <div id=n1 class="x big" style="left:0;width:440px;top:600px;text-align:center;font-size:120px;opacity:0">1</div>
 <div id=n2 class="x big" style="left:360px;width:440px;top:600px;text-align:center;font-size:120px;opacity:0;color:{GOLD}">2</div>
</div>
<div id=cd class="x big" style="left:0;right:0;top:1740px;text-align:center;font-size:64px;color:#D7261E;opacity:0"></div>"""
heads = [("h1", "How many fonts are<br>on this poster?", 104), ("h2", "7 fonts.<br><span style='color:#D7261E'>One poster.</span>", 124),
         ("h3", "Same party.<br><span style='color:#1E7A4B'>2 fonts.</span>", 124), ("h4", "Which one feels<br>like champagne?", 112)]
scene = r"""
 const A=3.0, B=6.4, C=8.4;
 // countdown to guess
 {const el=$('cd'); const n=3-Math.floor(cl((T-.4)/2.4)*3); el.textContent= T<A ? `Guess: ${Math.max(1,n)}…` : ''; el.style.opacity= T>.4&&T<A ? 1:0}
 // numbered tags, one per font
 const pw=$('pw').getBoundingClientRect(); let s='';
 for(let i=0;i<7;i++){const st=A+.25+i*.42; if(T<st||T>B+.5) continue; const r=$('f'+i).getBoundingClientRect();
   const k=E((T-st)/.25), x=r.left-pw.left-8, y=r.top-pw.top-4, w=r.width+16, h=r.height+8;
   s+=`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="#D7261E" stroke-width="5" opacity="${k}"/>`+
      `<circle cx="${x+w}" cy="${y}" r="${26*BK((T-st)/.3)}" fill="#D7261E"/><text x="${x+w}" y="${y+12}" text-anchor="middle" font-family="AN" font-size="34" fill="#fff" opacity="${cl((T-st-.1)/.1)}">${i+1}</text>`}
 $('mk').innerHTML=s; $('mk').style.opacity=1-cl((T-B)/.3);
 {const k=IO((T-B)/.7); $('pa').style.clipPath = T>=C?'none':`inset(0 0 0 ${100*(1-k)}%)`}
 {const k=IO((T-C)/.6), sc=1-.45*k;
  $('pb').style.transform=`translate(${-80*k}px,${40*k}px) scale(${sc})`;
  $('pa').style.transform=`translate(${440*k}px,${40*k}px) scale(${sc})`;
  [['n1',C+.5],['n2',C+.7]].forEach(([id,st])=>{const q=BK((T-st)/.35),el=$(id);el.style.opacity=cl((T-st)/.1);el.style.scale=.5+.5*q})}
 $('n1').style.translate='-80px 0';$('n2').style.translate='80px 0';
 inout('h1',0,A-.1,.25,60);inout('h2',A+.05,B,.25,60);inout('h3',B+.1,C,.25,60);inout('h4',C+.15,T4-.1,.25,60);
 if(T<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("ft", "Game · Nº01", heads, stage, scene,
             ["2 fonts maximum.", "One for the name, one for the info.", "Let size do the shouting."], "A poster that<br>feels premium",
             "Did you<br>guess 7?", "Comment your number. Or comment FONT and send me your poster. I’ll count yours. Free.",
             "FONT", "Írd meg a tipped! Vagy kommenteld: FONT.")
if __name__ == "__main__":
    run("ft", html)
