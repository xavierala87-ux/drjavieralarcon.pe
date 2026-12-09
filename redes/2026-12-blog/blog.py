exec(open('gen2.py').read())
lupa=f'''<circle cx="70" cy="95" r="10" fill="{G}" opacity=".7"/><circle cx="285" cy="130" r="7" fill="{W}"/>
<circle cx="160" cy="190" r="85" fill="{W}" stroke="{PL}" stroke-width="16"/>
<circle cx="160" cy="190" r="58" fill="{C}"/><path d="M128 170 q32 -40 64 0" stroke="{R}" stroke-width="8" fill="none" stroke-linecap="round"/>
<circle cx="140" cy="205" r="8" fill="{M}" opacity=".6"/><circle cx="178" cy="212" r="6" fill="{R}" opacity=".5"/>
<rect x="222" y="252" width="34" height="110" rx="17" fill="{G}" transform="rotate(-45 239 307)"/>
<circle cx="268" cy="250" r="22" fill="{M}"/><path d="M258 250 l8 8 l14 -16" stroke="{W}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'''
lazo=f'''<circle cx="75" cy="100" r="10" fill="{G}" opacity=".7"/><circle cx="280" cy="120" r="7" fill="{W}"/>
<circle cx="175" cy="215" r="120" fill="{W}"/>
<path d="M150 160 C150 112 200 112 200 160 C200 205 165 250 128 318" stroke="{R}" stroke-width="24" fill="none" stroke-linecap="round"/>
<path d="M150 160 C150 205 185 250 222 318" stroke="{M}" stroke-width="24" fill="none" stroke-linecap="round"/>
<circle cx="255" cy="320" r="32" fill="{G}"/><path d="M241 320 l9 9 l17 -19" stroke="{W}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'''
tpl('blog-colposcopia','Nuevo en el blog','Colposcopía: qué es y cómo prepararse','Si le indicaron una colposcopía, no significa que tenga cáncer.',
 lst(['🔍 Qué es y por qué se la indican','📅 Cómo prepararse 48 horas antes','💛 Qué esperar el día del examen'],1,30),True,80,860,ill=lupa)
tpl('blog-bulto-mama','Nuevo en el blog','¿Un bulto en la mama?','La mayoría no son cáncer, pero todos se revisan.',
 lst(['🚩 Señales para consultar pronto','🔬 Qué examen le toca según su edad','💛 Qué esperar en la consulta'],1,30),True,88,860,ill=lazo)
import pathlib
for k in ('blog-colposcopia','blog-bulto-mama'): pathlib.Path(k+'.html').write_text(P[k])
