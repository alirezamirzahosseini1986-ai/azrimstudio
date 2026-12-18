"""Hours Test — 'Nobody reads this post.' Christmas opening hours as a wall of text vs. a calendar of tiles. Fictional café 'Mókus'."""
from reelbase import build, run, INK, PAPER, RED, GOLD, GREEN
AMB, GRY = "#E39A2B", "#B9B2A6"
TXT = ("Kedves Vendégeink! Az ünnepek alatt így leszünk nyitva: december 24-én 8:00-tól 12:00-ig, december 25-én és 26-án zárva, "
       "december 27-én 10:00 és 18:00 között, december 28. és 30. között 8:00–20:00, december 31-én 8:00–14:00, január 1-jén zárva, "
       "január 2-tól a megszokott rend szerint várunk. Boldog ünnepeket kívánunk!")
TILES = [("24", "DEC", "8–12", AMB), ("25", "DEC", "closed", GRY), ("26", "DEC", "closed", GRY), ("27", "DEC", "10–18", GREEN),
         ("28–30", "DEC", "8–20", GREEN), ("31", "DEC", "8–14", AMB), ("1", "JAN", "closed", GRY), ("2", "JAN", "normal", GREEN)]
tiles = ""
for i, (d, m, h, c) in enumerate(TILES):
    x, y = 40 + (i % 4) * 178, 190 + (i // 4) * 270
    fs = 92 if len(d) <= 2 else 46
    tiles += (f'<div class=tl id=t{i} style="left:{x}px;top:{y}px;background:{c}">'
              f'<div style="font-family:AN;font-size:{fs}px;line-height:1.05;color:#fff">{d}</div>'
              f'<div class=lab style="color:#fff;font-size:20px;margin-top:4px">{m}</div>'
              f'<div style="font-family:IT;font-weight:700;font-size:30px;line-height:1.2;color:#fff;margin-top:22px">{h}</div></div>')
stage = f"""
<div id=bad class=x style="left:150px;top:640px;width:780px;height:780px;background:#A3201B;box-shadow:0 26px 50px rgba(0,0,0,.18)">
 <div style="position:absolute;left:0;right:0;top:46px;text-align:center;font-family:Allura;font-size:92px;line-height:1.1;color:{GOLD}">Boldog Karácsonyt!</div>
 <div id=btx style="position:absolute;left:70px;right:70px;top:190px;text-align:center;font-family:IS;font-style:italic;font-size:31px;line-height:1.42;color:#fff">{TXT}</div>
 <div style="position:absolute;left:0;right:0;bottom:36px;text-align:center;font-size:40px;line-height:1;color:#f2d7a6">❄ ❄ ❄</div>
</div>
<div id=hl class=x data-qa="shape" style="left:220px;width:640px;height:46px;background:rgba(255,230,0,.35);opacity:0;z-index:5"></div>
<div id=good class=x style="left:150px;top:640px;width:780px;height:780px;background:#F7F2E7;box-shadow:0 26px 50px rgba(0,0,0,.18);opacity:0">
 <div style="position:absolute;left:44px;top:50px;font-family:AN;font-size:70px;line-height:1.05;color:{INK}">CHRISTMAS HOURS</div>
 <div class=lab style="position:absolute;left:46px;top:136px;color:#6d675c">Mókus kávézó · Budapest</div>
 {tiles}
</div>
<div id=ring class=x data-qa="stroke" style="width:184px;height:274px;border:8px solid {RED};border-radius:24px;opacity:0;z-index:6"></div>
<div id=tmr class=x style="left:72px;top:500px;width:936px;height:90px;z-index:25">
 <div class=lab style="color:{INK}">time to find Dec 31</div>
 <div id=tval class="x big" style="right:0;top:-20px;font-size:64px">0.0 s</div></div>
<div id=stamp data-qa="overlap" class="x big" style="left:300px;top:1250px;font-size:100px;color:{RED};border:10px solid {RED};padding:4px 24px;rotate:-10deg;z-index:26;opacity:0">SCROLLED PAST</div>
<div id=leg class="x lab" style="left:150px;top:1450px;width:780px;display:flex;gap:34px;color:{INK};opacity:0">
 <span><b style="color:{GREEN}">■</b> open</span><span><b style="color:{AMB}">■</b> short day</span><span><b style="color:{GRY}">■</b> closed</span></div>"""
css = ".tl{position:absolute;width:160px;height:250px;border-radius:18px;padding:26px 0 0 22px;box-sizing:border-box}"
heads = [("h1", "Nobody reads<br>this post.", 120), ("h2", "Open on<br>the 31st?", 120),
         ("h3", "Same café.<br>Same hours.", 120), ("h4", "Found it in<br><span style='color:#1E7A4B'>one second.</span>", 116)]
scene = r"""
 const SW=3.9, F0=4.4, FD=.22;
 // bad post: in at 0, out at SW
 {const k=E(t/.4),o=IO((t-SW)/.4);$('bad').style.opacity=t<SW+.4?1:0;
  $('bad').style.transform=`translateY(${-80*(1-k)}px) translateX(${-1100*o}px) rotate(${-6*o}deg)`}
 // highlight sweeping lines while searching
 {const on=t>1.6&&t<3.3; const ln=Math.floor((t-1.6)/.28)%8; $('hl').style.opacity=on?1:0; $('hl').style.top=(640+190+ln*44+2)+'px'}
 // timer
 let tv=0; if(t<1.6)tv=0; else if(t<SW)tv=(t-1.6)*1.6; else if(t<F0+8*FD+.3)tv=0; else tv=Math.min(1.0,(t-F0-8*FD-.3)*1.4);
 $('tval').textContent=tv.toFixed(1)+' s'; $('tval').style.color=(t<SW&&tv>3)?'#D7261E':(t>=F0+8*FD+.3&&tv>=1?'#1E7A4B':'#151515');
 $('tmr').style.opacity=t<T4-.1?1:0;
 {const k=BK((t-3.2)/.3),on=t>3.2&&t<SW;$('stamp').style.opacity=on?1:0;$('stamp').style.scale=on?(1.6-.6*k):1}
 // good post
 {const k=E((t-SW-.1)/.4);$('good').style.opacity=t>SW?1:0;$('good').style.transform=`translateX(${1100*(1-k)}px) rotate(${6*(1-k)}deg)`}
 for(let i=0;i<8;i++){const s=F0+i*FD,k=BK((t-s)/.3),el=$('t'+i);el.style.opacity=cl((t-s)/.08);el.style.scale=.4+.6*k}
 $('leg').style.opacity=E((t-F0-8*FD)/.3);
 // ring on Dec 31 tile (index 5)
 {const s=F0+8*FD+.3,k=BK((t-s)/.35),on=t>s&&t<T4,r=$('ring'),tr=$('t5').getBoundingClientRect();
  r.style.left=(tr.left+tr.width/2-92)+'px';r.style.top=(tr.top+tr.height/2-137)+'px';r.style.opacity=on?1:0;r.style.scale=on?(1.4-.4*k):1}
 inout('h1',0,1.45,.25,60);inout('h2',1.6,SW,.25,60);inout('h3',SW+.1,F0+8*FD+.2,.25,60);inout('h4',F0+8*FD+.35,T4-.1,.25,60);
 if(t<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("hr", "Post test · Nº05", heads, stage, scene,
             ["One day, one tile.", "Colour = status.", "Pin it. Repeat in stories."], "3 rules for an<br>hours post",
             "Want yours<br>like this?", "Comment HOURS and send me your holiday hours. I’ll turn them into this post. Free.",
             "HOURS", "Írd kommentbe: HOURS — és küldd el az ünnepi nyitvatartásod.", css=css)
if __name__ == "__main__":
    run("hr", html)
