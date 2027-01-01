exec(open('gen2.py').read())
tubo=f'''<circle cx="70" cy="95" r="10" fill="{G}" opacity=".7"/><circle cx="285" cy="125" r="7" fill="{W}"/>
<circle cx="170" cy="215" r="120" fill="{W}"/>
<rect x="118" y="105" width="44" height="190" rx="22" fill="{C}" stroke="{PL}" stroke-width="8"/>
<rect x="112" y="92" width="56" height="26" rx="8" fill="{R}"/>
<rect x="126" y="215" width="28" height="70" rx="14" fill="{M}" opacity=".55"/>
<rect x="190" y="140" width="62" height="78" rx="12" fill="{PL}"/><rect x="200" y="154" width="42" height="10" rx="5" fill="{W}"/>
<text x="221" y="200" font-family="Nunito" font-weight="800" font-size="26" fill="{G}" text-anchor="middle">VPH</text>
<circle cx="245" cy="300" r="36" fill="{G}"/><path d="M229 300 l10 10 l19 -21" stroke="{W}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'''
tpl('blog-papanicolaou','Nuevo en el blog','Papanicolaou o prueba de VPH: ¿cuál le toca?','Los dos previenen el cáncer de cuello uterino. Lo que cambia es su edad.',
 lst(['🌸 De 21 a 29 años: Papanicolaou cada 3 años','✅ De 30 a 65 años: prueba de VPH cada 5 años','📅 Mejor entre 10 y 20 días después de iniciada la regla'],1,28),True,70,860,ill=tubo)
import pathlib;pathlib.Path('blog-papanicolaou.html').write_text(P['blog-papanicolaou'])
