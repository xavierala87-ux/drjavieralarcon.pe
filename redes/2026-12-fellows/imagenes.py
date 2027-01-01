exec(open('gen2.py').read())
eco=f'''<circle cx="70" cy="100" r="10" fill="{G}" opacity=".7"/><circle cx="285" cy="125" r="7" fill="{W}"/>
<rect x="60" y="110" width="230" height="170" rx="20" fill="{PL}"/><rect x="74" y="124" width="202" height="142" rx="12" fill="#2b1026"/>
<path d="M175 134 L120 250 A110 110 0 0 0 230 250 Z" fill="#5b3a55"/>
<ellipse cx="172" cy="205" rx="26" ry="18" fill="#2b1026" stroke="#d9c3d2" stroke-width="3"/>
<path d="M140 228 q35 12 70 0" stroke="#d9c3d2" stroke-width="3" fill="none" opacity=".7"/>
<circle cx="250" cy="145" r="5" fill="{G}"/><rect x="86" y="140" width="30" height="6" rx="3" fill="#7d5a75"/><rect x="86" y="152" width="20" height="6" rx="3" fill="#7d5a75"/>
<rect x="150" y="280" width="50" height="28" fill="{PL}"/><rect x="110" y="306" width="130" height="14" rx="7" fill="{PL}"/>
<path d="M245 330 q20 -40 0 -70" stroke="{M}" stroke-width="6" fill="none" stroke-linecap="round"/>
<rect x="232" y="318" width="30" height="58" rx="14" fill="{R}"/><rect x="236" y="364" width="22" height="16" rx="6" fill="{G}"/>
<circle cx="95" cy="350" r="34" fill="{G}"/><path d="M80 350 l11 11 l20 -22" stroke="{W}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'''
tpl('imagenes-fellows','Nuevo · Fellows y Residentes','Imágenes en Ginecología, Obstetricia y Mama','Cómo hacer e informar cada estudio, y qué tan bien rinde cada uno.',
 lst(['🩻 23 guías: IOTA, O-RADS, IETA, MUSA, IDEA, ISUOG, BI-RADS y más','📊 24 tablas de sensibilidad y especificidad: de la masa anexial al acretismo','🔗 Oncoginecología, Mama, Ginecología y Obstetricia, con su fuente'],1,26),True,60,840,ill=eco)
import pathlib;pathlib.Path('imagenes-fellows.html').write_text(P['imagenes-fellows'])
