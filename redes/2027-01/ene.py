exec(open('gen2.py').read().split('for n,it in enumerate(ITS')[0].replace("ITS=ED['items']","ITS=[]"))
import pathlib
P.clear()
def AF(i,w=470,h=640,l=560,t=290,pos='50% 20%'):
    return f'<div style="position:absolute;left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{w//2}px {w//2}px 36px 36px;overflow:hidden;box-shadow:0 24px 50px rgba(120,40,60,.25);border:10px solid #fff"><img src="data:image/jpeg;base64,{b64(f"ene/f{i}.jpg")}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
def tf(name,foto,pill,title,sub,body,tfs=80,top=960,pos='50% 20%',ah=640):
    P[name]=page(hdr()+sparks(8,hash(name)%100)+AF(foto,pos=pos,h=ah)+f'''
<div style="position:absolute;left:70px;top:270px;width:480px"><span class=pill style="background:#ec5398;color:#fff">{pill}</span>
<h1 class=serif style="font-size:{tfs}px;line-height:1.03;margin:26px 0 20px;color:#b8326f">{title}</h1>
<p style="font-size:31px;line-height:1.35;font-weight:600">{sub}</p></div>
<div style="position:absolute;left:70px;right:70px;top:{top}px">{body}</div>'''+foot(),WARM)
tf('ene-01-anio-nuevo',6,'Feliz 2027','¡Gracias por su confianza!','Le deseo un año lleno de salud, junto a los suyos.',
 lst(['💛 Este año, usted es primero: un chequeo a tiempo da tranquilidad'],1,30),82,990)
tf('ene-02-campana',4,'Campaña preventiva de enero','Empiece el año con su chequeo','Para mujeres de 25 a 65 años sin control en el último año.',
 lst(['🩺 Consulta ginecológica preventiva','🔬 Papanicolaou o prueba de VPH (desde los 30)','🎀 Examen clínico de mamas'],1,28),74,950)
tf('ene-03-cuestionario',1,'Gratis · 3 minutos','¿Qué exámenes le tocan en 2027?','Responda unas preguntas y véalo al instante, desde su celular.',
 lst(['🤰 Embarazada: sus controles según sus semanas','🌸 No embarazada: sus exámenes preventivos por edad'],1,28),72,1000,'50% 15%')
tf('ene-04-ecografia',3,'En mi consultorio','Ecografía en la misma consulta','La hago yo mismo, y le explico lo que vemos en el momento.',
 lst(['🎀 Gineco-oncológica y Mamaria', '🌸 Ginecológica - Pélvica', '🤰 Obstétrica: genética, morfológica, Doppler Fetal, 3D/4D'],1,27),74,950)
tf('ene-05-cirugia',7,'Antes de operarse','5 preguntas para su consulta','Llevarlas anotadas le ayuda a decidir con calma.',
 lst(['1 · ¿Por qué necesito operarme y qué pasa si espero?','2 · ¿Hay otras opciones?','3 · ¿Será por laparoscopía o cirugía abierta?','4 · ¿Cuánto dura la recuperación?','5 · ¿Qué cuidados tendré en casa?'],1,25),74,800,'50% 40%',490)
# blog notices (drawings)
lazo=f'''<circle cx="70" cy="95" r="10" fill="{G}" opacity=".7"/><circle cx="170" cy="225" r="125" fill="{W}"/>
<path d="M170 150 c-40 -50 -95 5 -40 75 l90 110" stroke="{R}" stroke-width="26" fill="none" stroke-linecap="round"/><path d="M170 150 c40 -50 95 5 40 75 l-90 110" stroke="{M}" stroke-width="26" fill="none" stroke-linecap="round"/>
<circle cx="255" cy="335" r="34" fill="{G}"/><path d="M240 335 l10 10 l18 -20" stroke="{W}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'''
tpl('ene-blog-mamografia','Nuevo en el blog','Mamografía: desde qué edad y cada cuánto','Depende de su edad y de su riesgo. Se lo explico paso a paso.',
 lst(['📅 Cuándo empezar y cada cuánto repetirla','👩‍👧 Si hay cáncer de mama en la familia, puede tocar antes','🩺 Qué hacer si le piden más estudios'],1,27),True,66,870,ill=lazo)
tpl('ene-blog-eco-mamo','Nuevo en el blog','¿Ecografía de mamas o mamografía?','Cuál necesita según su edad, y cuándo se combinan.',
 lst(['🌸 Menores de 40: suele empezarse por la ecografía','🎀 Desde los 40: la mamografía es la base del control','🔍 Mamas densas: a veces se usan las dos'],1,27),True,66,870,ill=doc)
tpl('ene-blog-vph','Nuevo en el blog','VPH positivo: qué significa y qué hacer ahora','Respire tranquila: VPH positivo no es cáncer.',
 lst(['💛 La mayoría de infecciones se van solas en 1 o 2 años','📅 Lo importante es no dejar su control','🔬 A veces se completa con una colposcopía'],1,27),True,66,870,ill=cal)
tpl('ene-fellows-mgi','Para Fellows y residentes','Mastitis granulomatosa idiopática','Cómo estudiarla y tratarla: guía multidisciplinaria (Läkartidningen, 2026).',
 lst(['🔎 Piénsela ante una «mastitis» que no responde a antibióticos en mujer joven','🧪 Biopsia con aguja gruesa: descartar cáncer y tuberculosis','💊 Drenaje guiado y corticoide antes que cirugía amplia'],1,28),False,80,700)
for k,v in P.items(): pathlib.Path(f'ene/{k}.html').write_text(v)
print(list(P))
