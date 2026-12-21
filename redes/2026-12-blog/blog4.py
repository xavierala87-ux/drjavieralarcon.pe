exec(open('gen2.py').read())
arbol=f'''<circle cx="70" cy="95" r="10" fill="{G}" opacity=".7"/><circle cx="285" cy="125" r="7" fill="{W}"/>
<circle cx="170" cy="225" r="125" fill="{W}"/>
<path d="M120 150 H220 M170 150 V205 M110 205 H230 M110 205 V245 M230 205 V245 M170 205 V245" stroke="{PL}" stroke-width="6" fill="none" stroke-linecap="round"/>
<circle cx="120" cy="138" r="20" fill="{M}"/><rect x="200" y="118" width="40" height="40" rx="8" fill="{PL}"/>
<circle cx="110" cy="265" r="20" fill="{R}"/><circle cx="170" cy="265" r="20" fill="{M}" opacity=".55"/><rect x="210" y="245" width="40" height="40" rx="8" fill="{PL}" opacity=".55"/>
<path d="M120 128 c-6 -8 -16 -4 -12 6 c4 8 12 10 12 10 c0 0 8 -2 12 -10 c4 -10 -6 -14 -12 -6z" fill="{W}" transform="translate(0 6) scale(1)"/>
<circle cx="250" cy="330" r="34" fill="{G}"/><path d="M235 330 l10 10 l18 -20" stroke="{W}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'''
tpl('blog-brca','Nuevo en el blog','Cáncer de mama u ovario en la familia: ¿es hereditario?','La mayoría no lo es. Pero hay señales que conviene conocer.',
 lst(['🎀 Mama a los 50 años o antes, u ovario a cualquier edad','👨‍👩‍👧 Varios familiares del mismo lado, de mamá o de papá','💛 Un resultado positivo no es cáncer: permite adelantarse'],1,27),True,62,870,ill=arbol)
import pathlib;pathlib.Path('blog-brca.html').write_text(P['blog-brca'])
