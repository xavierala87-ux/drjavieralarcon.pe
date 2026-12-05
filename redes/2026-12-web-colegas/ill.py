R='#ec5398';M='#c33f91';G='#e2a548';PL='#4a1d3f';C='#fff3e6';W='#fff'
def wrap(svg,l=650,t=280,w=360,h=470):
    return f'<div style="position:absolute;left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{w//2}px {w//2}px 36px 36px;overflow:hidden;box-shadow:0 24px 50px rgba(120,40,60,.22);border:10px solid #fff;background:linear-gradient(160deg,#ffe9dc,#f8c9c9)"><svg viewBox="0 0 340 450" width="100%" height="100%">{svg}</svg></div>'
phone=f'''<circle cx="70" cy="90" r="10" fill="{G}" opacity=".7"/><circle cx="280" cy="120" r="7" fill="{W}"/>
<rect x="95" y="80" width="150" height="290" rx="26" fill="{PL}"/><rect x="105" y="98" width="130" height="254" rx="16" fill="{W}"/>
<rect x="120" y="118" width="100" height="14" rx="7" fill="{R}"/>
''' + ''.join(f'<rect x="120" y="{150+i*48}" width="26" height="26" rx="7" fill="{C}" stroke="{M}" stroke-width="3"/><path d="M125 {163+i*48} l7 7 l12 -14" stroke="{R}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="156" y="{156+i*48}" width="{64-(i%2)*14}" height="12" rx="6" fill="#e9d5de"/>' for i in range(4)) + f'''
<circle cx="250" cy="330" r="38" fill="{G}"/><path d="M250 308 v24 l14 10" stroke="{W}" stroke-width="7" fill="none" stroke-linecap="round"/>'''
doc=f'''<rect x="80" y="90" width="170" height="230" rx="18" fill="{W}" transform="rotate(-6 165 205)"/>
<rect x="100" y="80" width="170" height="230" rx="18" fill="{W}" stroke="#f0d9e2" stroke-width="3"/>
<rect x="120" y="105" width="70" height="30" rx="8" fill="{R}"/><text x="155" y="127" font-family="Nunito" font-weight="800" font-size="20" fill="{W}" text-anchor="middle">PDF</text>
''' + ''.join(f'<rect x="120" y="{155+i*26}" width="{130-(i%3)*22}" height="11" rx="5" fill="#e9d5de"/>' for i in range(5)) + f'''
<circle cx="250" cy="320" r="40" fill="{M}"/><path d="M250 300 v34 M236 322 l14 14 l14 -14" stroke="{W}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M78 345 q12 -18 24 0 q12 18 24 0" stroke="{G}" stroke-width="5" fill="none" stroke-linecap="round"/>'''
cal=f'''<rect x="70" y="110" width="200" height="190" rx="22" fill="{W}"/><rect x="70" y="110" width="200" height="50" rx="22" fill="{R}"/><rect x="70" y="140" width="200" height="20" fill="{R}"/>
<rect x="110" y="95" width="12" height="34" rx="6" fill="{PL}"/><rect x="218" y="95" width="12" height="34" rx="6" fill="{PL}"/>
''' + ''.join(f'<rect x="{92+(i%4)*42}" y="{178+(i//4)*36}" width="28" height="22" rx="6" fill="{"#f6e3ea" if i!=6 else G}"/>' for i in range(12)) + f'''
<path d="M245 330 c-30 -22 -48 -38 -48 -58 a22 22 0 0 1 48 -6 a22 22 0 0 1 48 6 c0 20 -18 36 -48 58z" fill="{M}" transform="translate(-10 40) scale(.9)"/>
<path d="M70 360 q40 40 80 0" stroke="{PL}" stroke-width="6" fill="none"/><circle cx="150" cy="360" r="12" fill="{PL}"/>'''
cap=f'''<circle cx="170" cy="300" r="72" fill="{G}"/><circle cx="170" cy="300" r="52" fill="#f3c46f"/><path d="M170 272 l9 18 20 3 -14 14 3 20 -18 -9 -18 9 3 -20 -14 -14 20 -3z" fill="{W}"/>
<path d="M135 235 l-22 -50 h30 l27 40z" fill="{R}"/><path d="M205 235 l22 -50 h-30 l-27 40z" fill="{M}"/>
<path d="M60 130 l110 -45 l110 45 l-110 45z" fill="{PL}"/><path d="M110 152 v40 q60 30 120 0 v-40 l-60 24z" fill="{PL}"/>
<path d="M270 134 v55" stroke="{G}" stroke-width="5"/><circle cx="270" cy="194" r="9" fill="{G}"/>'''
