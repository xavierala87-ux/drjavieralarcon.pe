import base64, pathlib
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
PERF=f"data:image/jpeg;base64,{b64('dr-alarcon-perfil.jpg')}"
LOGO=f"data:image/png;base64,{b64('logo-dr-alarcon.png')}"
WA='<svg viewBox="0 0 24 24" width="34" height="34" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>'
CSS="""
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=Nunito:wght@500;600;700;800&display=block');
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:'Nunito',sans-serif;color:#4a1d3f;position:relative}
.serif{font-family:'Fraunces',serif}
.hdr{position:absolute;top:56px;left:70px;display:flex;align-items:center;gap:20px;z-index:5}
.hdr img{width:84px;height:84px;background:#fff;border-radius:22px;padding:8px;box-shadow:0 6px 18px rgba(120,40,60,.12)}
.hdr b{font-family:'Fraunces',serif;font-size:36px;display:block;font-weight:600}
.hdr span{font-size:21px;opacity:.8}
.pill{display:inline-block;padding:12px 26px;border-radius:40px;font-weight:800;font-size:24px;letter-spacing:.06em;text-transform:uppercase}
.wa{display:inline-flex;align-items:center;gap:14px;background:#25a85a;color:#fff;font-weight:800;font-size:38px;padding:20px 34px;border-radius:60px;box-shadow:0 10px 24px rgba(37,168,90,.3)}
.band{position:absolute;bottom:0;left:0;right:0;height:14px;background:linear-gradient(90deg,#ec5398,#c33f91,#e2a548)}
.spark{position:absolute;border-radius:50%;background:radial-gradient(circle,#ffe2a8 0%,rgba(255,210,140,.0) 70%)}
"""
def page(body,bg): return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body style=\"background:{bg}\">{body}</body></html>"
def hdr(light=False):
    c='#fff' if light else '#4a1d3f'
    return f'<div class=hdr style="color:{c}"><img src="{LOGO}"><div><b>Dr. Javier Alarcón Gutiérrez</b><span>Ginecología Oncológica · Enfermedades de la Mama · Ginecología y Obstetricia</span></div></div>'
def sparks(n=8,seed=1):
    import random; r=random.Random(seed); s=''
    for _ in range(n):
        d=r.randint(60,200); s+=f'<div class=spark style="width:{d}px;height:{d}px;left:{r.randint(-50,1050)}px;top:{r.randint(150,1250)}px;opacity:{r.uniform(.35,.8):.2f}"></div>'
    return s
ARCH=lambda w,h,l,t: f'<div style="position:absolute;left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{w//2}px {w//2}px 36px 36px;overflow:hidden;box-shadow:0 24px 50px rgba(120,40,60,.25);border:10px solid #fff"><img src="{PERF}" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%"></div>'
P={}
WARM='linear-gradient(160deg,#fff7ef 0%,#fde6d8 55%,#f9cfc4 100%)'
P['1-campana']=page(hdr()+sparks(9,2)+ARCH(470,640,560,300)+f'''
<div style="position:absolute;left:70px;top:300px;width:460px">
<span class=pill style="background:#ec5398;color:#fff">Campaña de diciembre</span>
<h1 class=serif style="font-size:112px;line-height:1;margin:34px 0 26px;color:#b8326f">Regale<br>salud</h1>
<p style="font-size:36px;line-height:1.35;font-weight:600">Regale un chequeo preventivo a su mamá, hermana, pareja o amiga.</p>
<p class=serif style="font-size:34px;line-height:1.3;margin-top:26px;font-style:italic;color:#9a5a2a">Cuidar a quien quiere también es un regalo.</p>
</div>
<div style="position:absolute;left:70px;right:70px;bottom:70px;display:flex;justify-content:space-between;align-items:center">
<div class=wa>{WA}974 411 783</div><div style="font-size:30px;font-weight:800;color:#b8326f">Pregunte por nuestra oferta</div></div><div class=band></div>''',WARM)
P['2-carrusel-1']=page(hdr()+sparks(7,3)+f'''
<div style="position:absolute;left:70px;top:330px;width:940px">
<span class=pill style="background:#fff;color:#c33f91;box-shadow:0 4px 14px rgba(0,0,0,.06)">Aprenda sobre su salud</span>
<h1 class=serif style="font-size:104px;line-height:1.02;margin:36px 0 30px;color:#b8326f">Cierre el año con sus controles al día</h1>
<p style="font-size:38px;font-weight:600;line-height:1.35;max-width:620px">Tres preguntas sencillas para empezar el próximo año tranquila.</p>
<p style="font-size:30px;font-weight:800;margin-top:40px;color:#9a5a2a">Deslice para leer →</p></div>
<div style="position:absolute;right:70px;bottom:90px;width:300px;height:300px;border-radius:50%;overflow:hidden;border:10px solid #fff;box-shadow:0 20px 40px rgba(120,40,60,.25)"><img src="{PERF}" style="width:100%;height:150%;object-fit:cover;object-position:50% 0"></div>
<div class=band></div>''',WARM)
SL=[("Cuello uterino","¿Ya hizo su Papanicolaou o prueba de VPH?","Es un examen rápido. Le explico cada paso antes de empezar."),
("Mamas","¿Le tocaba su control o su mamografía?","Si no sabe cuál le corresponde, lo vemos juntos según su edad y su historia."),
("Pendientes","¿Tiene resultados que aún no revisa con su médico?","Tráigalos: los revisamos con calma y le explico qué significan.")]
for i,(t,q,w) in enumerate(SL,1):
    P[f'2-carrusel-{i+1}']=page(sparks(5,10+i)+f'''
<div style="position:absolute;top:70px;left:70px;display:flex;align-items:center;gap:22px"><div style="width:84px;height:84px;border-radius:50%;background:linear-gradient(135deg,#ec5398,#e2a548);color:#fff;font:700 42px Fraunces;display:flex;align-items:center;justify-content:center">{i}</div><span style="font-size:26px;font-weight:700;opacity:.75">Cierre el año con sus controles al día</span></div>
<div style="position:absolute;left:70px;right:70px;top:380px;background:#fff;border-radius:44px;padding:70px 64px;box-shadow:0 20px 50px rgba(150,70,60,.12)">
<div style="width:90px;height:8px;border-radius:8px;background:#ec5398;margin-bottom:34px"></div>
<h2 class=serif style="font-size:96px;line-height:1;color:#b8326f;margin-bottom:34px">{t}</h2>
<p style="font-size:44px;line-height:1.3;font-weight:700">{q}</p>
<p style="font-size:34px;line-height:1.4;margin-top:40px;padding:30px 34px;background:#fff3e6;border-radius:26px;color:#7a4320;font-weight:600">💛 {w}</p></div>
<div style="position:absolute;right:70px;bottom:60px;font-size:24px;font-weight:700;opacity:.6">{i+1} / 5</div><div class=band></div>''',WARM)
P['2-carrusel-5']=page(hdr(True)+sparks(10,20)+ARCH(380,500,630,620)+f'''
<div style="position:absolute;left:70px;top:280px;width:900px;color:#fff">
<h2 class=serif style="font-size:84px;line-height:1.05">Agende antes de fin de año y empiece el próximo tranquila.</h2>
<p class=serif style="font-size:40px;font-style:italic;margin-top:30px;color:#ffe2b8">Será un gusto atenderle.</p></div>
<div style="position:absolute;left:70px;bottom:120px;color:#fff"><div class=wa>{WA}Citas: 974 411 783</div><p style="font-size:24px;margin-top:30px;opacity:.85">Fuente: Minsa</p></div><div class=band></div>''','linear-gradient(155deg,#b8326f 0%,#8d2a6b 55%,#5a1f4f 100%)')
P['3-fecha']=page(hdr(True)+sparks(16,30)+ARCH(420,560,590,560)+f'''
<div style="position:absolute;left:70px;top:270px;width:940px;color:#fff">
<span class=pill style="background:rgba(255,255,255,.2);color:#fff">Diciembre</span>
<h1 class=serif style="font-size:128px;line-height:1;margin:30px 0 30px;color:#ffe2b8">¡Felices<br>fiestas!</h1>
<p style="font-size:38px;line-height:1.4;font-weight:600;max-width:500px">Gracias por su confianza este año. Le deseo salud y paz junto a su familia.</p>
<p class=serif style="font-size:38px;font-style:italic;margin-top:36px;color:#ffe2b8">— Dr. Javier Alarcón</p></div>
<div style="position:absolute;left:70px;bottom:70px"><div class=wa>{WA}974 411 783</div></div><div class=band></div>''','linear-gradient(160deg,#d9547f 0%,#a8326b 50%,#6a2350 100%)')
for k,v in P.items(): pathlib.Path(f'{k}.html').write_text(v)
