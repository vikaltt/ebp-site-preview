"""Static components used only by new.html and v2/."""
import re

def chrome(base, active, model=''):
    home = base+'new.html'
    quote = home+'?quote'+('&amp;model='+model if model else '')
    links=[('catalog','Продукция',home+'#vh-catalog'),('docs','Документация',base+'v2/docs.html'),
           ('uslugi','Сервис',base+'v2/uslugi.html'),('news','Новости',base+'v2/news.html'),
           ('order','Как купить',home+'?order'),('contacts','Контакты',base+'v2/contacts.html')]
    current=' aria-current="page"'
    nav=''.join(f'<a href="{url}"{current if key==active else ""}>{text}</a>' for key,text,url in links)
    viz='''<div class="vh-switch" role="group" aria-label="Визуализация">Визуализация
    <div><button data-setting="on" aria-pressed="true">Вкл</button><button data-setting="off" aria-pressed="false">Выкл</button></div></div>''' if not base else ''
    cta=f'<a class="eb-order" href="{quote}">Запросить КП</a>' if base else '<button class="eb-order" data-view="quote">Запросить КП</button>'
    head=f'''<header class="eb-header">
  <div class="eb-meta"><div class="eb-width"><span>ООО «Электробезопасность-Вятка» · Киров</span>{viz}<a href="tel:+78332321754">+7 (8332) 32-17-54</a></div></div>
  <div class="eb-width eb-bar">
    <a href="{home}" aria-label="Главная"><img src="{base}assets/img/logo_small.png" alt="Электробезопасность-Вятка"></a>
    <nav class="eb-nav" id="eb-nav" aria-label="Разделы сайта">{nav}</nav>
    {cta}
    <button class="eb-menu" data-menu aria-controls="eb-nav" aria-label="Меню" aria-expanded="false"><svg viewBox="0 0 24 24" width="23" height="23" stroke="currentColor" stroke-width="1.7" fill="none"><path d="M2 5H22 M2 12H22 M2 19H22"/></svg></button>
  </div>
</header>'''
    foot=f'''<footer class="eb-footer vh-foot" id="vh-contacts">
  <div class="eb-width">
    <div class="eb-contact"><div><strong>Связаться с производителем</strong><div>Подбор приборов, цены и сроки поставки для организаций</div></div>{cta}</div>
    <div class="eb-columns">
      <div><b>ООО «Электробезопасность-Вятка»</b><span>Киров, ул. Менделеева, 2, офис 16</span><a href="{base}docs/ebp_info.pdf" download>Реквизиты · PDF</a></div>
      <div><a href="tel:+78332321754">+7 (8332) 32-17-54</a><a href="tel:+78332350090">+7 (8332) 35-00-90</a><a href="mailto:ebp@mail.ru">ebp@mail.ru</a></div>
      <div><a href="{home}#vh-catalog">Продукция</a><a href="{base}v2/docs.html">Документация</a><a href="{base}v2/uslugi.html">Сервис и поверка</a></div>
      <div><a href="{home}?about">О компании</a><a href="{base}v2/news.html">Новости и отзывы</a><a href="{base}v2/contacts.html">Контакты</a></div>
      <div><a href="{home}?order">Как купить</a><a href="{base}v2/faq.html">Вопрос-ответ</a><a href="{base}docs/ebp_catalog.pdf" download>Каталог · PDF</a></div>
    </div>
    {'' if base else '<div id="vh-footslot" class="vh-slot" hidden></div>'}
  </div>
</footer>'''
    return head,foot

def homepage(s):
    head,foot=chrome('','')
    s=re.sub(r'(<svg class="vh-wires"[^>]*>).*?</svg>',lambda m:m[1]+power_line(True)+'</svg>',s,flags=re.S)
    s=s.replace("img-src data:;", "img-src 'self' data:;").replace("style-src 'unsafe-inline';","style-src 'self' 'unsafe-inline';")
    if 'assets/css/chrome.css' not in s:
        s=s.replace('</head>','<link rel="stylesheet" href="assets/css/chrome.css">\n</head>')
    s=re.sub(r'(<div class="vh-top">).*?(<div class="vh-slot" id="vh-headslot")',lambda m:m[1]+'\n'+head+'\n'+m[2],s,flags=re.S)
    s=re.sub(r'(?:<div class="vh-foot" id="vh-contacts">|<footer class="eb-footer).*?\n</div>\n<style>',lambda m:foot+'\n</div>\n<style>',s,flags=re.S)
    s=s.replace("navigation=q('.vh-nav')","navigation=q('.eb-nav')")
    if "request.has('order')" not in s:
        s=s.replace("if(request.has('quote'))", """if(request.has('order'))put(target('headslot'),views.order+'<p><a href="v2/faq.html">Вопрос-ответ →</a></p>')
if(request.has('about'))put(target('headslot'),views.about)
navigation.addEventListener('click',()=>showMenu(false))
document.addEventListener('keydown',e=>{if(e.key==='Escape')showMenu(false)})
if(request.has('quote'))""")
    return s

def redesign(s,ident,base,product):
    header,footer=chrome(base,'catalog' if product else ident,ident if product else '')
    s=re.sub('<div class="company-line">.*?</header>',header,s,flags=re.S)
    s=re.sub('<footer class="site-footer">.*?</footer>',footer,s,flags=re.S)
    s=s.replace('</head>',f'<link rel="stylesheet" href="{base}assets/css/chrome.css">\n<script defer src="{base}assets/js/edition.js"></script>\n</head>')
    if product:
        s=s.replace('<body>',f'<body data-model="{ident}">')
        s=re.sub('<nav class="breadcrumbs".*?</nav>','<a class="back-catalog" href="../../new.html#vh-catalog">← Все приборы</a>',s,flags=re.S)
        s=re.sub('href="mailto:ebp@mail.ru\\?subject=[^"]+"',f'href="../../new.html?quote&amp;model={ident}"',s)
        s=s.replace('Запросить КП / цену','Запросить КП')
        s=s.replace('<div class="product-photo-stage">','<div class="product-photo-stage">'+drawing(ident))
        s=s.replace('class="gallery-grid reveal"','class="gallery-grid"')
    if ident=='docs':
        s=s.replace('#training-hub','#video')
        s=s.replace('<div class="library-table-wrap">','''<div class="doc-tools">
          <label>Найти прибор<input type="search" id="doc-search" placeholder="Модель или задача"></label>
          <label>Категория<select id="doc-category"><option value="">Все приборы</option><option>Поиск ОЗЗ и КЗ</option><option>Контроль напряжения</option><option>Измерение габаритов</option><option>Укрепление опор</option></select></label>
          <button class="btn btn-outline" id="doc-reset">Сбросить</button>
          <span id="doc-count" role="status"></span></div><div class="library-table-wrap">''')
    if ident=='contacts':
        start=s.index('<div class="card reveal">\n          <h3>Банковские')
        stop=s.index('\n      </div>\n    </section>',start)
        bank=s[start:stop].replace('<div class="card reveal">','<details class="card bank">').replace('<h3>Банковские реквизиты</h3>','<summary>Банковские реквизиты и карточка предприятия</summary>').rstrip()[:-6]+'</details>'
        s=s[:start]+s[stop:]
        s=s.replace('</main>',f'<div class="container">{bank}</div></main>')
        s=s.replace('<div class="container two-col">','''<div class="container contact-list">
          <div class="direct"><a class="btn btn-blue" href="tel:+78332321754">Позвонить</a><a class="btn btn-outline" href="mailto:ebp@mail.ru">Написать письмо</a><a class="request" href="../new.html?quote">Запросить КП</a><a class="btn btn-outline" href="https://yandex.ru/maps/?text=Киров%20улица%20Менделеева%202" target="_blank" rel="noopener">Показать на карте ↗</a></div>''')
        s=s.replace('class="section alt"','class="section alt" id="partners"')
    if ident=='news':
        s=s.replace('Итоги испытаний, отзывы и публикации','Опыт эксплуатации и результаты испытаний')
        for name,img in [('vektor','vektor_photo'),('iskra','iskra_main')]:
            s=s.replace('<article class="news-card reveal">',f'<article class="news-card field reveal" id="{name}"><img src="../assets/img/{img}.png" alt="Прибор «{"Вектор" if name=="vektor" else "Искра"}»">',1)
        s=s.replace('отчёт с положительным заключением и рекомендацией к применению','отчёт с <strong>положительным заключением и рекомендацией к применению</strong>').replace('учтены замечания энергетиков и проведена модернизация прибора','учтены замечания энергетиков и <strong>проведена модернизация прибора</strong>')
    if ident=='uslugi':
        s=s.replace('<div class="container two-col">','''<div class="container"><h2>Как передать прибор в ремонт</h2>
          <ol class="steps"><li><a href="contacts.html">Связаться с нами</a></li><li>Согласовать ремонт</li><li>Отправить прибор</li><li>Получить прибор</li></ol></div>
          <div class="container two-col">''')
    for char,icon in [('🎬','play'),('▶','play'),('⬇','download'),('📘','book'),('📙','book'),('📥','download'),('📋','copy')]:
        s=s.replace(char+' ',f'<i class="eb-icon {icon}" aria-hidden="true"></i>')
    return s

# Static axonometric illustrations. X runs along the line, Y across it, Z up.
from math import pi, sin, cos

class Scene:
    def __init__(self, origin=(250,218), slope=.25, depth=.52):
        self.origin=origin
        self.slope=slope
        self.depth=depth
        self.lines=[]

    def xy(self,p):
        x,y,z=p
        return f'{self.origin[0]+x+.84*y:.1f},{self.origin[1]-self.slope*x+self.depth*y-z:.1f}'

    def line(self,*points):
        self.lines.append('M'+' '.join(map(self.xy,points)))

    def sag(self,a,b,drop):
        mid=tuple((i+j)/2 for i,j in zip(a,b))
        self.lines.append(f'M{self.xy(a)}Q{self.xy((*mid[:2],mid[2]-2*drop))} {self.xy(b)}')

    def box(self,x,y,z,w,d,h):
        a,b,c,e=(x,y,z),(x+w,y,z),(x+w,y+d,z),(x,y+d,z)
        top=[(i,j,k+h) for i,j,k in (a,b,c,e)]
        self.line(a,e,c)
        self.line(*top,top[0])
        for i,j in zip((a,e,c),(top[0],top[3],top[2])):
            self.line(i,j)

    def path(self):
        return '<path d="'+''.join(self.lines)+'"/>'

def power_line(home=False):
    # Keep the original hero positions and near/far proportions.
    scene=Scene((812,309),.045,.32) if home else Scene((250,260),.13,.36)
    towers=[(-192,1.15),(191,1.73)] if home else [(-165,1.16),(165,1.48)]
    ends={}
    for x,k in towers:
        def point(a,b,z):
            return x+a*k,b*k,z*k
        for side in (-1,1):
            def corners(w,z):
                return (point(-w*.39,side*w,z),point(-w*.39,-side*w,z),point(w*.39,side*w,z))
            levels=[(29,0),(17,39),(9,69),(7,92),(5,115),(0,146)]
            for (w,z),(v,h) in zip(levels,levels[1:]):
                lo,hi=corners(w,z),corners(v,h)
                scene.line(lo[0],hi[0])
                if side==1:
                    scene.line(lo[2],hi[2])
                    for j in (1,2):
                        scene.line(lo[0],lo[j],hi[0])
                        if v: scene.line(lo[0],hi[j])
            for i in range(3):
                w,z=23+i*6,114-i*23
                tip=point(0,w*side,z)
                scene.line(point(0,side*5,z+11),tip,point(0,side*6,z))
                end=point(0,w*side,z-9)
                scene.line(tip,end)
                for dz in (3,6):
                    scene.line(point(0,w*side-1.6,z-dz),point(0,w*side+1.6,z-dz))
                ends.setdefault((side,i),[]).append(end)
    for (side,i),(a,b) in ends.items():
        scene.sag(a,b,32+i*3)
        if home:
            scene.sag((-880,a[1],a[2]+35),a,38)
            scene.sag(b,(410,b[1],b[2]),32)
    if home:
        return '<g class="vh-pylons" fill="none" stroke="#8fc8ff" stroke-width="1.45" opacity=".48">'+scene.path()+'</g>'
    return scene.path()

def rail():
    s=Scene((250,211),.29,.58)
    for x in range(-202,203,16):
        s.line((x,-39,0),(x,39,0),(x+5,39,0),(x+5,-39,0),(x,-39,0))
    for y in (-24,24):
        for z in (2,6):
            s.line((-212,y,z),(212,y,z))
    for x in (-155,5,165):
        s.box(x-4,-57,0,8,8,125)
        s.line((x,-49,114),(x,13,114),(x,13,109),(x,-49,109))
        s.line((x,-49,74),(x,-3,109),(x,0,90),(x,-19,90),(x,-49,80))
        s.line((x,0,114),(x,0,122))
    s.line((-212,0,90),(212,0,90))
    for x in (-315,-155,5,165):
        lo=max(-212,x)
        hi=min(212,x+160)
        def height(t):
            return 122-16*(1-((t-x-80)/80)**2)
        s.sag((lo,0,height(lo)),(hi,0,height(hi)),16*((hi-lo)/160)**2)
        for t in range(x+32,x+160,32):
            if lo<t<hi:s.line((t,0,90),(t,0,height(t)))
    return s.path()

def switchgear():
    s=Scene((250,205),.26,.43)
    for x in (-202,-133,-64,5,74,143):
        s.box(x,-34,0,66,68,165)
        for z in (18,23,28,54,111):
            s.line((x+9,34,z),(x+57,34,z))
        s.line((x+12,34,123),(x+12,34,150),(x+53,34,150),(x+53,34,123),(x+12,34,123))
        s.line((x+13,34,71),(x+13,34,94))
    return s.path()

def braces():
    s=Scene((250,223),.26,.43)
    for x in (-126,126):
        s.box(x-6,-6,0,12,12,171)
        for a,b in ((-85,0),(55,-92),(45,88)):
            s.line((x,0,135),(x+a,b,0),(x+a-8,b,-10))
            s.line((x+a-9,b,3),(x+a+9,b,3))
        s.box(x-8,-8,130,16,16,6)
    return s.path()

def helmet():
    s=Scene((250,204),.12,.28)
    def rim(t,f=1,z=0):
        return (180*f*cos(t),150*f*sin(t),z)
    for f,z in ((1.13,0),(1.13,-7),(1,12)):
        s.line(*(rim(i*pi/32,f,z) for i in range(65)))
    for a in (0,pi/4,pi/2):
        s.line(*[(180*cos(a)*cos(i*pi/32),150*sin(a)*cos(i*pi/32),12+145*sin(i*pi/32)) for i in range(33)])
    for a in (-.17,.17):
        s.line(*[(180*cos(a)*cos(i*pi/32),150*sin(a)*cos(i*pi/32),12+154*sin(i*pi/32)) for i in range(33)])
    return s.path()

def drawing(model):
    art={'dal-2':rail,'iva-n-2':rail,'puls-v':switchgear,'kombi':switchgear,
         'radius':helmet,'sprut':braces}.get(model,power_line)()
    return f'<svg viewBox="0 0 500 310" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round">{art}</svg>'
