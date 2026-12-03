# Gera os slides do carrossel Novogen no estilo Lanila (1080x1350)
NAVY="#173349"; BLUE="#3a6aa8"; LBLUE="#9bb7d9"; CREAM="#f6efe0"; GOLD="#e9a23b"; BROWN="#a8552b"

def flower(cx,cy,s=1,rot=0):
    pet="".join(f'<ellipse cx="0" cy="-34" rx="17" ry="30" fill="{BLUE}" transform="rotate({a})"/>' for a in range(0,360,72))
    inner="".join(f'<ellipse cx="0" cy="-30" rx="7" ry="20" fill="{LBLUE}" transform="rotate({a})"/>' for a in range(0,360,72))
    return f'<g transform="translate({cx} {cy}) rotate({rot}) scale({s})">{pet}{inner}<circle r="11" fill="{CREAM}"/><circle r="5" fill="{GOLD}"/></g>'

def leaf(x,y,rot,s=1,c=BLUE):
    return f'<path d="M0 0 C 14 -22 14 -52 0 -78 C -14 -52 -14 -22 0 0Z" fill="{c}" transform="translate({x} {y}) rotate({rot}) scale({s})"/>'

def branch(x,y,rot,s=1):
    out=f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 Q 40 -90 10 -230" stroke="{BLUE}" stroke-width="5" fill="none"/>'
    for t,(lx,ly,r) in enumerate([(14,-40,50),(28,-90,60),(24,-140,-40),(8,-190,50),(2,-230,-10),(30,-70,-50),(18,-165,60)]):
        out+=leaf(lx,ly,r,.55+.04*t, BLUE if t%2==0 else LBLUE)
    return out+'</g>'

def corners():
    tl=(flower(60,70,1.5,10)+flower(200,-10,1.0,40)+flower(-5,215,.9,-20)+branch(150,150,60,1.1)+branch(40,260,15,.8))
    br=('<g transform="translate(1100 1370) rotate(180) scale(.85)">'+flower(60,70,1.5,10)+flower(200,-10,1.0,40)+flower(-5,215,.9,-20)+branch(150,150,60,1.1)+branch(40,260,15,.8)+'</g>')
    return tl+br

def hen_small(x,y,s=1,flip=1,col=BROWN):
    return f'''<g transform="translate({x} {y}) scale({s*flip} {s})">
<ellipse cx="0" cy="0" rx="34" ry="26" fill="{col}"/><path d="M-30 -6 Q -52 -26 -42 -44 Q -26 -22 -14 -14Z" fill="{col}"/>
<circle cx="30" cy="-24" r="13" fill="{col}"/><path d="M26 -36 q4 -12 10 0 q4 -10 8 2Z" fill="#c82828"/><path d="M42 -24 l12 5 l-12 4Z" fill="{GOLD}"/><circle cx="33" cy="-27" r="2.2" fill="{NAVY}"/>
<path d="M-6 -6 q18 -14 30 6 q-14 16 -30 -6Z" fill="#00000022"/><path d="M-6 26 v14 M8 26 v14" stroke="{GOLD}" stroke-width="4"/></g>'''

def house(x,y,s=1):
    win="".join(f'<rect x="{x0}" y="{y0}" width="9" height="16" rx="2" fill="{BLUE}"/>' for x0 in (10,30,50,70) for y0 in (10,50))
    return f'''<g transform="translate({x} {y}) scale({s})"><rect x="0" y="0" width="90" height="75" fill="#f3d27a" stroke="{NAVY}" stroke-width="2.5"/>
<path d="M-6 0 L45 -26 L96 0Z" fill="{BROWN}" stroke="{NAVY}" stroke-width="2.5"/>{win}<rect x="0" y="36" width="90" height="4" fill="{NAVY}"/></g>'''

def badge():
    return f'''<g transform="translate(540 190)">
<path d="M0 -150 C 100 -150 140 -40 140 40 C 140 120 80 160 0 160 C -80 160 -140 120 -140 40 C -140 -40 -100 -150 0 -150Z" fill="{CREAM}" stroke="{NAVY}" stroke-width="7"/>
<path d="M0 -140 C 92 -140 130 -38 130 40 C 130 112 74 150 0 150 C -74 150 -130 112 -130 40 C -130 -38 -92 -140 0 -140Z" fill="none" stroke="{LBLUE}" stroke-width="2"/>
<text x="0" y="-62" text-anchor="middle" font-family="Liberation Serif" font-weight="bold" font-size="40" fill="{NAVY}" letter-spacing="6">OVOS</text>
<text x="0" y="-12" text-anchor="middle" font-family="Liberation Serif" font-weight="bold" font-size="54" fill="{NAVY}" letter-spacing="2">LANILA</text>
</g>
<g transform="translate(540 190)"><path d="M-258 95 L258 95 L240 130 L258 165 L-258 165 L-240 130Z" fill="{NAVY}"/>
<text x="0" y="141" text-anchor="middle" font-family="Liberation Serif" font-weight="bold" font-size="22" fill="{CREAM}" letter-spacing="1">DIRETO DO NINHO PARA A SUA MESA</text></g>
{house(190,145,1.15)}{hen_small(845,205,1.0,1)}{hen_small(905,228,.8,1,"#c98a47")}'''

def icon(kind,cx,cy,r=46):
    g=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fbd9a0" stroke="{GOLD}" stroke-width="3"/><g transform="translate({cx} {cy})" stroke="{NAVY}" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round">'
    P={'egg':'<path d="M0 -26 C 16 -26 22 -4 22 8 C 22 22 12 28 0 28 C -12 28 -22 22 -22 8 C -22 -4 -16 -26 0 -26Z"/>',
       'drop':'<path d="M0 -28 C 14 -8 22 2 22 12 C 22 24 12 30 0 30 C -12 30 -22 24 -22 12 C -22 2 -14 -8 0 -28Z"/>',
       'grain':'<path d="M0 28 V-24"/><path d="M0 -4 q-16 -2 -18 -18 q16 0 18 18Z"/><path d="M0 -4 q16 -2 18 -18 q-16 0 -18 18Z"/><path d="M0 14 q-16 -2 -18 -18 q16 0 18 18Z"/><path d="M0 14 q16 -2 18 -18 q-16 0 -18 18Z"/>',
       'home':'<path d="M-26 4 L0 -22 L26 4"/><path d="M-18 -2 V24 H18 V-2"/><path d="M-6 24 V8 H6 V24"/>',
       'cal':'<rect x="-24" y="-20" width="48" height="44" rx="6"/><path d="M-24 -6 H24 M-12 -28 V-14 M12 -28 V-14"/><path d="M-10 8 l7 7 l13 -14"/>',
       'star':'<path d="M0 -28 L8 -9 L28 -7 L13 7 L18 27 L0 16 L-18 27 L-13 7 L-28 -7 L-8 -9Z"/>',
       'globe':'<circle r="25"/><path d="M-25 0 H25 M0 -25 C -16 -10 -16 10 0 25 M0 -25 C 16 -10 16 10 0 25"/>',
       'heart':'<path d="M0 24 C -34 0 -24 -26 -10 -22 C -4 -20 0 -14 0 -10 C 0 -14 4 -20 10 -22 C 24 -26 34 0 0 24Z"/>',
       'leaf':'<path d="M-22 20 C -22 -14 6 -26 26 -24 C 28 2 14 24 -22 20Z"/><path d="M-22 20 L10 -8"/>'}
    return g+P[kind]+'</g>'

def item_row(kind,title,txt,y):
    return f'''{icon(kind,170,y)}
<text x="250" y="{y-6}" font-family="Liberation Serif" font-style="italic" font-weight="bold" font-size="46" fill="{NAVY}">{title}</text>
<text x="250" y="{y+38}" font-family="Liberation Serif" font-style="italic" font-size="33" fill="#3d5266">{txt}</text>'''

def title(lines,y=470,size=84):
    out=""
    for i,l in enumerate(lines):
        out+=f'<text x="540" y="{y+i*size*1.05}" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-weight="bold" font-size="{size}" fill="{NAVY}">{l}</text>'
    return out

def divider(y):
    return f'<line x1="150" y1="{y}" x2="470" y2="{y}" stroke="{LBLUE}" stroke-width="2"/><line x1="610" y1="{y}" x2="930" y2="{y}" stroke="{LBLUE}" stroke-width="2"/><path d="M540 {y-10} l10 10 l-10 10 l-10 -10Z" fill="{GOLD}"/>'

def sub(t,y):
    return f'<text x="540" y="{y}" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="36" fill="#3d5266">{t}</text>'

def footer(t):
    return f'''<text x="500" y="1255" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="34" fill="{NAVY}">{t}</text>'''

def page(body,n,total=5):
    dots="".join(f'<circle cx="{540+(i-(total-1)/2)*26}" cy="1318" r="6" fill="{NAVY if i==n else LBLUE}"/>' for i in range(total))
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>*{{margin:0}}body{{width:1080px;height:1350px;overflow:hidden}}</style></head><body>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><radialGradient id="bg" cx="50%" cy="40%" r="80%"><stop offset="0" stop-color="#fbf6ea"/><stop offset="1" stop-color="{CREAM}"/></radialGradient></defs>
<rect width="1080" height="1350" fill="url(#bg)"/>{corners()}{badge()}{body}{dots}</svg></body></html>'''

# --- slides
s=[]
# 1 capa
big=f'''<g transform="translate(540 905)">
<ellipse cx="0" cy="200" rx="330" ry="36" fill="#00000012"/>
<path d="M-290 120 Q -270 215 0 215 Q 270 215 290 120Z" fill="#c99a5b" stroke="{NAVY}" stroke-width="4"/><path d="M-290 120 H 290" stroke="{NAVY}" stroke-width="4"/>
{''.join(f'<path d="M-290 {y} Q 0 {y+16} 290 {y}" stroke="#a87a3a" stroke-width="3" fill="none"/>' for y in (145,170,195))}
{''.join(f'<ellipse cx="{x}" cy="{y}" rx="38" ry="48" fill="{c}" stroke="{NAVY}" stroke-width="3"/>' for x,y,c in [(-200,92,"#e2b38a"),(-110,82,"#d19a6c"),(-20,90,"#e8c19a"),(70,80,"#d9a77a"),(160,92,"#e2b38a"),(235,96,"#cf9566")])}
<g transform="translate(-95 -90) scale(3.1)">{hen_small(0,0,1,1)}</g>
<g transform="translate(170 -20) scale(1.7)">{hen_small(0,0,1,-1,"#c98a47")}</g></g>'''
s.append(page(title(["Conheça as galinhas","dos Ovos Lanila"])+sub("Linhagem Novogen, cuidada todos os dias",630)+divider(668)+big+footer("Direto do ninho para a sua mesa."),0))
# 2 quem é
b2=item_row('globe',"Origem francesa","Uma linhagem de poedeiras desenvolvida na França.",740)+item_row('egg',"Pensada para a postura","Selecionada para produzir ovos de forma constante.",890)+item_row('star',"Ave resistente","Conhecida pela rusticidade e pelo bom desempenho.",1040)
s.append(page(title(["Quem é a Novogen?"])+sub("As galinhas que dão origem aos nossos ovos",555)+divider(600)+b2+footer("Mais cuidado, mais frescor, mais sabor."),1))
# 3 o que muda
b3=item_row('cal',"Ovos fresquinhos","Coletados todos os dias, direto do ninho.",760)+item_row('leaf',"Galinhas jovens","Lote novo, em plena fase de produção.",905)+item_row('heart',"Sabor de verdade","Do nosso aviário de família para a sua mesa.",1040)
s.append(page(title(["O que isso muda","para você?"])+sub("Mais qualidade em cada bandeja",630)+divider(668)+b3+footer("Produção com cuidado, sabor de verdade."),2))
# 4 cuidado
b4=item_row('grain',"Alimentação balanceada","Ração de qualidade para as nossas aves.",745)+item_row('drop',"Água limpa","Sempre à disposição, o dia inteiro.",865)+item_row('home',"Galpão arejado","Com ninhos confortáveis e cama limpa.",985)+item_row('cal',"Coleta diária","Para o ovo chegar fresquinho até você.",1105)
s.append(page(title(["O cuidado de","todos os dias"])+sub("Nada de segredo: é rotina e carinho",630)+divider(668)+b4.replace('y="1262"','y="1262"')+footer("Cuidado diário, produção com carinho."),3))
# 5 cta
cta=f'''<g transform="translate(540 860)"><rect x="-330" y="-60" width="660" height="120" rx="60" fill="{NAVY}"/>
<text x="0" y="-8" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-weight="bold" font-size="44" fill="{CREAM}">Entre em contato pelo direct</text>
<text x="0" y="38" text-anchor="middle" font-family="Liberation Serif" font-size="34" fill="{GOLD}" font-weight="bold">@lanila_sj</text></g>
{icon('egg',250,1030,50)}{icon('home',540,1030,50)}{icon('heart',830,1030,50)}
<text x="250" y="1125" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="30" fill="{NAVY}">Ovos frescos</text>
<text x="540" y="1125" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="30" fill="{NAVY}">Entrega na residência</text>
<text x="830" y="1125" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="30" fill="{NAVY}">Feito com carinho</text>'''
s.append(page(title(["Peça seus","Ovos Lanila"],y=480,size=96)+sub("Galinhas Novogen, ovos fresquinhos e muito cuidado.",625)+divider(667)+cta+footer("Direto do ninho para a sua mesa."),4))
for i,h in enumerate(s,1): open(f'slide{i}.html','w').write(h)
