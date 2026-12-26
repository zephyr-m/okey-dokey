s=open('project/Main.dc.html').read()
a=s.index('<div style="width: 397px');b=s.index('</x-dc>')
def page(n,title,body):open(f'project/p{n}.dc.html','w').write(s[:a].replace('<title>Обложка</title>',f'<title>{title}</title>')+body+s[b:])
U={'press':'54219e87fafd26ae77c8b4238dad22f6','phone':'7d1a5f5110b2861a54b520274e1aa8f6','draw':'2cb8821f0174fff52acbe38ff0e7ea30','swap':'818218470b23f2dc3c1321662cb6641e','charge':'59b9bfcf7cea32fa293a87adbd1925cf'}
R='width: 397px; height: 559px; box-sizing: border-box; overflow: hidden; color: #17150f; font-family: Geologica, sans-serif; display: flex; flex-direction: column'
def pic(n,title,k,alt,over,h,t,extra=''):
    page(n,title,f'''<div style="{R}; background: #fffdf8">
<div style="position: relative; width: 397px; height: 397px">
<img src="/_blob/{U[k]}" alt="{alt}" style="width: 397px; height: 397px; display: block; object-fit: cover">
{over}</div>
<div style="height: 162px; box-sizing: border-box; padding: 0 26px; display: flex; align-items: center; gap: 18px">
<div style="flex: 1; display: flex; flex-direction: column; gap: 7px">
<h1 style="margin: 0; font-size: 28px; line-height: 1.08; font-weight: 600; letter-spacing: -0.04em; text-wrap: balance">{h}</h1>
<p style="margin: 0; font-size: 16px; line-height: 1.38; font-weight: 350; text-wrap: pretty">{t}</p>
</div>{extra}
</div>
</div>
''')
glow=lambda x,y,d,c,g:f'<div aria-hidden="true" style="position: absolute; left: {x}%; top: {y}%; width: {d}px; height: {d}px; margin: -{d/2}px 0 0 -{d/2}px; border-radius: 50%; background: {c}; box-shadow: 0 0 {g}px {g*.45:.0f}px {c}"></div>\n'
arrow='<svg aria-hidden="true" width="150" height="150" viewBox="0 0 150 150" style="position: absolute; left: 22px; top: 24px" fill="none" stroke="#fffdf8" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"><path d="M12 12 128 128M128 76v52H76"></path></svg>\n'
pic(2,'Разбуди','press','Светящаяся кнопка на жёлтом крыле, на неё показывает стрелка',glow(50,50,58,'#fff1cf',26)+arrow,'Нажми на&nbsp;родинку','Осталась утопленной: я&nbsp;проснулась. Нажми ещё раз, и&nbsp;я&nbsp;усну.')
pic(3,'Телефон','phone','Коровка и телефон, на экране нарисована рыба','','Открой приложение','Нарисуй пальцем и&nbsp;нажми на&nbsp;стрелку.','\n<img src="/_blob/387ac277cad614143573c9787db0e2a2" alt="QR-код на приложение" style="width: 116px; height: 116px; display: block; margin-right: -8px">')
pic(4,'Рисую','draw','Коровка дорисовывает рыбу на листе бумаги','','Рисую!','Дай мне ровный лист подальше от&nbsp;края стола. Края я&nbsp;не&nbsp;вижу.')
pic(5,'Другой цвет','swap','Красный маркер вставляют в Коровку, рядом лежат синий и зелёный',glow(58,49.3,15,'#ff3b24',12),'Мигаю красным? Дай&nbsp;красный','Поменял маркер, нажми «Дальше» в&nbsp;приложении.')
pic(7,'Обед','charge','Кабель вставлен в Коровку сзади','','Мой обед','USB-C сзади, ровно посередине. Ем&nbsp;и&nbsp;во&nbsp;сне.')
def ic(c,k):
    x='<circle cx="26" cy="26" r="25" fill="#17150f"></circle>'
    if k=='br':x+=''.join(f'<circle cx="26" cy="26" r="{r}" fill="{c}" fill-opacity="{o}"></circle>' for r,o in((21,.22),(16.5,.38),(12,1)))
    else:x+=f'<circle cx="26" cy="26" r="{12 if k=="on" else 8.5}" fill="{c}"></circle>'
    if k=='bl':
        import math
        x+=''.join(f'<path d="M{26+13*math.cos(t):.1f} {26+13*math.sin(t):.1f}L{26+19*math.cos(t):.1f} {26+19*math.sin(t):.1f}" stroke="{c}" stroke-width="3.4" stroke-linecap="round"></path>' for t in [i*math.pi/4 for i in range(8)])
    return f'<svg aria-hidden="true" width="44" height="44" viewBox="0 0 52 52" style="flex: none">{x}</svg>'
L=[('#ffe3b0','on','Готова'),('#ffffff','br','Рисую'),('#ff5a45','bl','Дай маркер этого цвета'),('#25d3f5','bl','Ищу телефон'),('#ff8a1f','on','Пора зарядить'),('#ff8a1f','br','Заряжаюсь'),('#4fd964','on','Полная')]
page(6,'Что говорит родинка',f'''<div style="{R}; background: #ffc31c; padding: 32px 28px 26px; gap: 18px">
<h1 style="margin: 0; font-size: 34px; line-height: 1.02; font-weight: 600; letter-spacing: -0.045em">Что говорит родинка</h1>
<div style="display: flex; flex-direction: column; gap: 8px">
'''+'\n'.join(f'<div style="display: flex; align-items: center; gap: 14px">{ic(c,k)}<p style="margin: 0; font-size: 18px; line-height: 1.2; font-weight: 350">{t}</p></div>' for c,k,t in L)+'''
</div>
<p style="margin: auto 0 0; font-size: 16px; line-height: 1.35; font-weight: 600">Дышу, значит занята. Мигаю, значит мне что-то нужно.</p>
</div>
''')
W=['Во&nbsp;мне мелкие детали. Детям до&nbsp;трёх лет меня не&nbsp;давай.','Заряжай на&nbsp;виду, не&nbsp;на&nbsp;кровати и&nbsp;не&nbsp;ночью.','Аккумулятор меняет взрослый. Плюс к&nbsp;плюсу.','Стала горячей, пахнет или&nbsp;вздулась? Выключи, отсоедини кабель и&nbsp;больше не&nbsp;заряжай.','Воду не&nbsp;люблю.']
page(8,'Важно',f'''<div style="{R}; background: #fffdf8; padding: 32px 28px 26px; gap: 18px">
<h1 style="margin: 0; font-size: 34px; line-height: 1.02; font-weight: 600; letter-spacing: -0.045em">Важно</h1>
<div style="display: flex; flex-direction: column; gap: 14px">
'''+'\n'.join(f'<p style="margin: 0; font-size: 17px; line-height: 1.36; font-weight: 350; padding-bottom: 14px; border-bottom: 1px solid #17150f">{t}</p>' for t in W)+'''
</div>
<p style="margin: auto 0 0; font-size: 16px; line-height: 1.35; font-weight: 600">okey-dokey.saltic.dev</p>
</div>
''')
