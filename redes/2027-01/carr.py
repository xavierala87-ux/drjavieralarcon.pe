exec(open('gen2.py').read().split('for n,it in enumerate(ITS')[0].replace("ITS=ED['items']","ITS=[]"))
import pathlib
P.clear()
M='Mama maligno';B='Mama benigno';O='Ginecología oncológica';OB='Obstetricia';G='Ginecología'
S={
'colegas-ene-1':('6 de enero',[(O,'PAOLA-1: olaparib + bevacizumab en HRD+ según momento quirúrgico'),(M,'ScreenTrustMRI: RM suplementaria guiada por IA'),(OB,'iHOLDs: oxitocina en dosis alta para la inducción'),(G,'Manchester vs. histeropexia sacroespinosa a 5 años'),(B,'Histología de la enfermedad mamaria benigna y riesgo de cáncer'),(O,'Cáncer de cérvix según ronda de tamizaje y genotipo de VPH'),(OB,'Balón doble, misoprostol oral o ambos')]),
'colegas-ene-2':('13 de enero',[(O,'HIPEC en cáncer ginecológico avanzado tras OVHIPEC-1'),(M,'JCOG1806: omitir la cirugía en HER2+ con respuesta completa'),(OB,'Control estricto de la PA en hipertensión crónica'),(G,'Láser vaginal en el síndrome genitourinario (Cochrane)'),(B,'Mastitis granulomatosa idiopática: guía de Estocolmo'),(M,'OPBC-09: implantes prepectorales con radioterapia'),(G,'VPH nonavalente: 2 vs. 3 dosis')]),
'colegas-ene-3':('20 de enero',[(O,'DIU-LNG para preservar la fertilidad en endometrio'),(M,'Young Boost: 26 vs. 16 Gy en mujeres de 50 años o menos'),(OB,'APOSTEL 3 y 8: tocólisis después de las 30 semanas'),(G,'Terapia hormonal a los 45–60 años y demencia'),(B,'Upgrade maligno en lesiones B3: puntaje predictivo'),(O,'Seroso de bajo grado: momento de la cirugía y residuo'),(OB,'Paracetamol prenatal y autismo: metaanálisis')]),
'colegas-ene-4':('27 de enero',[(O,'Neuroendocrino de cérvix en estadio inicial'),(M,'BREAST-AB: irrigación antibiótica del implante'),(OB,'Vacuna materna contra el VSR en la práctica real'),(G,'Solo progestágeno y tromboembolia venosa'),(B,'Phyllodes: biopsia con aguja gruesa vs. pieza final'),(G,'FIGO: anticoncepción en la cesárea'),(B,'Mastitis granulomatosa: corticoide intralesional vs. sistémico')]),
}
for k,(fecha,its) in S.items():
  body='<div style="display:grid;gap:9px">'+''.join(f'<div style="background:#fff;border-radius:20px;padding:8px 22px;box-shadow:0 8px 20px rgba(150,70,60,.08)"><div style="font-size:17px;font-weight:800;color:#c33f91;text-transform:uppercase;letter-spacing:.05em">{i+1} · {a}</div><div style="font-size:23px;font-weight:700;line-height:1.2;margin-top:2px">{t}</div></div>' for i,(a,t) in enumerate(its))+'<p style="font-size:22px;font-weight:700;opacity:.7;margin-top:4px">Deslice para ver cada conclusión →</p></div>'
  tpl(k,'Para colegas · Estudios de la semana','7 estudios clave, en un solo vistazo','Lo más relevante del mes, resumido en español.',body,False,64,585)
  pathlib.Path(f'ene/{k}.html').write_text(P[k])
