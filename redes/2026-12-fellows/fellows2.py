exec(open('gen2.py').read())
tpl('fellows-2','Nuevo · Para colegas','Fellows: ahora Ginecología y Obstetricia','97 estudios clave más, resumidos en español para residentes, fellows, ginecólogos y obstetras.',
 lst(['🌸 Ginecología: 51 estudios (endometriosis, miomas, menopausia, VPH)','🤰 Obstetricia: 46 estudios (WOMAN, ARRIVE, MAGPIE, ASPRE, CHAP)','🔬 Ensayos en curso primero, con fecha estimada de cierre','✍️ Conclusión de los autores y comentario por separado'],1,26),True,72,800,ill=cap)
import pathlib;pathlib.Path('fellows-2.html').write_text(P['fellows-2'])
