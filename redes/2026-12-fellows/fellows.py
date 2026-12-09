exec(open('gen2.py').read())
tpl('fellows','Nuevo · Para colegas','Fellows y Residentes','Estudios clave y herramientas de ginecología oncológica y mastología, en español.',
 lst(['📚 278 estudios clave resumidos, ahora con NTG','🧮 Calvert, EQD2, RMI, PCI/Fagotti, NNT','🧭 Algoritmos de cérvix, endometrio, ovario y mama','📝 Autoevaluación mensual y lectura crítica'],1,28),True,80,800,ill=doc)
import pathlib;pathlib.Path('fellows.html').write_text(P['fellows'])
