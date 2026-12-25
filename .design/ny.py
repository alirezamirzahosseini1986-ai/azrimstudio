"""New Year's Eve — 'Goodbye 2026. Hello 2027.' Hand-drawn monoline digits; the 6 unravels and the gold thread redraws it as a 7. Fireworks. 10.5 s."""
import reelbase
from reelbase import build, run, INK, PAPER, GOLD
reelbase.SEC = 10.5
D = {"2": "M12,78 C12,14 168,10 168,84 C168,150 14,200 12,292 L174,292",
     "0": "M90,6 C194,6 194,294 90,294 C-14,294 -14,6 90,6 Z",
     "6": "M158,40 C128,4 30,8 18,140 C8,250 52,294 94,294 C146,294 172,256 172,208 C172,160 138,128 94,128 C52,128 18,160 18,204",
     "7": "M8,8 L172,8 L74,292"}
X0, Y0, STEP = 105, 760, 230
digits = "".join(f'<path id=d{i} d="{D[c]}" transform="translate({X0+i*STEP} {Y0})" stroke="{INK}" stroke-width="38" stroke-linecap="round" stroke-linejoin="round" fill="none" pathLength="1" stroke-dasharray="1"/>'
                 for i, c in enumerate("2026"))
seven = f'<path id=d7 d="{D["7"]}" transform="translate({X0+3*STEP} {Y0})" stroke="{GOLD}" stroke-width="38" stroke-linecap="round" stroke-linejoin="round" fill="none" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
stage = f"""
<svg id=sv class=x data-qa="overlap" style="left:0;top:0" width=1080 height=1920>{digits}{seven}<g id=fw></g></svg>
<div id=sub class="x lab" style="left:0;right:0;top:1700px;text-align:center;color:#7a6a55;font-size:28px;opacity:0">Thank you for watching, saving and sharing</div>"""
heads = [("h1", "Goodbye,<br>2026.", 150), ("h2", "Hello,<br><span style='color:#C9A84C'>2027.</span>", 150), ("h3", "Boldog<br>új évet!", 150)]
scene = r"""
 const U=1.6, W=2.6, F=3.7;
 // digits draw in at the start
 [0,1,2,3].forEach(i=>{const k=E((T-.05-i*.12)/.5); $('d'+i).setAttribute('stroke-dashoffset', 1-k)});
 // the 6 unravels, the gold 7 is drawn
 if(T>U){ $('d3').setAttribute('stroke-dashoffset', -IO((T-U)/.8)); }
 $('d7').setAttribute('stroke-dashoffset', 1-IO((T-W)/.7));
 // fireworks: three gold bursts
 let s=''; [[230,1300,F],[850,1330,F+.35],[540,1480,F+.7]].forEach(([x,y,t0],j)=>{const k=(T-t0)/1.1; if(k<0||k>1) return;
   const r=30+150*E(k), a=1-k*k; for(let i=0;i<14;i++){const th=i/14*2*Math.PI+j, x1=x+Math.cos(th)*r*.55, y1=y+Math.sin(th)*r*.55, x2=x+Math.cos(th)*r, y2=y+Math.sin(th)*r+18*k*k;
     s+=`<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="${i%3?'#C9A84C':'#D7261E'}" stroke-width="7" stroke-linecap="round" opacity="${a.toFixed(2)}"/>`}});
 $('fw').innerHTML=s;
 $('sub').style.opacity=E((T-F-.6)/.4);
 inout('h1',0,W-.1,.25,60);inout('h2',W+.05,F+.4,.25,60);inout('h3',F+.5,END-.1,.25,60);
 if(T<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("ny", "Happy New Year", heads, stage, scene, ["", "", ""], "",
             "See you<br>in 2027.", "Thank you for 30 days of brand fixes. More from January.",
             "2027", "Köszönjük, hogy velünk voltál!", T4=99, END=7.4, css="#c1{line-height:1.22!important} #c2{top:630px!important} #h3{line-height:1.2!important}")
if __name__ == "__main__":
    run("ny", html)
