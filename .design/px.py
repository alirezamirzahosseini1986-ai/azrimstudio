"""48 px test — 'Your logo disappears at 48 px.' Detailed badge → mush in the profile circle; one-shape mark survives. Fictional 'Duna Kávé'."""
from reelbase import build, run, INK, PAPER, RED, GOLD, GREEN
NAVY = "#1F3A5A"
BADGE = f'''<svg viewBox="-100 -100 200 200" width="100%" height="100%">
 <defs><path id="cp" d="M0,-80 a80,80 0 1,1 -0.1,0"/></defs>
 <circle r="97" fill="#F4EEE2" stroke="{NAVY}" stroke-width="3"/><circle r="66" fill="none" stroke="{NAVY}" stroke-width="1.6"/>
 <text font-family="RC" font-size="11.5" letter-spacing="2.2" fill="{NAVY}"><textPath href="#cp">DUNA KÁVÉ · SPECIALTY ROASTERS · EST. 2019 · BUDAPEST ·</textPath></text>
 <ellipse cx="0" cy="-14" rx="17" ry="25" fill="#6B4A2E" transform="rotate(25 0 -14)"/><path d="M-6,-36 C6,-24 -6,-6 6,8" stroke="#F4EEE2" stroke-width="2.4" fill="none" transform="rotate(25 0 -14)"/>
 <path d="M-46,22 q11.5,-9 23,0 t23,0 t23,0 t23,0" stroke="{NAVY}" stroke-width="2.2" fill="none"/>
 <path d="M-46,32 q11.5,-9 23,0 t23,0 t23,0 t23,0" stroke="{NAVY}" stroke-width="2.2" fill="none"/>
 <path d="M-46,42 q11.5,-9 23,0 t23,0 t23,0 t23,0" stroke="{NAVY}" stroke-width="2.2" fill="none"/>
</svg>'''
def MARKF(u): return f'''<svg viewBox="-100 -100 200 200" width="100%" height="100%">
 <defs><clipPath id="cc{u}"><circle r="97"/></clipPath><clipPath id="cd{u}"><path d="M-46,-62 L-2,-62 A62,62 0 0 1 -2,62 L-46,62 Z"/></clipPath></defs>
 <g clip-path="url(#cc{u})"><circle r="97" fill="{NAVY}"/>
 <path d="M-46,-62 L-2,-62 A62,62 0 0 1 -2,62 L-46,62 Z" fill="#F4EEE2"/>
 <g clip-path="url(#cd{u})"><path d="M-60,22 q14,-14 28,0 t28,0 t28,0 t28,0" stroke="{NAVY}" stroke-width="13" fill="none"/></g></g>
</svg>'''

stage = f"""
<div id=prof class=x style="left:140px;top:610px;width:800px;height:210px;background:#fff;border-radius:34px;box-shadow:0 22px 44px rgba(0,0,0,.12);opacity:0">
 <div id=avs class=x style="left:44px;top:45px;width:120px;height:120px;border-radius:50%;overflow:hidden;background:#eee"></div>
 <div style="position:absolute;left:200px;top:58px;font-family:IT;font-weight:700;font-size:40px;line-height:1.2;color:{INK}">dunakave</div>
 <div style="position:absolute;left:200px;top:116px;font-family:IT;font-size:28px;line-height:1.3;color:#6b6b6b">coffee roasters · Budapest</div>
</div>
<div id=big class=x style="left:260px;top:860px;width:560px;height:560px">{BADGE}</div>
<div id=bigm class=x style="left:260px;top:860px;width:560px;height:560px;opacity:0">{MARKF('a')}</div>
<div id=mag class=x style="left:330px;top:960px;width:420px;height:420px;border-radius:50%;overflow:hidden;border:10px solid {INK};background:#F4EEE2;opacity:0;box-shadow:0 20px 40px rgba(0,0,0,.2)">
 <div id=magb style="position:absolute;inset:10px;filter:blur(9px)">{BADGE}</div>
 <div id=magm style="position:absolute;inset:10px;opacity:0">{MARKF('b')}</div></div>
<div id=maglab class="x lab" style="left:0;right:0;top:1420px;text-align:center;color:{INK};font-size:28px;opacity:0">what 48 px really looks like</div>
<div id=q data-qa="overlap" class="x big" style="left:770px;top:930px;font-size:200px;color:{RED};opacity:0;z-index:20">?</div>
<div id=ok data-qa="overlap" class="x big" style="left:690px;top:930px;font-size:180px;color:{GREEN};opacity:0;z-index:20">✓</div>"""
heads = [("h1", "Your logo<br>disappears here.", 116), ("h2", "This is what<br>people <span style='color:#D7261E'>see.</span>", 116),
         ("h3", "Same brand.<br>One shape.", 120), ("h4", "Readable<br><span style='color:#1E7A4B'>at a glance.</span>", 120)]
scene = r"""
 const A=1.4, S3=4.1, S4=6.6;
 // badge flies into the avatar slot (A..A+0.8), comes back as mark at S3
 const pf=E((t-A+.2)/.4); {const hide=E((t-S3)/.25)*(1-E((t-S4)/.3)); $('prof').style.opacity=t<T4?pf*(1-hide):0;}
 const fly=IO((t-A)/.8), back=IO((t-S3)/.7), fly2=IO((t-S4)/.7);
 const av=$('avs').getBoundingClientRect();
 function place(el,k){ // k=0 big centre, 1 = avatar
   const x=260+(av.left-260)*k, y=860+(av.top-860)*k, s=560+(av.width-560)*k;
   el.style.left=x+'px';el.style.top=y+'px';el.style.width=s+'px';el.style.height=s+'px'}
 place($('big'), t<S3?fly:1); $('big').style.opacity=t<S3+.05?1:0;
 place($('bigm'), t<S4?1-back:fly2); $('bigm').style.opacity=t>=S3?1:0;
 // shatter feel: rotate badge as it leaves
 $('bigm').style.rotate=`${(1-E((t-S3)/.7))*-25}deg`;
 // magnifier
 const m1=t>A+.9&&t<S3-.05, m2=t>S4+.8&&t<T4; const mk=BK((t-(m1?A+.9:S4+.8))/.35);
 $('mag').style.opacity=(m1||m2)?1:0; $('mag').style.scale=(m1||m2)?(.6+.4*mk):1;
 $('magb').style.opacity=m1?1:0; $('magm').style.opacity=m2?1:0;
 $('maglab').style.opacity=(m1||m2)?E((t-(m1?A+1.1:S4+1.0))/.3):0;
 {const k=BK((t-A-1.6)/.3),on=t>A+1.6&&t<S3-.05;$('q').style.opacity=on?1:0;$('q').style.scale=on?(1.6-.6*k):1}
 {const k=BK((t-S4-1.4)/.3),on=t>S4+1.4&&t<T4;$('ok').style.opacity=on?1:0;$('ok').style.scale=on?(1.6-.6*k):1}
 inout('h1',0,A+.75,.25,60);inout('h2',A+.9,S3-.05,.25,60);inout('h3',S3,S4+.6,.25,60);inout('h4',S4+.75,T4-.1,.25,60);
 if(t<.15){$('h1').style.opacity=1;$('h1').style.translate='0 0'}
"""
html = build("px", "Logo test · 48 px", heads, stage, scene,
             ["One shape, not five.", "No tiny text.", "Thick lines survive."], "3 rules for a<br>profile-size logo",
             "Is your logo<br>readable here?", "Comment 48 and I’ll test your logo at profile-picture size. Free.",
             "48", "Írd kommentbe: 48 — és megnézem a logód profilképméretben.")
if __name__ == "__main__":
    run("px", html)
