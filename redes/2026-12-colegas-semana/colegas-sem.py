exec(open('gen2.py').read())
import pathlib
S={
'colegas-sem1':('23 de diciembre',[('Ginecología oncológica','QT neoadyuvante + cirugía vs. QRT en cérvix (Cochrane)'),('Mama','Ganglio centinela solo con azul patente tras neoadyuvancia'),('Ginecología','Natsal: VPH, vacunación y tamizaje, 1999–2024'),('Obstetricia','Misoprostol oral a dosis bajas para inducción (Cochrane)'),('Ginecología oncológica','Inmunoterapia en cáncer de endometrio avanzado')]),
'colegas-sem2':('30 de diciembre',[('Mama','Endocrinoterapia primaria vs. cirugía en mujeres mayores RE+'),('Ginecología','Prueba de VPH en mujeres de 25 a 29 años'),('Obstetricia','Clorhexidina vaginal antes de la cesárea de emergencia'),('Mama','PROCEM: mamografía con contraste preoperatoria'),('Ginecología','Mifepristona como anticoncepción de emergencia (Cochrane)')]),
'colegas-sem3':('6 de enero',[('Obstetricia','Paracetamol prenatal y autismo: metaanálisis bayesiano'),('Mama','Implantes prepectorales con poliuretano y radioterapia'),('Ginecología','FIGO: anticoncepción en la cesárea'),('Obstetricia','Balón doble, misoprostol oral o ambos'),('Mama','evERA: giredestrant + everolimus tras CDK4/6')]),
}
for k,(fecha,its) in S.items():
  body='<div style="display:grid;gap:14px">'+''.join(f'<div style="background:#fff;border-radius:22px;padding:16px 26px;box-shadow:0 8px 20px rgba(150,70,60,.08)"><div style="font-size:19px;font-weight:800;color:#c33f91;text-transform:uppercase;letter-spacing:.05em">{i+1} · {a}</div><div style="font-size:27px;font-weight:700;line-height:1.25;margin-top:4px">{t}</div></div>' for i,(a,t) in enumerate(its))+'<p style="font-size:24px;font-weight:700;opacity:.7;margin-top:6px">Deslice para ver cada conclusión →</p></div>'
  tpl(k,'Para colegas · Estudios de la semana','5 estudios clave, en un solo vistazo','Lo más relevante de noviembre de 2026, resumido en español.',body,False,70,595)
  pathlib.Path(k+'.html').write_text(P[k])
