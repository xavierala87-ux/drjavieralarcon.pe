import base64,pathlib
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
PERF=f"data:image/jpeg;base64,{b('dr-alarcon-perfil.jpg')}"
LOGO=f"data:image/png;base64,{b('logo-dr-alarcon.png')}"
WA='<svg viewBox="0 0 24 24" width="46" height="46" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>'
# Dibujos propios (SVG simples)
ICO_CUELLO='''<svg viewBox="0 0 200 200" width="260" height="260"><circle cx="100" cy="100" r="92" fill="#fde3ea"/><path d="M60 70 Q100 40 140 70 Q150 110 118 130 L112 165 L88 165 L82 130 Q50 110 60 70Z" fill="#ec5398"/><circle cx="60" cy="66" r="16" fill="#f7a8c6"/><circle cx="140" cy="66" r="16" fill="#f7a8c6"/><path d="M92 150 h16" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>'''
ICO_MAMA='''<svg viewBox="0 0 200 200" width="260" height="260"><circle cx="100" cy="100" r="92" fill="#fde3ea"/><path d="M100 40 C70 40 62 80 82 100 L118 140 M100 40 C130 40 138 80 118 100 L82 140" fill="none" stroke="#ec5398" stroke-width="18" stroke-linecap="round"/></svg>'''
ICO_BEBE='''<svg viewBox="0 0 200 200" width="260" height="260"><circle cx="100" cy="100" r="92" fill="#fff0dc"/><path d="M100 150 C40 110 50 55 85 60 C95 62 100 72 100 78 C100 72 105 62 115 60 C150 55 160 110 100 150Z" fill="#e2a548"/><circle cx="100" cy="100" r="10" fill="#fff"/></svg>'''
html=f'''<!doctype html><html><head><meta charset=utf-8><style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;0,9..144,700;1,9..144,500&family=Nunito:wght@600;700;800;900&display=block');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:Nunito,sans-serif;color:#4a1d3f;background:linear-gradient(165deg,#fff7ef 0%,#fde6d8 55%,#f9cfc4 100%);position:relative}}
.serif{{font-family:Fraunces,serif}}
.a{{position:absolute;opacity:0;will-change:transform,opacity}}
.spark{{position:absolute;border-radius:50%;background:radial-gradient(circle,#ffe2a8 0%,rgba(255,210,140,0) 70%)}}
.band{{position:absolute;bottom:0;left:0;right:0;height:18px;background:linear-gradient(90deg,#ec5398,#c33f91,#e2a548)}}
.pill{{display:inline-block;padding:14px 30px;border-radius:40px;font-weight:900;font-size:30px;letter-spacing:.06em;text-transform:uppercase}}
.card{{left:70px;right:70px;background:#fff;border-radius:48px;padding:56px 56px;box-shadow:0 24px 60px rgba(150,70,60,.14)}}
.card h2{{font-family:Fraunces,serif;font-size:96px;line-height:1;color:#b8326f;margin:26px 0 22px}}
.card p{{font-size:52px;line-height:1.3;font-weight:700}}
.card .note{{font-size:40px;line-height:1.35;margin-top:30px;padding:26px 30px;background:#fff3e6;border-radius:26px;color:#7a4320;font-weight:700}}
.num{{width:96px;height:96px;border-radius:50%;background:linear-gradient(135deg,#ec5398,#e2a548);color:#fff;font:700 50px Fraunces;display:flex;align-items:center;justify-content:center}}
.prog{{position:absolute;top:250px;left:70px;right:70px;height:10px;border-radius:10px;background:rgba(184,50,111,.15)}}
.prog i{{display:block;height:100%;width:0;border-radius:10px;background:linear-gradient(90deg,#ec5398,#e2a548)}}
.wa{{display:inline-flex;align-items:center;gap:16px;background:#25a85a;color:#fff;font-weight:900;font-size:50px;padding:24px 42px;border-radius:70px;box-shadow:0 12px 28px rgba(37,168,90,.3)}}
</style></head><body>
<div id=sparks></div>
<div class=prog><i id=bar></i></div>
<!-- Escena 1: gancho (0-4.5s) -->
<div class=a id=s1hdr data-in=0.2 data-out=4.4 style="top:310px;left:70px;display:flex;align-items:center;gap:22px">
 <img src="{LOGO}" style="width:100px;height:100px;background:#fff;border-radius:26px;padding:10px;box-shadow:0 6px 18px rgba(120,40,60,.12)">
 <div><b class=serif style="font-size:42px;display:block">Dr. Javier Alarcón</b><span style="font-size:28px;opacity:.8">Ginecología Oncológica · Mama</span></div></div>
<div class=a id=s1pill data-in=0.5 data-out=4.4 style="top:520px;left:70px"><span class=pill style="background:#ec5398;color:#fff">Empiece el año con su chequeo</span></div>
<h1 class="a serif" id=s1t data-in=0.8 data-out=4.4 style="top:620px;left:70px;right:70px;font-size:132px;line-height:1;color:#b8326f">¿Qué exámenes le tocan este año?</h1>
<div class=a id=s1arch data-in=1.4 data-out=4.4 data-fx=up style="top:1110px;left:300px;width:480px;height:560px;border-radius:240px 240px 40px 40px;overflow:hidden;border:12px solid #fff;box-shadow:0 24px 50px rgba(120,40,60,.25)"><img src="{PERF}" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%"></div>
<!-- Escenas 2-4 -->
<div class="a card" id=c1 data-in=4.6 data-out=9.9 data-fx=right style="top:560px">
 <div style="display:flex;justify-content:space-between;align-items:flex-start"><div class=num>1</div><div class=a data-in=5.0 data-out=9.9 data-fx=pop style="position:relative">{ICO_CUELLO}</div></div>
 <h2>Cuello uterino</h2><p>Papanicolaou o prueba de VPH.</p>
 <p class="note a" data-in=6.4 data-out=9.9 style="position:relative">💛 Según su edad le digo cuál le corresponde y cada cuánto.</p></div>
<div class="a card" id=c2 data-in=10.0 data-out=15.3 data-fx=right style="top:560px">
 <div style="display:flex;justify-content:space-between;align-items:flex-start"><div class=num>2</div><div class=a data-in=10.4 data-out=15.3 data-fx=pop style="position:relative">{ICO_MAMA}</div></div>
 <h2>Mamas</h2><p>Examen clínico de mamas y, desde los 40 años, mamografía según su riesgo.</p>
 <p class="note a" data-in=11.8 data-out=15.3 style="position:relative">💛 Con antecedente familiar, se empieza antes.</p></div>
<div class="a card" id=c3 data-in=15.4 data-out=20.7 data-fx=right style="top:560px">
 <div style="display:flex;justify-content:space-between;align-items:flex-start"><div class=num>3</div><div class=a data-in=15.8 data-out=20.7 data-fx=pop style="position:relative">{ICO_BEBE}</div></div>
 <h2>Si busca embarazo</h2><p>Control preconcepcional y ácido fólico desde antes de embarazarse.</p>
 <p class="note a" data-in=17.2 data-out=20.7 style="position:relative">💛 Prepararse antes hace la diferencia.</p></div>
<!-- Escena 5: CTA -->
<div class="a" data-in=20.9 data-out=99 style="top:420px;left:70px;right:70px">
 <h2 class=serif style="font-size:96px;line-height:1.02;color:#b8326f">Sepa los suyos en 5 minutos</h2>
 <p style="font-size:46px;font-weight:700;line-height:1.3;margin-top:30px">Responda el cuestionario de mi web:</p></div>
<div class="a" data-in=21.5 data-out=99 data-fx=pop style="top:880px;left:70px;right:70px;text-align:center;background:#fff;border-radius:40px;padding:40px;box-shadow:0 20px 50px rgba(150,70,60,.14)">
 <div class=serif style="font-size:64px;font-weight:700;color:#b8326f">drjavieralarcon.pe<span style="color:#e2a548">/examenes</span></div>
 <div style="font-size:32px;font-weight:700;margin-top:12px;opacity:.7">Enlace en el perfil</div></div>
<div class="a" data-in=22.2 data-out=99 style="top:1180px;left:70px;right:70px;text-align:center"><span class=wa>{WA}974 411 783</span>
 <p class=serif style="font-size:46px;font-style:italic;margin-top:44px;color:#9a5a2a">Será un gusto atenderle.<br>— Dr. Javier Alarcón</p>
 <p style="font-size:26px;margin-top:30px;opacity:.6">Fuente: Minsa / OPS · Medicentro Especializado Los Cedros, Trujillo</p></div>
<div class=band></div>
<script>
const DUR=25.5;
// chispas doradas que flotan
const sp=document.getElementById('sparks');let S=[];
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
for(let i=0;i<14;i++){{const d=60+rnd()*180,e=document.createElement('div');e.className='spark';e.style.width=e.style.height=d+'px';sp.appendChild(e);S.push({{e,x:rnd()*1080-50,y:rnd()*1900,v:10+rnd()*25,o:.3+rnd()*.5,p:rnd()*6}});}}
const ease=t=>1-Math.pow(1-Math.min(Math.max(t,0),1),3);
const els=[...document.querySelectorAll('[data-in]')];
window.render=function(t){{
 document.getElementById('bar').style.width=Math.min(t/DUR*100,100)+'%';
 for(const s of S){{s.e.style.left=s.x+'px';s.e.style.top=(s.y-s.v*t)+'px';s.e.style.opacity=s.o*(0.7+0.3*Math.sin(t*1.3+s.p));}}
 for(const el of els){{
  const a=+el.dataset.in,b=+el.dataset.out,fx=el.dataset.fx||'fade';
  const i=ease((t-a)/0.6),o=ease((t-b+0.4)/0.4);
  let op=i*(1-o);el.style.opacity=op;
  let tr='';
  if(fx=='right')tr=`translateX(${{(1-i)*140-o*140}}px)`;
  else if(fx=='pop'){{const k=(t-a)/0.6;const s=k<1?0.6+0.4*ease(k)+0.08*Math.sin(Math.min(k,1)*Math.PI):1;tr=`scale(${{s}})`;}}
  else if(fx=='up')tr=`translateY(${{(1-i)*120}}px)`;
  else tr=`translateY(${{(1-i)*40}}px)`;
  el.style.transform=tr;
 }}
}};
window.DUR=DUR;render(0);
</script></body></html>'''
pathlib.Path('reel.html').write_text(html)
