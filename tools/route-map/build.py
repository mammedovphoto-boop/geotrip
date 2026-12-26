import json,math
import numpy as np
from PIL import Image, ImageEnhance
import os
# Карта маршрутов «Классик» (assets/routemap.js): собирает assets/data/routemap.json и картинки assets/img/map/*.
# Запуск из корня репозитория после правки программы: python3 tools/route-map/build.py
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
K=1000/540; xy=lambda p:((p[0]-15)*K,(298-p[1])*K)
# --- проекция lat/lon -> карта
LL={'Сигнахи':(41.620,45.922),'Батуми':(41.645,41.64),'Кутаиси':(42.25,42.70),'Ушгули':(42.917,43.01),'Ахалцихе':(41.639,42.982),'Боржоми':(41.839,43.38),'Вардзия':(41.381,43.284),'Гори':(41.985,44.11),'Телави':(41.918,45.473),'Зугдиди':(42.509,41.871),'Мцхета':(41.845,44.72),'Казбеги':(42.657,44.64),'Местиа':(43.045,42.727)}
roads=json.load(open(R+'assets/data/roads.json')); T=dict(roads['towns'])
legs={}; hp=[]
for s in ['legend','six-stories','mountains-to-sea','colors-of-the-west','all-georgia','flash','wild-west','lost-world','on-the-edge','reboot']:
    r=json.load(open(R+f'journey/data/route-{s}.json')); P=r['pts']; S=r['stops']
    for st in S: T[st['ru']]=list(xy((st['x'],st['y'])))
    hp+= [(*xy(p),p[2]) for p in P]
    for a,b in zip(S,S[1:]):
        seg=[xy(p) for p in P if a['km']-.01<=p[3]<=b['km']+.01]
        if len(seg)>2: legs.setdefault((a['ru'],b['ru']),seg)
A=np.array([[1,LL[n][1],math.log(math.tan(math.pi/4+math.radians(LL[n][0])/2))] for n in LL]); B=np.array([T[n] for n in LL])
M,_,_,_=np.linalg.lstsq(A,B,rcond=None); err=np.abs(A@M-B).max(); print('макс. ошибка проекции, ед.:',round(err,1))
def ll(la,lo): v=np.array([1,lo,math.log(math.tan(math.pi/4+math.radians(la)/2))])@M; return (float(v[0]),float(v[1]))
HP=np.array(hp)
def smooth(ps,n=9):
    out=[]
    for i in range(len(ps)-1):
        p0,p1,p2,p3=[np.array(ps[min(max(j,0),len(ps)-1)][:2]) for j in (i-1,i,i+1,i+2)]
        for k in range(n):
            t=k/n; out.append(tuple(.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3)))
    return out+[tuple(ps[-1][:2])]
extraH=[]
def hand(a,b,mid):
    pts=[(*T[a],0)]+[(*ll(m[0],m[1]),m[2]) for m in mid]+[(*T[b],0)]
    extraH.extend(p for p in pts if p[2]); legs[(a,b)]=smooth(pts)
# аэропорты и места, которых нет среди дорог сайта
T['ТБС']=ll(41.669,44.955); T['КУТ']=ll(42.176,42.482); T['БУС']=ll(41.610,41.600)
T['Окаце']=ll(42.455,42.545); T['Гелати']=ll(42.295,42.768); T['Паравани']=ll(41.45,43.81); T['Хертвиси']=ll(41.479,43.286)
hand('ТБС','Тбилиси',[(41.683,44.89,450)]); hand('КУТ','Кутаиси',[(42.21,42.60,60)]); hand('Батуми','БУС',[])
hand('Кутаиси','Гелати',[]); 
hand('Пещера Прометея','Окаце',[(42.32,42.43,120),(42.39,42.50,300)])
hand('Окаце','Кутаиси',[(42.32,42.43,120),(42.28,42.56,120)])
hand('Тбилиси','Вардзия',[(41.66,44.69,1340),(41.697,44.38,1200),(41.595,44.09,1460),(41.50,43.85,2080),(41.31,43.75,2000),(41.265,43.59,1940),(41.405,43.486,1700),(41.479,43.286,1150)])
def leg(a,b):
    if (a,b) in legs: return legs[(a,b)]
    if (b,a) in legs: return legs[(b,a)][::-1]
    k=f'{a}|{b}'; 
    if k in roads['roads']: return [tuple(p) for p in roads['roads'][k]]
    return [tuple(p) for p in roads['roads'][f'{b}|{a}']][::-1]
def height(p):
    d=(HP[:,0]-p[0])**2+(HP[:,1]-p[1])**2; i=int(d.argmin())
    if d[i]<30: return float(HP[i,2])
    w=[(1/max(1,(p[0]-e[0])**2+(p[1]-e[1])**2)**1.5,e[2]) for e in extraH]; return sum(a*b for a,b in w)/sum(a for a,b in w)
NAME={'ТБС':'','КУТ':'','БУС':'','Местиа':'Местия','Пещера Прометея':'Пещера Прометея'}
# (заголовок, места, путь, главная точка, ночь, фото)
def tb1(): return ('Тбилиси','Прилёт и прогулка по городу с ведущим',['ТБС','Тбилиси'],'Тбилиси','Тбилиси','tbilisi')
def mts(x): return ('Мцхета','Монастырь Джвари, Мцхета, '+x,['Тбилиси','Мцхета','Тбилиси'],'Мцхета','Тбилиси','mtskheta')
KAH=('Кахетия','Сигнахи, винзавод с дегустацией, музей Чавчавадзе',['Тбилиси','Сигнахи','Цинандали','Тбилиси'],'Сигнахи','Тбилиси','kakheti')
KAZ=('Казбеги','Ананури, Пасанаури, Арка Дружбы, Гергети',['Тбилиси','Ананури','Гудаури','Казбеги','Ананури','Тбилиси'],'Казбеги','Тбилиси','kazbegi')
VAR=('Вардзия','Озёра Паравани и Сагамо, крепость Хертвиси, Вардзия',['Тбилиси','Вардзия','Ахалцихе'],'Вардзия','Ахалцихе','')
BOR=('Боржоми','Крепость Рабат, Боржоми, серные бассейны',['Ахалцихе','Боржоми','Кутаиси'],'Боржоми','Кутаиси','')
OKA=('Каньон Окаце','Пещера Прометея, каньон Окаце, водопад Кинчха',['Кутаиси','Пещера Прометея','Окаце','Кутаиси'],'Окаце','Кутаиси','okatse')
GEL=('Кутаиси','Моцамета, Гелати, храм Баграта, дегустация хванчкары',['Кутаиси','Гелати','Кутаиси'],'Кутаиси','Кутаиси','')
MES=('Местия','Мартвили, дворец Дадиани в Зугдиди, Ингурская ГЭС',['Кутаиси','Мартвили','Зугдиди','Местиа'],'Местиа','Местиа','mestia')
USH=('Ушгули','Башни Ушгули, прогулка на лошадях',['Местиа','Ушгули','Местиа'],'Ушгули','Местиа','ushguli')
KOR=('Озёра Корульди','Ледник Чалаади и озёра Корульди',None,'Местиа','Местиа','koruldi')
BAT=('Батуми','Музей в Местии, канатная дорога Хацвали, переезд к морю',['Местиа','Зугдиди','Батуми'],'Батуми','Батуми','batumi')
SEA=('Море','Ботанический сад, бульвар, море',None,'Батуми','Батуми','batumi')
def out(p,t): return ('Вылет',t,[p[0],p[1]],p[0],None,'')
OT=out(('Тбилиси','ТБС'),'Трансфер в аэропорт'); OK=out(('Кутаиси','КУТ'),'Трансфер в аэропорт Кутаиси или на вокзал'); OB=out(('Батуми','БУС'),'Трансфер в аэропорт')
TOURS=[('legend','Легенда',[tb1(),mts('серные бани'),KAH,KAZ,OT]),
 ('six-stories','Шесть историй Грузии',[tb1(),mts('прогулка по Тбилиси'),KAH,KAZ,VAR,BOR,OKA,OK]),
 ('mountains-to-sea','С гор к морю',[('Кутаиси','Прилёт, трансфер в отель',['КУТ','Кутаиси'],'Кутаиси','Кутаиси',''),GEL,MES,USH,KOR,BAT,SEA,OB]),
 ('colors-of-the-west','Краски Запада',[tb1(),VAR,BOR,OKA,GEL,MES,USH,KOR,BAT,SEA,OB]),
 ('all-georgia','Вся Грузия',[tb1(),mts('серные бани'),KAH,KAZ,VAR,BOR,OKA,GEL,MES,USH,KOR,BAT,SEA,OB])]

# перевод: русский текст -> (английский, арабский)
TR={
'Тбилиси':('Tbilisi','تبليسي'),'Мцхета':('Mtskheta','متسخيتا'),'Кахетия':('Kakheti','كاخيتي'),'Казбеги':('Kazbegi','كازبيغي'),'Вардзия':('Vardzia','فاردزيا'),'Боржоми':('Borjomi','بورجومي'),
'Каньон Окаце':('Okatse Canyon','وادي أوكاتسي'),'Окаце':('Okatse','أوكاتسي'),'Кутаиси':('Kutaisi','كوتايسي'),'Местия':('Mestia','ميستيا'),'Ушгули':('Ushguli','أوشغولي'),'Озёра Корульди':('Koruldi Lakes','بحيرات كورولدي'),
'Батуми':('Batumi','باتومي'),'Море':('The sea','البحر'),'Вылет':('Departure','المغادرة'),
'Ананури':('Ananuri','أنانوري'),'Гудаури':('Gudauri','غوداوري'),'Сигнахи':('Sighnaghi','سيغناغي'),'Цинандали':('Tsinandali','تسيناندالي'),'Ахалцихе':('Akhaltsikhe','أخالتسيخي'),'Мартвили':('Martvili','مارتفيلي'),'Зугдиди':('Zugdidi','زوغديدي'),'Пещера Прометея':('Prometheus Cave','كهف بروميثيوس'),
'Прилёт и прогулка по городу с ведущим':('Arrival and a walk around the city with your host','الوصول وجولة في المدينة مع مضيف الرحلة'),
'Прилёт, трансфер в отель':('Arrival and transfer to the hotel','الوصول والانتقال إلى الفندق'),
'Монастырь Джвари, Мцхета, серные бани':('Jvari Monastery, Mtskheta, sulphur baths','دير جفاري ومتسخيتا والحمّامات الكبريتية'),
'Монастырь Джвари, Мцхета, прогулка по Тбилиси':('Jvari Monastery, Mtskheta, a walk around Tbilisi','دير جفاري ومتسخيتا وجولة في تبليسي'),
'Сигнахи, винзавод с дегустацией, музей Чавчавадзе':('Sighnaghi, a winery with a tasting, the Chavchavadze museum','سيغناغي ومصنع نبيذ مع التذوق ومتحف تشافتشافادزه'),
'Ананури, Пасанаури, Арка Дружбы, Гергети':('Ananuri, Pasanauri, the Friendship Monument, Gergeti','أنانوري وباساناوري ونصب الصداقة وغيرغيتي'),
'Озёра Паравани и Сагамо, крепость Хертвиси, Вардзия':('Paravani and Saghamo lakes, Khertvisi Fortress, Vardzia','بحيرتا بارافاني وساغامو وقلعة خيرتفيسي وفاردزيا'),
'Крепость Рабат, Боржоми, серные бассейны':('Rabati Fortress, Borjomi, sulphur pools','قلعة راباتي وبورجومي والمسابح الكبريتية'),
'Пещера Прометея, каньон Окаце, водопад Кинчха':('Prometheus Cave, Okatse Canyon, Kinchkha Waterfall','كهف بروميثيوس ووادي أوكاتسي وشلال كينتشخا'),
'Моцамета, Гелати, храм Баграта, дегустация хванчкары':('Motsameta, Gelati, Bagrati Cathedral, a Khvanchkara wine tasting','موتساميتا وغيلاتي وكاتدرائية باغراتي وتذوق نبيذ خفانتشكارا'),
'Мартвили, дворец Дадиани в Зугдиди, Ингурская ГЭС':('Martvili, the Dadiani Palace in Zugdidi, the Enguri Dam','مارتفيلي وقصر دادياني في زوغديدي وسد إنغوري'),
'Башни Ушгули, прогулка на лошадях':('The towers of Ushguli, a horse ride','أبراج أوشغولي وجولة على الخيل'),
'Ледник Чалаади и озёра Корульди':('Chalaadi Glacier and Koruldi Lakes','نهر تشالادي الجليدي وبحيرات كورولدي'),
'Музей в Местии, канатная дорога Хацвали, переезд к морю':('The museum in Mestia, the Hatsvali cable car, the drive to the sea','متحف ميستيا وتلفريك هاتسفالي ثم الطريق إلى البحر'),
'Ботанический сад, бульвар, море':('The Botanical Garden, the boulevard, the sea','الحديقة النباتية والكورنيش والبحر'),
'Трансфер в аэропорт':('Transfer to the airport','الانتقال إلى المطار'),
'Трансфер в аэропорт Кутаиси или на вокзал':('Transfer to Kutaisi airport or the railway station','الانتقال إلى مطار كوتايسي أو محطة القطار')}
tr=lambda t:[t,*TR[t]]
# «Приключение»: программы по дням нет, поэтому показываем остановки по порядку (как в 3D-турах), вместо описания — высота места
GEO={t['ru']:(t['en'],t['ar']) for t in json.load(open(R+'content/geobase.json'))['towns']}
for n in ('Давид-Гареджи','Кварели','Телави','Уплисцихе','Гори','Бакуриани','Шатили','Омало'): TR[n]=GEO[n]
TR['Возвращение в Тбилиси']=('Back to Tbilisi','العودة إلى تبليسي')
PIC={'Тбилиси':'tbilisi','Мцхета':'mtskheta','Казбеги':'kazbegi','Сигнахи':'kakheti','Омало':'omalo','Шатили':'shatili','Батуми':'batumi'}
ADV=[]; SH={}
for slug in ('flash','wild-west','lost-world','on-the-edge','reboot'):
    S=json.load(open(R+f'journey/data/route-{slug}.json'))['stops']; seen=set(); path=['ТБС']; days=[]
    for i,st in enumerate(S):
        n=st['ru']; path.append(n); last=i==len(S)-1; SH[n]=st['h']
        if n in seen and not last: continue
        seen.add(n); h=round(st['h']/10)*10; alt='≈ {:,}'.format(h).replace(',','\u00a0'); pl=f'Высота {alt} м'; TR[pl]=(f'Altitude {alt} m',f'الارتفاع {alt} م')
        days.append(('Возвращение в Тбилиси' if last and n=='Тбилиси' else n,pl,path,n,None,PIC.get(n,''))); path=[n]
    ADV.append((slug,'',days))
bj=json.load(open(R+'journey/data/base.json'))['border']
border='M'+'L'.join('%.1f %.1f'%xy(p) for p in bj)+'Z'
def assemble(TOURS,file,adv=False):
  OUT={}
  for slug,name,days in TOURS:
      pts=[];D=[];marks={}
      def mk(n): return marks.setdefault(n,{'n':tr(NAME.get(n,n)),'x':round(T[n][0],1),'y':round(T[n][1],1),'d':[],'i':None})
      for i,(ti,pl,path,main,sleep,ph) in enumerate(days,1):
          a=max(len(pts)-1,0); mi=a
          if path:
              for u,v in zip(path,path[1:]):
                  for p in ([T[u]] if not pts else [])+list(leg(u,v))+[T[v]]:
                      p=(round(float(p[0]),1),round(float(p[1]),1))
                      if not pts or abs(p[0]-pts[-1][0])+abs(p[1]-pts[-1][1])>1.1: pts.append(p)
                  if v not in ('ТБС','КУТ','БУС','Гелати'):
                      m=mk(v)
                      if m['i'] is None: m['i']=len(pts)-1
                  if v==main and (adv or i<len(days)): mi=len(pts)-1
          m=mk(main); m['d'].append(i)
          if m['i'] is None: m['i']=mi
          D.append({'t':tr(ti),'p':tr(pl),'a':a,'m':mi,'b':len(pts)-1,'ph':ph})
          D[-1]['at']=list(marks).index(main)
      OUT[slug]={'pts':[c for p in pts for c in p],'h':[round(height(p)) for p in pts],'days':D,'marks':list(marks.values()),
        'a0':[round(c,1) for c in T[days[0][2][0]]],'a1':[round(c,1) for c in T[days[-1][2][-1]]]}
      print(slug,len(days),'дней;',len(pts),'точек; до',max(OUT[slug]['h']),'м')
  json.dump({'border':border,'tours':OUT},open(R+'assets/data/'+file,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
assemble(TOURS,'routemap.json')
assemble(ADV,'routemap-adventure.json',True)
os.makedirs(R+'assets/img/map',exist_ok=True)
# «Собери свой тур»: все места конструктора и дороги между ними, с высотой точек
def h4(p):
    d=(HP[:,0]-p[0])**2+(HP[:,1]-p[1])**2; k=np.argpartition(d,4)[:4]; w=1/np.maximum(d[k],.2); return float((HP[k,2]*w).sum()/w.sum())
RD={}
for k in roads['roads']:
    a,b=k.split('|'); q=[]
    for x,y in [T[a]]+[tuple(v[:2]) for v in leg(a,b)]+[T[b]]:
        x,y=round(float(x),1),round(float(y),1)
        if not q or abs(x-q[-1][0])+abs(y-q[-1][1])>2.2: q.append((x,y))
    e=tuple(round(float(v),1) for v in T[b][:2])
    if q[-1]!=e: q.append(e)
    RD[k]=[v for x,y in q for v in (x,y,round(h4((x,y)),-1))]
    RD[k]=[int(v) if v==int(v) else v for v in RD[k]]
PIC2=dict(PIC,**{'Местиа':'mestia','Ушгули':'ushguli'})
AP={'Тбилиси':'ТБС','Кутаиси':'КУТ','Батуми':'БУС'}
json.dump({'border':border,'roads':RD,
  'towns':{n:{'x':round(float(T[n][0]),1),'y':round(float(T[n][1]),1),'h':round(SH.get(n,h4(T[n]))/10)*10,'n':[NAME.get(n,n),*GEO[n]],'ph':PIC2.get(n,'')} for n in roads['towns']},
  'air':{n:[round(float(v),1) for v in T[c]] for n,c in AP.items()}},open(R+'assets/data/routemap-custom.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('конструктор:',len(RD),'дорог')
PH={'omalo':('g-omalo',(.15,0,.75,1)),'shatili':('g-shatili-1',(.25,0,.95,1)),'tbilisi':('gal/gal-121',(.05,.0,.62,.86)),'mtskheta':('gal/gal-124',(.0,.05,.68,.95)),'kakheti':('h-vineyard',(.2,0,.8,1)),'kazbegi':('h-kazbegi',(.12,0,.82,1)),'okatse':('gal/gal-117',(.0,0,.7,1)),'mestia':('gal/gal-020',(.25,.0,.95,.95)),'ushguli':('h-ushguli',(.2,0,.9,1)),'koruldi':('g-lakes-1',(.2,0,.85,1)),'batumi':('h-sea',(.15,0,.85,1))}
for k,(f,c) in PH.items():
    im=Image.open(R+f'assets/img/{f}.webp').convert('RGB'); w,h=im.size; im=im.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h))); w,h=im.size; s=min(w,h)
    im.crop(((w-s)//2,(h-s)//2,(w+s)//2,(h+s)//2)).resize((176,176),Image.LANCZOS).save(R+f'assets/img/map/{k}.webp',quality=80)
m=Image.open(R+'assets/img/map-sat.jpg').convert('RGB')
ImageEnhance.Contrast(ImageEnhance.Color(ImageEnhance.Brightness(m).enhance(.94)).enhance(.9)).enhance(1.06).save(R+'assets/img/map/base.jpg',quality=82,progressive=True)
