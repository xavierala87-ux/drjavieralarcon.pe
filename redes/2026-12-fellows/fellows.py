exec(open('gen2.py').read())
tpl('fellows','Nuevo · Para colegas','Fellows y Residentes','Estudios clave y herramientas de ginecología oncológica y mastología, en español.',
 lst(['📚 263 estudios clave resumidos · 157 hitos de guías','🧮 Calvert, EQD2, RMI, PCI/Fagotti, NNT','🧭 Algoritmos de cérvix, endometrio, ovario y mama','📝 Autoevaluación mensual y lectura crítica'],1,28),True,80,800,ill=doc)
import pathlib;pathlib.Path('fellows.html').write_text(P['fellows'])
