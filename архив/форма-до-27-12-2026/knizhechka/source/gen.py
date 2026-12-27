s=open('shell.html').read()
a=s.index('<div style="width: 397px');b=s.index('</x-dc>')
def page(n,title,body):open('project/Main.dc.html' if n==1 else f'project/p{n}.dc.html','w').write(s[:a].replace('<title>Обложка</title>',f'<title>{title}</title>')+body+s[b:])
U={'press':'54219e87fafd26ae77c8b4238dad22f6','phone':'7d1a5f5110b2861a54b520274e1aa8f6','draw':'2cb8821f0174fff52acbe38ff0e7ea30','swap':'818218470b23f2dc3c1321662cb6641e','charge':'59b9bfcf7cea32fa293a87adbd1925cf'}

import random,math
U['box']='6f9afba2a30876b2076e2d072668aa3e';QR='31fdec4ca3c169326abba9b9507d4181';FACE='4bf775b1b6d73be5bd14ad4f42b832fb'
Y,K,P,C='#ffc31c','#17150f','#fffdf8','#1fb4c4'
def R(bg,c=K,x=''):return f'position: relative; width: 397px; height: 559px; box-sizing: border-box; overflow: hidden; background: {bg}; color: {c}; font-family: Geologica, sans-serif; display: flex; flex-direction: column{x}'
def ear(c,w=30):return f'<svg aria-hidden="true" width="{w}" height="{w*.56:.0f}" viewBox="-5.6 -3.6 11.2 6.6" style="flex: none" fill="none" stroke="{c}" stroke-width=".75" stroke-linecap="round" stroke-linejoin="round"><path d="M-5 2.5A5 5.6 0 0 1 5 2.500ZM0 -3V-.4M-4.8 2.200C-4.200 -1.200 4.200 -1.200 4.800 2.200"></path><circle cx="-1.700" cy="1.300" r=".55"></circle><circle cx="1.700" cy="1.300" r=".55"></circle></svg>'
def candy(c,hole,w=30):
    t=''.join(f'<rect x="-10" y="-60" width="20" height="26" rx="5" transform="rotate({a})"></rect>' for a in range(0,360,45))
    return f'<svg aria-hidden="true" width="{w}" height="{w*.68:.0f}" viewBox="-94 -64 188 128" style="flex: none" fill="{c}"><path d="M-46 0-86-26q-6-4-6 4v44q0 8 6 4zM46 0 86-26q6-4 6 4v44q0 8-6 4z"></path>{t}<circle r="45"></circle><circle r="17" fill="{hole}"></circle></svg>'
# низ страницы: знак вещи у корешка, номер страницы у края
def foot(n,bg,c=K):
    a=f'<div style="display: flex; align-items: center; gap: 8px">{ear(c,26)}<span style="font-size: 13px; font-weight: 350; letter-spacing: -0.01em">okey-dokey</span></div>'
    b=f'<div style="display: flex; align-items: center; gap: 12px">{candy(c,bg,25) if n%2 else ""}<span style="font-size: 13px; font-weight: 600">{n}</span>{"" if n%2 else candy(c,bg,25)}</div>'
    return f'<div style="height: 42px; flex: none; margin-top: auto; padding: 0 26px 6px; display: flex; align-items: center; justify-content: space-between">{a+b if n%2 else b+a}</div>'
# пятно с номером главы на внешнем краю: закрытая книжка показывает ряд пятен
def tab(n,k,bg=K,c=Y):
    side='right' if n%2 else 'left';y=46+(k-1)*50
    return f'<div style="position: absolute; {side}: -29px; top: {y}px; width: 62px; height: 62px; border-radius: 50%; background: {bg}; color: {c}; display: flex; align-items: center; justify-content: {"flex-start" if n%2 else "flex-end"}; padding: 0 11px; box-sizing: border-box; font-size: 19px; font-weight: 600">{k}</div>\n'
H=lambda t,z=28:f'<h1 style="margin: 0; font-size: {z}px; line-height: 1.06; font-weight: 600; letter-spacing: -0.04em; text-wrap: balance">{t}</h1>'
T=lambda t,z=16:f'<p style="margin: 0; font-size: {z}px; line-height: 1.38; font-weight: 350; text-wrap: pretty">{t}</p>'
def pic(n,k,title,key,alt,over,h,t,extra=''):
    page(n,title,f"""<div style="{R(P)}">
<div style="position: relative; width: 397px; height: 365px; flex: none; overflow: hidden">
<img src="/_blob/{U[key]}" alt="{alt}" style="width: 397px; height: 397px; margin-top: -16px; display: block; object-fit: cover">
{over}</div>
{tab(n,k) if k else ''}<div style="flex: 1; padding: 0 26px; display: flex; align-items: center; gap: 18px">
<div style="flex: 1; display: flex; flex-direction: column; gap: 7px">
{H(h)}
{T(t)}
</div>{extra}
</div>
{foot(n,P)}
</div>
""")
glow=lambda x,y,d,c,g:f'<div aria-hidden="true" style="position: absolute; left: {x*3.97:.1f}px; top: {y*3.97-16:.1f}px; width: {d}px; height: {d}px; margin: -{d/2}px 0 0 -{d/2}px; border-radius: 50%; background: {c}; box-shadow: 0 0 {g}px {g*.45:.0f}px {c}"></div>\n'
arrow='<svg aria-hidden="true" width="150" height="150" viewBox="0 0 150 150" style="position: absolute; left: 22px; top: 8px" fill="none" stroke="#fffdf8" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"><path d="M12 12 128 128M128 76v52H76"></path></svg>\n'
hi=s[s.index('<svg role="img"'):s.index('</svg></h1>')+6]

def spots(l,c=K):return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" transform="rotate({r} {x} {y})" fill="{c}"></ellipse>' for x,y,a,b,r in l)
SPF=[(198,186,64,58,0),(62,196,30,40,14),(348,226,40,52,-16),(112,292,17,16,0),(262,300,26,24,0),(300,112,15,14,0),(30,330,24,36,8),(392,352,24,34,0)]
page(1,'Обложка',f"""<div style="{R(Y)}">
<svg aria-hidden="true" width="397" height="559" viewBox="0 0 397 559" style="position: absolute; left: 0; top: 0"><path d="M198 78V420" stroke="{K}" stroke-width="3"></path>{spots(SPF)}<path d="M0 559V470C52 372 345 372 397 470V559Z" fill="{K}"></path><ellipse cx="124" cy="470" rx="22" ry="27" fill="#4fe3ea"></ellipse><ellipse cx="273" cy="470" rx="22" ry="27" fill="#4fe3ea"></ellipse><circle cx="352" cy="404" r="15" fill="{K}"></circle><circle cx="352" cy="404" r="10.500" fill="#fff1cf"></circle></svg>
<div style="position: relative; height: 78px; padding: 0 26px; display: flex; align-items: center; justify-content: space-between"><h1 style="margin: 0; font-size: 30px; line-height: 1; font-weight: 600; letter-spacing: -0.045em">okey-dokey</h1><span style="font-size: 16px; line-height: 1.15; font-weight: 350; text-align: right">Книжечка<br>Коровки</span></div>
<div style="position: relative; margin-top: auto; height: 44px; padding: 0 26px 8px; display: flex; align-items: center; justify-content: center; gap: 9px; color: {P}">{candy(P,K,30)}<span style="font-size: 14px; font-weight: 600; letter-spacing: -0.02em">Candy Engine</span></div>
</div>
""")
page(3,'Привет',f"""<div style="{R(P)}">
<div style="height: 50px; padding: 6px 26px 0; display: flex; align-items: center; justify-content: space-between"><div style="display: flex; align-items: center; gap: 9px">{ear(K,34)}<span style="font-size: 17px; font-weight: 350; letter-spacing: -0.01em">okey-dokey</span></div><span style="font-size: 15px; font-weight: 600">Коровка</span></div>
<div style="height: 112px; display: flex; align-items: center; justify-content: center"><h1 style="margin: 0; line-height: 0">{hi}</h1></div>
<div style="position: relative; width: 397px; height: 397px"><img src="/_blob/{FACE}" alt="Коровка смотрит на тебя" style="width: 397px; height: 397px; display: block; object-fit: cover">
<div style="display: none"><div style="display: flex; align-items: center; gap: 9px">{candy(K,'#e9b01c',34)}<span style="font-size: 15px; font-weight: 600; letter-spacing: -0.02em">Candy Engine</span></div></div></div>
</div>
""")
# форзац
random.seed(8);sp=[];tries=0
while len(sp)<34 and tries<6000:
    tries+=1;r=random.choice([11,14,19,27,38,52]);x,y=random.uniform(-20,417),random.uniform(-20,580)
    if all(math.hypot(x-a,y-b)>r+q+13 for a,b,q in sp):sp.append((x,y,r))
dots=''.join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r}" ry="{r*.94:.1f}" fill="{K}"></ellipse>' for x,y,r in sp)
line=lambda t:f'<div style="display: flex; align-items: flex-end; gap: 10px; height: 45px"><span style="font-size: 17px; font-weight: 350; white-space: nowrap">{t}</span><span style="flex: 1; border-bottom: 1.5px solid {K}; margin-bottom: 5px"></span></div>'
page(2,'Форзац',f"""<div style="{R(Y)}">
<svg aria-hidden="true" width="397" height="559" viewBox="0 0 397 559" style="position: absolute; left: 0; top: 0">{dots}</svg>
<div style="position: relative; margin: auto 34px; background: {P}; border-radius: 30px; padding: 28px 28px 30px; display: flex; flex-direction: column; gap: 4px">
{H('Мой паспорт')}
{line('Меня зовут')}
{line('Мой человек')}
{line('Мы встретились')}
<div style="display: flex; align-items: center; justify-content: space-between; margin-top: 22px"><span style="font-size: 15px; font-weight: 350">[серийный номер]</span>{candy(K,P,36)}</div>
</div>
</div>
""")
G=[(1,'Включить меня',6),(2,'Открыть приложение',7),(3,'Рисовать',8),(4,'Сменить цвет',9),(5,'Понять родинку',10),(6,'Накормить меня',11),(7,'Не навредить',12)]
page(4,'Содержание',f"""<div style="{R(Y)}">
<div style="padding: 36px 26px 0; display: flex; flex-direction: column; gap: 22px">
{H('Содержание',38)}
<div style="display: flex; flex-direction: column; gap: 7px">
"""+'\n'.join(f'<div style="display: flex; align-items: center; gap: 14px"><span style="flex: none; width: 44px; height: 44px; border-radius: 50%; background: {K}; color: {Y}; display: flex; align-items: center; justify-content: center; font-size: 19px; font-weight: 600">{k}</span><span style="flex: 1; font-size: 18px; line-height: 1.15; font-weight: 350">{t}</span><span style="font-size: 18px; font-weight: 600">{p}</span></div>' for k,t,p in G)+f"""
</div>
</div>
{foot(4,Y)}
</div>
""")
pic(5,0,'В коробке','box','Коробка с Коровкой, маркер, кабель и книжечка','','В&nbsp;коробке','Я, маркер, кабель USB-C и&nbsp;эта книжечка. Блок возьми от&nbsp;телефона.')
pic(6,1,'Включить','press','Светящаяся кнопка на жёлтом крыле, на неё показывает стрелка',glow(50,50,58,'#fff1cf',26)+arrow,'Нажми на&nbsp;родинку','Осталась утопленной: я&nbsp;проснулась. Нажми ещё раз, и&nbsp;я&nbsp;усну.')
pic(7,2,'Приложение','phone','Коровка и телефон, на экране нарисована рыба','','Открой приложение','Нарисуй пальцем и&nbsp;нажми на&nbsp;стрелку.',f'\n<img src="/_blob/{QR}" alt="QR-код на приложение" style="width: 112px; height: 112px; display: block; margin-right: -8px">')
pic(8,3,'Рисую','draw','Коровка дорисовывает рыбу на листе бумаги','','Рисую!','Дай мне ровный лист подальше от&nbsp;края стола. Края я&nbsp;не&nbsp;вижу.')
pic(9,4,'Другой цвет','swap','Красный маркер вставляют в Коровку, рядом лежат синий и зелёный',glow(58,49.3,15,'#ff3b24',12),'Мигаю красным? Дай&nbsp;красный','Поменял маркер, нажми «Дальше» в&nbsp;приложении.')
pic(11,6,'Обед','charge','Кабель вставлен в Коровку сзади','','Мой обед','USB-C сзади, ровно посередине. Ем&nbsp;и&nbsp;выключенной.')
def ic(c,k):
    x='<circle cx="26" cy="26" r="25" fill="#17150f"></circle>'
    if k=='br':x+=''.join(f'<circle cx="26" cy="26" r="{r}" fill="{c}" fill-opacity="{o}"></circle>' for r,o in((21,.22),(16.5,.38),(12,1)))
    else:x+=f'<circle cx="26" cy="26" r="{12 if k=="on" else 8.5}" fill="{c}"></circle>'
    if k=='bl':
        import math
        x+=''.join(f'<path d="M{26+13*math.cos(t):.1f} {26+13*math.sin(t):.1f}L{26+19*math.cos(t):.1f} {26+19*math.sin(t):.1f}" stroke="{c}" stroke-width="3.4" stroke-linecap="round"></path>' for t in [i*math.pi/4 for i in range(8)])
    return f'<svg aria-hidden="true" width="44" height="44" viewBox="0 0 52 52" style="flex: none">{x}</svg>'
L=[('#ffe3b0','on','Готова'),('#ffffff','br','Рисую'),('#ff5a45','bl','Дай маркер этого цвета'),('#25d3f5','bl','Ищу телефон'),('#ff8a1f','on','Пора зарядить'),('#ff8a1f','br','Заряжаюсь'),('#4fd964','on','Полная')]

page(10,'Что говорит родинка',f"""<div style="{R(Y)}">
{tab(10,5)}<div style="padding: 32px 26px 0 40px; display: flex; flex-direction: column; gap: 16px">
{H('Что&nbsp;говорит&nbsp;родинка',31)}
<div style="display: flex; flex-direction: column; gap: 6px">
"""+'\n'.join(f'<div style="display: flex; align-items: center; gap: 14px">{ic(c,k)}<p style="margin: 0; font-size: 18px; line-height: 1.2; font-weight: 350">{t}</p></div>' for c,k,t in L)+f"""
</div>
<p style="margin: 2px 0 0; font-size: 16px; line-height: 1.32; font-weight: 600">Дышу, значит занята. Мигаю, значит мне что-то нужно.</p>
</div>
{foot(10,Y)}
</div>
""")
W=['Во&nbsp;мне мелкие детали. Детям до&nbsp;трёх лет меня не&nbsp;давай.','Заряжай на&nbsp;виду, не&nbsp;на&nbsp;кровати и&nbsp;не&nbsp;ночью.','Аккумулятор меняет взрослый. Плюс к&nbsp;плюсу.','Стала горячей, пахнет или&nbsp;вздулась? Выключи, отсоедини кабель и&nbsp;больше не&nbsp;заряжай.','Воду не&nbsp;люблю.']
page(12,'Важно',f"""<div style="{R(P)}">
{tab(12,7)}<div style="padding: 32px 26px 0 40px; display: flex; flex-direction: column; gap: 20px">
{H('Важно',34)}
<div style="display: flex; flex-direction: column; gap: 13px; padding-right: 0">
"""+'\n'.join(f'<p style="margin: 0; font-size: 17px; line-height: 1.34; font-weight: 350'+('' if i==4 else f'; padding-bottom: 13px; border-bottom: 1px solid {K}')+f'">{t}</p>' for i,t in enumerate(W))+f"""
</div>
</div>
{foot(12,P)}
</div>
""")
row=lambda a,b:f'<div style="display: flex; gap: 14px; font-size: 14px; line-height: 1.35"><span style="width: 92px; flex: none; color: #b9b4a6; font-weight: 350">{a}</span><span style="font-weight: 350">{b}</span></div>'
page(13,'О книжечке',f"""<div style="{R(K,P)}; padding: 40px 30px 32px; justify-content: space-between">
<div style="display: flex; flex-direction: column; gap: 18px">{candy(C,K,120)}
<p style="margin: 0; font-size: 36px; line-height: 1.02; font-weight: 600; letter-spacing: -0.045em">Candy Engine</p>
<p style="margin: 0; font-size: 18px; line-height: 1.36; font-weight: 350">Мягкая поверхность.<br>Сильный движок.</p></div>
<div style="display: flex; flex-direction: column; gap: 7px">
{row('Вещь','Okey-Dokey, Коровка')}
{row('Книжечка','Версия 0.3, декабрь 2026')}
{row('Сделано','Candy Engine, Караганда')}
{row('Чертежи','Открыты, github.com/zephyr-m')}
{row('Вопросы','hello@saltic.dev')}
<div style="margin-top: 16px; display: flex; align-items: center; gap: 9px">{ear(P,34)}<span style="font-size: 17px; font-weight: 350">okey-dokey.saltic.dev</span></div>
</div>
</div>
""")

page(14,'Первый рисунок',f"""<div style="{R(P)}">
<div style="padding: 32px 26px 0; display: flex; flex-direction: column; gap: 8px">
{H('Мой первый рисунок',34)}
{T('Вклей его сюда.')}
</div>
<div style="margin: 20px 26px 0; height: 356px; border: 2px dashed {K}; border-radius: 22px"></div>
{foot(14,P)}
</div>
""")
random.seed(21);sp=[];tries=0
while len(sp)<40 and tries<6000:
    tries+=1;r=random.choice([11,14,19,27,38,52]);x,y=random.uniform(-20,417),random.uniform(-20,580)
    if all(math.hypot(x-a,y-b)>r+q+13 for a,b,q in sp):sp.append((x,y,r))
dots2=''.join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r}" ry="{r*.94:.1f}" fill="{K}"></ellipse>' for x,y,r in sp)
page(15,'Форзац',f"""<div style="{R(Y)}">
<svg role="img" aria-label="Чёрные пятна на жёлтом" width="397" height="559" viewBox="0 0 397 559" style="display: block">{dots2}</svg>
</div>
""")
SPB=[(120,150,52,48,0),(330,236,36,46,14),(46,300,26,34,-8),(214,322,20,19,0),(292,96,17,16,0),(5,196,24,36,0)]
page(16,'Задняя обложка',f"""<div style="{R(Y)}">
<svg aria-hidden="true" width="397" height="559" viewBox="0 0 397 559" style="position: absolute; left: 0; top: 0">{spots(SPB)}</svg>
<div style="position: relative; margin-top: auto; padding: 0 26px 26px; display: flex; align-items: flex-end; justify-content: space-between"><div style="display: flex; flex-direction: column; gap: 10px">{candy(K,Y,58)}<span style="font-size: 20px; font-weight: 600; letter-spacing: -0.03em">Candy Engine</span><span style="font-size: 14px; font-weight: 350">okey-dokey.saltic.dev</span></div><img src="/_blob/{QR}" alt="QR-код на сайт и приложение" style="width: 104px; height: 104px; display: block"></div>
</div>
""")
import json
N=['Обложка','Форзац','Привет','Содержание','В коробке','Включить','Приложение','Рисую','Другой цвет','Что говорит родинка','Обед','Важно','О книжечке','Первый рисунок','Форзац','Задняя обложка'];cj=json.load(open('canvas0.json'))
cj['boards']={('Main' if i==0 else f'p{i+1}')+'.dc.html':dict(x=i%4*477,y=i//4*679,w=397,h=559,title=f'{i+1}. {t}') for i,t in enumerate(N)};cj['order']=list(cj['boards']);json.dump(cj,open('project/canvas.json','w'),ensure_ascii=False)
