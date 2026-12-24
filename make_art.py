from pathlib import Path
from html import escape
p=Path(__file__).parent/'assets'
p.mkdir(exist_ok=True)

# Bespoke graphic assets; intentionally not third-party images.

def save(name, txt): (p/name).write_text(txt,encoding='utf-8')

def wrap(body, bg1='#062b34',bg2='#155a62',view='0 0 700 520'):
 return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" role="img" aria-hidden="true"><defs><linearGradient id="bg" x1="0" x2="1" y2="1"><stop stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient><linearGradient id="glow" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#B8F5D3" stop-opacity=".95"/><stop offset="1" stop-color="#4CC6AB" stop-opacity=".05"/></linearGradient><linearGradient id="cell" x1="0" x2=".9" y2="1"><stop stop-color="#1B7C86"/><stop offset=".53" stop-color="#0B425F"/><stop offset="1" stop-color="#061E38"/></linearGradient><filter id="blur"><feGaussianBlur stdDeviation="28"/></filter></defs><rect width="100%" height="100%" fill="url(#bg)"/>{body}</svg>'''

# hero: solar panel array, electrodes and pale green laboratory-style highlights
cells=[]
for r in range(6):
 for c in range(7):
  x=80+c*82+r*16; y=135+r*59-c*3
  cells.append(f'<path d="M{x},{y} l70,-9 l23,47 l-73,8 z" fill="url(#cell)" stroke="#7AD9CE" stroke-opacity=".44" stroke-width="1.3"/>')
  for j in (1,2,3):
   cells.append(f'<line x1="{x+j*19}" y1="{y-j*2.25}" x2="{x+20+j*19}" y2="{y+46-j*2.25}" stroke="#B6FFEC" stroke-opacity=".26" stroke-width="1"/>')
hero='''<circle cx="580" cy="95" r="210" fill="#57D0B6" opacity=".10" filter="url(#blur)"/>
 <circle cx="565" cy="115" r="96" fill="none" stroke="#A8E1CE" stroke-opacity=".22"/>
 <circle cx="565" cy="115" r="147" fill="none" stroke="#A8E1CE" stroke-opacity=".12"/>
 <g stroke="#8EDBCB" opacity=".13">'''+''.join(f'<line x1="{i*60}" x2="{i*60}" y1="0" y2="520"/>' for i in range(13))+''.join(f'<line x1="0" x2="700" y1="{i*60}" y2="{i*60}"/>' for i in range(10))+'''</g>
 <g transform="translate(5 22)">'''+''.join(cells)+'''</g>
 <path d="M88 466 Q300 430 600 270" stroke="#BDFFCE" opacity=".65" stroke-width="2" fill="none"/>
 <circle cx="600" cy="270" r="5" fill="#EDFFB4"/><circle cx="88" cy="466" r="5" fill="#EDFFB4"/>
 <g fill="none" stroke="#D7FFDA" opacity=".45"><circle cx="120" cy="96" r="31"/><path d="M120 43 v20 M120 130 v20 M67 96 h20 M153 96 h20"/></g>'''
save('hero-solar.svg',wrap(hero, '#05282F','#0F4D56', '0 0 700 520'))

s='''<circle cx="514" cy="96" r="160" fill="#4FDDD0" opacity=".16" filter="url(#blur)"/>
 <g transform="translate(86 105) rotate(-10 255 145)"><rect width="510" height="310" rx="20" fill="#041C32" stroke="#6AD6D9" stroke-opacity=".65" stroke-width="4"/>'''
for r in range(5):
 for c in range(9):
  s+=f'<rect x="{18+c*54}" y="{19+r*56}" width="48" height="49" rx="2" fill="#{["185A86","206993","287DA4"][c%3]}" stroke="#AADDEB" stroke-opacity=".18"/>'
s+=''.join(f'<path d="M{x} 15 V298" stroke="#CFEFFF" stroke-opacity=".7" stroke-width="2"/>' for x in (155,310,462))
s+='</g><path d="M72 415 l60 -70" stroke="#BBF5C6" stroke-width="3" opacity=".6"/><circle cx="73" cy="414" r="7" fill="#B4F4C9"/>'
save('research-silicon.svg',wrap(s,'#123752','#267985'))

s='''<defs><linearGradient id="metal" x1="0" x2="1"><stop stop-color="#E7BF72"/><stop offset=".6" stop-color="#FFF2C8"/><stop offset="1" stop-color="#9B6B3C"/></linearGradient></defs>
 <circle cx="550" cy="130" r="165" fill="#F9D28C" opacity=".12" filter="url(#blur)"/>
 <g transform="translate(110 118) rotate(-9 240 150)"><rect x="0" y="0" width="510" height="310" rx="18" fill="#0D4553" stroke="#84C7CC" stroke-opacity=".6" stroke-width="3"/>'''
for x in range(24,520,35): s+=f'<rect x="{x}" y="18" width="9" height="273" rx="4" fill="url(#metal)" opacity=".96"/>'
s+='''<rect x="17" y="124" width="476" height="12" rx="4" fill="#ECCF95"/><rect x="17" y="194" width="476" height="12" rx="4" fill="#ECCF95"/></g>
 <path d="M135 76 H390 L411 116" fill="none" stroke="#F2E0AF" stroke-opacity=".8" stroke-width="3"/><circle cx="135" cy="76" r="7" fill="#FFE5A6"/>'''
save('research-metallisation.svg',wrap(s,'#2E3E44','#786346'))

import math
s='''<circle cx="360" cy="280" r="220" fill="#78A7FF" opacity=".1" filter="url(#blur)"/>'''
pts=[]
for i in range(27):
 a=i*2.39996; radius=36+math.sqrt(i)*40
 x=350+radius*math.cos(a); y=260+radius*.65*math.sin(a)
 pts.append((x,y))
for i,(x,y) in enumerate(pts):
 for j in range(i+1,len(pts)):
  xx,yy=pts[j]
  if (x-xx)**2+(y-yy)**2<135**2:
   s+=f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{xx:.1f}" y2="{yy:.1f}" stroke="#B7E9ED" stroke-opacity=".19"/>'
for i,(x,y) in enumerate(pts):
 s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4+(i%4)*1.5:.1f}" fill="{["#BFFFA8","#7DDBC7","#9AB4FA"][i%3]}"/>'
s+='''<circle cx="350" cy="260" r="48" fill="none" stroke="#D0FFDD" stroke-opacity=".6" stroke-width="2"/><circle cx="350" cy="260" r="21" fill="#CDF9C6" fill-opacity=".35"/>'''
save('research-materials.svg',wrap(s,'#223C62','#305E74'))

s='''<circle cx="520" cy="85" r="95" fill="#FFE9A8" opacity=".26" filter="url(#blur)"/>
 <g transform="translate(72 90) rotate(-8 270 175)"><rect width="535" height="333" rx="15" fill="#183A57" stroke="#C3E8E7" stroke-opacity=".5" stroke-width="4"/>
 <rect x="0" y="0" width="535" height="42" fill="#91DCE5" opacity=".63"/><rect x="0" y="45" width="535" height="24" fill="#D9E6A0" opacity=".82"/><rect x="0" y="72" width="535" height="18" fill="#6BBBC0" opacity=".85"/>
 <rect x="0" y="94" width="535" height="239" rx="0" fill="#1F5B83"/>'''
for i in range(12):
 x=20+i*45;s+=f'<path d="M{x} 107 V316" stroke="#A1D8ED" stroke-opacity=".25" stroke-width="3"/>'
s+='''</g><g stroke="#FFF2B3" stroke-width="4" stroke-linecap="round" opacity=".8"><path d="M435 30 l-35 75"/><path d="M515 5 l-35 92"/><path d="M591 49 l-40 80"/></g>'''
save('research-reliability.svg',wrap(s,'#214A56','#567E78'))

save('favicon.svg','''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#093B42"/><circle cx="45" cy="19" r="7" fill="#D6EA7B"/><path d="M13 48 V16 h8 l19 21 V16 h8 v32 h-8 L21 27 v21z" fill="#F4F6EF"/></svg>''')
print('wrote assets')
