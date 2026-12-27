import json,math,numpy as np
from shapely.geometry import Polygon,MultiPoint,box
from shapely import affinity
from shapely.ops import unary_union
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import plates as PP
D='/usr/share/fonts/truetype/dejavu/';pdfmetrics.registerFont(TTFont('D',D+'DejaVuSans.ttf'));pdfmetrics.registerFont(TTFont('DB',D+'DejaVuSans-Bold.ttf'))
J=json.load(open('mesh.json'));N=json.load(open('net.json'))['net'];mm=72/25.4;W,H=420,297
Y,K,CY='#f7b21a','#1b1b1d','#35d3ea';col=lambda i:CY if i in J['eye'] else K if J['col'][i] or i in J['spot'] else Y
c=canvas.Canvas('../kukolka-vykroyka.pdf',pagesize=(W*mm,H*mm));c.setTitle('Куколка: выкройка корпуса')
def path(ps):
    p=c.beginPath()
    for r in ps:
        p.moveTo(r[0][0]*mm,r[0][1]*mm)
        for x,y in r[1:]:p.lineTo(x*mm,y*mm)
        p.close()
    return p
def poly(ps,fill=None,st=None,w=.25,dash=None):
    c.saveState()
    if fill:c.setFillColor(HexColor(fill))
    if st:c.setStrokeColor(HexColor(st));c.setLineWidth(w*mm)
    if dash:c.setDash([d*mm for d in dash])
    c._fillMode=0;c.drawPath(path(ps),fill=int(bool(fill)),stroke=int(bool(st)));c.restoreState()
def line(a,b,st,w=.2,dash=None):
    c.saveState();c.setStrokeColor(HexColor(st));c.setLineWidth(w*mm)
    if dash:c.setDash([d*mm for d in dash])
    c.line(a[0]*mm,a[1]*mm,b[0]*mm,b[1]*mm);c.restoreState()
def text(x,y,s,sz=3,f='D',color='#1b1b1d',al='l'):
    c.setFillColor(HexColor(color));c.setFont(f,sz*mm);{'l':c.drawString,'c':c.drawCentredString,'r':c.drawRightString}[al](x*mm,y*mm,s)
pg=[0];TOT=[0]
def head(t,sub):
    pg[0]+=1;text(12,H-16,t,6,'DB');text(12,H-23,sub,3.2,color='#5d584e')
    line((W-112,12),(W-12,12),K,.3);[line((W-112+x,10.5),(W-112+x,13.5),K,.3) for x in(0,50,100)];text(W-62,14.5,'проверка масштаба: 100 мм',2.8,al='c');text(12,11,'Okey-Dokey, Куколка. Черновик выкройки, ещё не склеен. Лист %d, А3, печатать в масштабе 100 %%'%pg[0],2.8,color='#5d584e')
# --- оболочка
def T(p,m):a=math.radians(m[0]);x,y=p[0]*math.cos(a)-p[1]*math.sin(a),p[0]*math.sin(a)+p[1]*math.cos(a);return (x+m[1],y+m[2])
P=[]
order=sorted(range(len(N)),key=lambda n:-len(N[n]['faces']))
for k,n in enumerate(order):
    g=N[n];pts=[q for t in g['tabs'] for q in t[0]]+[q for i,ps in g['faces'] for e,_ in ps for q in e];best=min((lambda b:(b[2]-b[0])*(b[3]-b[1])+ (0 if b[2]-b[0]>=b[3]-b[1] else 1))(affinity.rotate(MultiPoint(pts),a,origin=(0,0)).bounds)+a*1e-6 for a in range(0,180,3))
    a=min(range(0,180,3),key=lambda a:(lambda b:(b[2]-b[0])*(b[3]-b[1]))(affinity.rotate(MultiPoint(pts),a,origin=(0,0)).bounds));b=affinity.rotate(MultiPoint(pts),a,origin=(0,0)).bounds
    P.append([k+1,g,a,b,b[2]-b[0],b[3]-b[1]])
def draw(num,g,m):
    for t,k in g['tabs']:
        q=[T(p,m) for p in t];poly([q],'#ffffff',K,.18)
    for i,ps in g['faces']:
        for e,h in ps:poly([[T(p,m) for p in r] for r in [e]+h],col(i),col(i),.08)
    U=unary_union([Polygon(e,h).buffer(.03) for i,ps in g['faces'] for e,h in ps]);
    for u in (U.geoms if hasattr(U,'geoms') else [U]):poly([[T(p,m) for p in r.coords] for r in [u.exterior]+list(u.interiors)],None,K,.2)
    dark={i for i,_ in g['faces'] if col(i)==K}
    for a,b in g['fold']:line(T(a,m),T(b,m),'#ffffff' if g['g']==2 else '#8a5a00',.22,(1.6,1))
    for s,p,i in g['lab']:
        x,y=T(p,m);text(x,y-.7,str(s),2,'D','#ffffff' if i in dark else '#1b1b1d','c')
    for t,k in g['tabs']:
        q=np.mean([T(p,m) for p in t[:-1]],axis=0);text(q[0],q[1]-.65,str(k) if k else 'дно',1.9 if k else 1.7,'D','#5d584e','c')
    big=max(g['faces'],key=lambda f:sum(Polygon(*r).area for r in f[1]) if f[0] not in J['spot'] and f[0] not in J['eye'] else 0);cc=max((Polygon(*r) for r in big[1]),key=lambda r:r.area).representative_point();x,y=T((cc.x,cc.y),m);text(x,y-1.4,'№%d'%num,4,'DB','#ffffff' if big[0] in dark else '#1b1b1d','c')
# укладка по полкам
P.sort(key=lambda p:-p[5]);pages=[];x=y=0;row=0;cur=[]
free=[]
for p in P:
    done=False
    for q in free:
        if q['x']+p[4]<=W-14 and p[5]<=q['h']+.01:q['pg'].append((p,q['x'],q['y']));q['x']+=p[4]+5;done=True;break
    if not done:
        pgx=next((g for g in pages if g['y']-p[5]>=20),None)
        if not pgx:pgx={'y':H-30,'it':[]};pages.append(pgx)
        free.append({'x':14+p[4]+5,'y':pgx['y']-p[5],'h':p[5],'pg':pgx['it']});pgx['it'].append((p,14,pgx['y']-p[5]));pgx['y']-=p[5]+5
for g in pages:
    head('Оболочка','Плотная бумага 200–300 г/м². Сплошная: резать. Пунктир: сгибать от себя, рисунком наружу. Одинаковые номера клеить друг к другу. Клапан «дно» загнуть под дно.')
    for p,x,y in g['it']:draw(p[0],p[1],(p[2],x-p[3][0],y-p[3][1]))
    c.showPage()
# --- пеналы
B=PP.TB;head('Втулка маркера: два пенала','Та же плотная бумага. Внутренний ходит в наружном, как спичечный коробок. Пунктир: сгибать от себя.')
def tube(x,y,w,h,t,slit=None,cc='#ffffff'):
    e=[(x,y),(x+4*w+w-2.5,y),(x+4*w+w-2.5,y+h),(x,y+h)]
    g=Polygon(e)
    if slit:g=g.difference(box(x+w+slit[0],y+slit[2],x+w+slit[1],y+h+1))
    poly([list(g.exterior.coords)],cc,K,.25)
    for i in range(1,5):line((x+i*w,y),(x+i*w,y+h),'#a39b8b',.22,(1.6,1))
    text(x+4*w+w/2-1.2,y+h/2,'клей',2.6,al='c',color='#5d584e');text(x,y+h+3,t,3.6,'DB')
o=B['out'];tube(20,180,o,39,'Наружный: вклеить в дно и в оболочку',(B['slit'][0]-B['y']+o/2,B['slit'][1]-B['y']+o/2,B['slit'][2]-9))
tube(120,180,B['inn'],42,'Внутренний: в нём сидит маркер 11 мм')
b=B['block'];z0=b[2]-12;xx=120+B['inn']+(b[0]-B['y']+B['inn']/2);poly([[(xx,180+z0),(xx+b[1]-b[0],180+z0),(xx+b[1]-b[0],180+z0+b[3]-b[2]),(xx,180+z0+b[3]-b[2])]],'#d9b98a',K,.2);
line((xx+4.5,180+z0+4),(200,180+z0+4),'#5d584e',.15);text(201,180+z0+3,'сюда приклеить кубик',3)
S=['Как это работает','1. Склей оба пенала. Внутренний должен скользить в наружном сам, без нажима.','2. На внутренний, на стенку со стороны моторов, приклей кубик: два слоя гофры 4 × 8 мм.','3. Вставь внутренний в наружный сверху, кубик проходит в прорезь.','4. Палец качалки сервы стоит под кубиком. Серва поднимает палец, маркер отрывается от листа примерно на 2,7 мм.','5. Вниз маркер опускается сам, своим весом.','6. Маркер болтается: оберни его полоской бумаги.']
for i,s in enumerate(S):text(20,160-i*7,s,4.4 if i==0 else 3.6,'DB' if i==0 else 'D')
c.showPage()
# --- гофра
head('Каркас из гофрокартона 3 мм','Каждый контур вырезать насквозь вместе с окнами. Шипы стенок входят в пазы дна и полки, всё на клей ПВА.')
def plate(n,g,x,y,cnt=1):
    a,b,_,_=g.bounds;M=lambda r:[(p[0]-a+x,p[1]-b+y) for p in r.coords];poly([M(r) for r in [g.exterior]+list(g.interiors)],'#ecd9bb',K,.3);p=g.buffer(-3);p=(max(p.geoms,key=lambda q:q.area) if hasattr(p,'geoms') else p).representative_point();return M
f=PP
def cap(x,y,s,t=''):text(x,y,s,3.8,'DB');text(x,y-4.5,t,2.8,color='#5d584e')
fb=f.floor.bounds;plate('',f.floor,16,252-(fb[3]-fb[1])-6);cap(16,263,'Дно ×1','маркер спереди, низ листа');X,Yy=16-fb[0],252-(fb[3]-fb[1])-6-fb[1]
for (px,py,s) in((22,-34.9,'выкл.'),(-37.8,-46.7,'пенал')):text(X+px,Yy+py,s,2.4,al='c')
import reportlab;c.saveState();c.setStrokeColor(HexColor('#5d584e'));c.setDash([2,2]);c.circle((X+4)*mm,(Yy-45)*mm,8*mm);c.restoreState();text(X+4,Yy-45.8,'опора',2.4,al='c')
c.saveState();c.setStrokeColor(HexColor('#5d584e'));c.setDash([2,2]);c.rect((X-16.8)*mm,(Yy-27.7)*mm,20.6*mm,77*mm);c.rect((X+4.3)*mm,(Yy+25.5)*mm,17.4*mm,25*mm);c.restoreState();text(X-6.5,Yy+10,'18650',3,al='c');text(X+13,Yy+37,'USB-C',2.8,al='c')
sb=f.shelf.bounds;plate('',f.shelf,150,248-(sb[3]-sb[1]));cap(150,256,'Полка ×1','сверху ESP32 и один драйвер, на двусторонний скотч')
wb=f.wall.bounds;plate('',f.wall,250,205);cap(250,256,'Стенка мотора ×2','вторую зеркально')
plate('',f.part,310,205);cap(310,256,'Перегородка ×1','на неё второй драйвер')
plate('',f.brk,362,205);cap(362,256,'Скоба сервы ×1','серва валом вниз')
for i in range(2):poly([[(255+i*20+8*math.cos(a),185+8*math.sin(a)) for a in np.arange(48)*math.pi/24]],'#ecd9bb',K,.3)
text(300,186,'Опора: два кружка друг на друга под дно,',3);text(300,181,'снизу мебельный гвоздик со шляпкой 3 мм высотой.',3)
for i in range(2):poly([[(247+i*8,160),(251+i*8,160),(251+i*8,168),(247+i*8,168)]],'#ecd9bb',K,.3)
text(300,163,'Кубик подъёма: два слоя друг на друга.',3)
S=['Порядок сборки','1. Моторы и серву привинти к стенкам и скобе, пока они плоские.','2. Стенки, скобу и перегородку вставь в дно, сверху надень полку.','3. Вклей наружный пенал в язык дна.','4. Поставь аккумулятор, платы, провода. Проверь, что робот ездит и поднимает маркер.','5. Только потом накрой оболочкой и подогни клапаны «дно» под гофру на двусторонний скотч.','Колёса, моторы и вся электроника те же, что у Коровки.']
for i,s in enumerate(S):text(16,108-i*7,s,4.4 if i==0 else 3.6,'DB' if i==0 else 'D')
c.showPage();c.save();print('листов',pg[0])
