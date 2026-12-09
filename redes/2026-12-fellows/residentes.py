exec(open('gen2.py').read())
tpl('residentes-go','Nuevo · Para residentes','Para residentes: Ginecología y Obstetricia','97 estudios clave, resumidos en español para su formación.',
 lst(['🌸 Ginecología: 51 estudios (endometriosis, miomas, menopausia, VPH)','🤰 Obstetricia: 46 estudios (WOMAN, ARRIVE, MAGPIE, ASPRE, CHAP)','🔬 Ensayos en curso primero, con fecha estimada de cierre','✍️ Conclusión de los autores y comentario por separado'],1,26),True,72,800,ill=cap)
import pathlib;pathlib.Path('residentes-go.html').write_text(P['residentes-go'])
