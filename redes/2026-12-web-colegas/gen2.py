import re,json,html,pathlib
exec(open('gen.py').read().split("P={}")[0])
WARM='linear-gradient(160deg,#fff7ef 0%,#fde6d8 55%,#f9cfc4 100%)'
PLUM='linear-gradient(155deg,#b8326f 0%,#8d2a6b 55%,#5a1f4f 100%)'
h=open('/mnt/project-files/web-personal/index.html').read()
D=json.loads(re.search(r'<script type="application/json" id="siteData">(.*?)</script>',h,re.S).group(1))
ED=D['colegas']['ediciones'][0]; ITS=ED['items']
P={}
# Lanzamiento web
P['web-1-lanzamiento']=page(hdr()+sparks(9,41)+ARCH(400,540,610,330)+f'''
<div style="position:absolute;left:70px;top:320px;width:520px">
<span class=pill style="background:#ec5398;color:#fff">Nuevo</span>
<h1 class=serif style="font-size:92px;line-height:1.02;margin:30px 0 26px;color:#b8326f">Estrené mi página web</h1>
<p style="font-size:34px;line-height:1.35;font-weight:600">Un espacio para que usted resuelva sus dudas con calma, desde su celular.</p></div>
<div style="position:absolute;left:70px;right:70px;top:930px;display:grid;grid-template-columns:1fr 1fr;gap:18px">
{''.join(f'<div style="background:#fff;border-radius:24px;padding:22px 26px;font-size:28px;font-weight:700;box-shadow:0 8px 20px rgba(150,70,60,.08)"><span style="color:#ec5398">✓</span> {x}</div>' for x in ['Qué exámenes le tocan','Señales para consultar','Guías para prepararse','Dónde y cuándo atiendo'])}
</div>
<div style="position:absolute;left:70px;right:70px;bottom:50px;display:flex;justify-content:space-between;align-items:center">
<div class=serif style="font-size:46px;font-weight:700;color:#4a1d3f">drjavieralarcon.pe</div><div class=wa style="font-size:30px;padding:14px 26px">{WA}974 411 783</div></div><div class=band></div>''',WARM)
# Colegas carrusel por área
AREAS=[('onco','Ginecología oncológica'),('mama','Mama'),('gine','Ginecología'),('obst','Obstetricia')]
def journal(c):
    m=re.search(r'\. ([A-Z][^.]+(?:\.[^.]+)*?)\. (\d{4});',c); 
    m=re.search(r'\.\s([A-Z][A-Za-z &]+)\.\s(\d{4})',c)
    return f"{m.group(1)} {m.group(2)}" if m else ''
def first(c): return c.split(',')[0]+' et al.'
for key,area in AREAS:
    sel=[(i+1,it) for i,it in enumerate(ITS) if it['area']==area]
    P[f'col-{key}-0']=page(hdr(True)+sparks(10,50)+f'''
<div style="position:absolute;left:70px;top:330px;width:940px;color:#fff">
<span class=pill style="background:rgba(255,255,255,.18);color:#fff">Para colegas · {ED['edicion']}</span>
<h1 class=serif style="font-size:96px;line-height:1.03;margin:34px 0 26px;color:#ffe2b8">Lo más relevante del mes</h1>
<h2 class=serif style="font-size:62px;font-weight:600">{area}</h2>
<p style="font-size:34px;line-height:1.4;margin-top:34px;max-width:820px;opacity:.92">{len(sel)} estudios seleccionados. Resúmenes fieles a lo publicado por los autores, con su cita.</p>
<p style="font-size:30px;font-weight:800;margin-top:40px;color:#ffe2b8">Deslice para leer →</p></div>
<div style="position:absolute;left:70px;bottom:60px;color:#fff;font-size:30px;font-weight:700">Resúmenes completos en drjavieralarcon.pe › Para colegas</div><div class=band></div>''',PLUM)
    for k,(n,it) in enumerate(sel,1):
        concl=it['conclusion']; fs=42 if len(concl)<250 else 38 if len(concl)<330 else 35 if len(concl)<400 else 32
        tt=it['titulo']; ts=64 if len(tt)<70 else 56 if len(tt)<100 else 50
        P[f'col-{key}-{k}']=page(sparks(4,60+n)+f'''
<div style="position:absolute;top:60px;left:70px;right:70px;display:flex;justify-content:space-between;align-items:center"><span class=pill style="background:#fff;color:#c33f91;font-size:20px">Para colegas · {area}</span><span style="font-size:24px;font-weight:700;opacity:.6">{k} / {len(sel)}</span></div>
<div style="position:absolute;left:70px;right:70px;top:160px;bottom:150px;background:#fff;border-radius:44px;padding:56px 58px;box-shadow:0 20px 50px rgba(150,70,60,.12);display:flex;flex-direction:column">
<p style="font-size:24px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:#c33f91">{html.escape(it['tipo'])}</p>
<h2 class=serif style="font-size:{ts}px;line-height:1.08;color:#4a1d3f;margin:18px 0 30px">{html.escape(tt)}</h2>
<p style="font-size:24px;font-weight:800;color:#9a5a2a;text-transform:uppercase;letter-spacing:.05em">Conclusión de los autores</p>
<p style="font-size:{fs}px;line-height:1.42;margin-top:12px;font-weight:600">{html.escape(concl)}</p>
<p style="margin-top:auto;font-size:26px;opacity:.75;line-height:1.35">{html.escape(first(it['cita']))} {html.escape(journal(it['cita']))}</p></div>
<div style="position:absolute;left:70px;right:70px;bottom:50px;display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:700"><span>Dr. Javier Alarcón Gutiérrez</span><span style="color:#b8326f">drjavieralarcon.pe</span></div><div class=band></div>''',WARM)
for k,v in P.items(): pathlib.Path(f'{k}.html').write_text(v)
pass
def lst(items,cols=1,fs=30):
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:16px">'+''.join(f'<div style="background:#fff;border-radius:22px;padding:20px 26px;font-size:{fs}px;font-weight:700;line-height:1.3;box-shadow:0 8px 20px rgba(150,70,60,.08)">{x}</div>' for x in items)+'</div>'
def foot(): return f'<div style="position:absolute;left:70px;right:70px;bottom:50px;display:flex;justify-content:space-between;align-items:center"><div class=serif style="font-size:42px;font-weight:700;color:#4a1d3f">drjavieralarcon.pe</div><div class=wa style="font-size:30px;padding:14px 26px">{WA}974 411 783</div></div><div class=band></div>'
exec(open('ill.py').read())
def tpl(name,pill,title,sub,body,photo=False,tfs=84,top=None,ill=None):
    w=520 if photo else 940
    P[name]=page(hdr()+sparks(8,hash(name)%100)+((wrap(ill) if ill else ARCH(360,470,650,280)) if photo else '')+f'''
<div style="position:absolute;left:70px;top:270px;width:{w}px"><span class=pill style="background:#ec5398;color:#fff">{pill}</span>
<h1 class=serif style="font-size:{tfs}px;line-height:1.03;margin:26px 0 20px;color:#b8326f">{title}</h1>
<p style="font-size:32px;line-height:1.35;font-weight:600">{sub}</p></div>
<div style="position:absolute;left:70px;right:70px;top:{top or (800 if photo else 720)}px">{body}</div>'''+foot(),WARM)
tpl('web-2-cuestionario','Nuevo · gratis','¿Qué exámenes le tocan este año?','Responda unas preguntas sencillas y véalo al instante, desde su celular.',
 lst(['🤰 ¿Está embarazada? Sus controles según sus semanas','🌸 ¿No está embarazada? Sus exámenes preventivos por edad','⏱️ Toma unos 5 minutos y sus datos son confidenciales']),True,76,930,ill=phone)
tpl('web-3-cuando-consultar','Cuándo consultar','No se asuste, pero tampoco lo deje pasar','Revisar estas señales a tiempo le da tranquilidad.',
 '<p style="font-size:26px;font-weight:800;color:#9a5a2a;margin:0 0 12px;text-transform:uppercase">Mama y cáncer</p>'+lst(['Bulto en la mama o la axila, aunque no duela','Sangrado después de la menopausia'],2,27)+
 '<p style="font-size:26px;font-weight:800;color:#9a5a2a;margin:22px 0 12px;text-transform:uppercase">Ginecología</p>'+lst(['Reglas muy abundantes o de más de 7 días','Pérdida de orina al toser o reír'],2,27)+
 '<p style="font-size:26px;font-weight:800;color:#9a5a2a;margin:22px 0 12px;text-transform:uppercase">Embarazo · acuda de inmediato</p>'+lst(['Sangrado o pérdida de líquido','Dolor de cabeza intenso o visión borrosa'],2,27),False,80,600)
tpl('web-4-preparese','Guías gratis en PDF','Prepárese para su examen','Llegar bien preparada evita repetirlo y hace su resultado más confiable.',
 lst(['📄 Papanicolaou y prueba de VPH','📄 Colposcopía','📄 Ecografía ginecológica','📄 Mamografía y ecografía de mamas','📄 Cuidados después de su cirugía'],1,28),True,80,770,ill=doc)
tpl('web-5-primera-consulta','Paso a paso','Su primera consulta','Así aprovechamos mejor el tiempo juntos.',
 lst(['<span style="color:#ec5398">1</span> · Agende por WhatsApp con su nombre y motivo','<span style="color:#ec5398">2</span> · Responda el cuestionario de mi web (5 min)','<span style="color:#ec5398">3</span> · Traiga sus resultados, aunque sean antiguos','<span style="color:#ec5398">4</span> · Llegue 15 minutos antes; puede venir acompañada'],1,30),True,88,ill=cal)
tpl('web-6-donde-atiendo','Dónde atiendo','Medicentro Especializado Los Cedros','Urb. Los Cedros Mz. H Lt. 04, esquina Los Cuarzos y Jaspe, frente a la RENIEC de Pablo Casals, Trujillo.',
 lst(['🕗 Lunes a sábado: 8:00 a. m. – 1:00 p. m.','🕒 Lunes a viernes: 3:00 – 8:00 p. m.','🚑 Emergencias 24 h: 990 099 094','💻 Teleconsulta por videollamada'],1,30),False,80)
tpl('web-7-formacion','Mi 2026','Seguí actualizándome para atenderla mejor','Gracias por su confianza este año.',
 lst(['🎓 XXV Congreso Latinoamericano FLASOG · Lima','🎤 Ponente · II Congreso Nacional de Colposcopía · Trujillo','🏅 Reconocimiento · Día de la Medicina Peruana','🎓 I Congreso Internacional de Oncología Ginecológica · Lima'],1,28),True,70,ill=cap)

for n,it in enumerate(ITS,1):
    concl=it['conclusion']; fs=42 if len(concl)<250 else 38 if len(concl)<330 else 35 if len(concl)<400 else 32
    tt=it['titulo']; ts=64 if len(tt)<70 else 56 if len(tt)<100 else 50
    P[f'estudio-{n:02d}']=page(sparks(4,60+n)+f'''
<div style="position:absolute;top:60px;left:70px;right:70px;display:flex;justify-content:space-between;align-items:center"><span class=pill style="background:#fff;color:#c33f91;font-size:20px">Para colegas · {it['area']}</span><span style="font-size:22px;font-weight:700;opacity:.65">Lo más relevante de {ED['edicion']}</span></div>
<div style="position:absolute;left:70px;right:70px;top:160px;bottom:150px;background:#fff;border-radius:44px;padding:56px 58px;box-shadow:0 20px 50px rgba(150,70,60,.12);display:flex;flex-direction:column">
<p style="font-size:24px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:#c33f91">{html.escape(it['tipo'])}</p>
<h2 class=serif style="font-size:{ts}px;line-height:1.08;color:#4a1d3f;margin:18px 0 30px">{html.escape(tt)}</h2>
<p style="font-size:24px;font-weight:800;color:#9a5a2a;text-transform:uppercase;letter-spacing:.05em">Conclusión de los autores</p>
<p style="font-size:{fs}px;line-height:1.42;margin-top:12px;font-weight:600">{html.escape(concl)}</p>
<p style="margin-top:auto;font-size:28px;font-weight:800;color:#b8326f;line-height:1.35">Resumen completo, resultados y fuente en drjavieralarcon.pe › Para colegas</p></div>
<div style="position:absolute;left:70px;right:70px;bottom:50px;display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:700"><span>Dr. Javier Alarcón Gutiérrez</span><span style="color:#b8326f">drjavieralarcon.pe</span></div><div class=band></div>''',WARM)
for k,v in P.items(): pathlib.Path(f'{k}.html').write_text(v)
print(' '.join(k for k in P if k.startswith('estudio')))
