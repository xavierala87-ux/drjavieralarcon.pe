exec(open('gen2.py').read())
estrellas=f'''<circle cx="70" cy="95" r="10" fill="{G}" opacity=".7"/><circle cx="285" cy="125" r="7" fill="{W}"/>
<rect x="60" y="120" width="230" height="150" rx="26" fill="{W}"/>
''' + ''.join(f'<path d="M{95+i*40} 165 l7 14 15 2 -11 11 3 15 -14 -7 -14 7 3 -15 -11 -11 15 -2z" fill="{G}"/>' for i in range(5)) + f'''
<rect x="85" y="210" width="180" height="12" rx="6" fill="#e9d5de"/><rect x="85" y="232" width="120" height="12" rx="6" fill="#e9d5de"/>
<path d="M120 270 l-10 34 34 -34z" fill="{W}"/>
<path d="M245 330 c-30 -22 -48 -38 -48 -58 a22 22 0 0 1 48 -6 a22 22 0 0 1 48 6 c0 20 -18 36 -48 58z" fill="{M}" transform="translate(-5 30) scale(.85)"/>'''
tpl('resena-google','Su opinión ayuda','¿Cómo fue su experiencia en la consulta?','Unas líneas suyas ayudan a otras mujeres a decidirse a cuidarse.',
 lst(['⭐ Toma 1 minuto, desde su celular','💬 Cuente cómo se sintió con la atención','🔒 No hace falta contar su diagnóstico ni su tratamiento'],1,28),True,72,860,ill=estrellas)
import pathlib;pathlib.Path('resena-google.html').write_text(P['resena-google'])
