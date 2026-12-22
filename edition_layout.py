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

def drawing(model):
    """Line art behind the product, in the same blue grid as the homepage."""
    pole='M0 0L-12 65L-30 192H30L12 65ZM-24 150L18 112H-18L25 150H-25L30 192M-30 192L25 150M-10 60L17 110M10 60L-17 110M-12 63H-58L-10 45M12 63H58L10 45M-6 33H-40L-4 21M6 33H40L4 21'
    line=f'<path transform="translate(80 86)" d="{pole}"/><path transform="translate(420 23) scale(1.35)" d="{pole}"/><path d="M22 149Q175 200 342 108M138 149Q315 211 498 108M120 119Q295 160 474 68"/>'
    if model in ('dal-2','iva-n-2'):
        art='<path d="M56 246V34H64V246M64 55H192L64 117M446 246V34H454V246M446 55H318L446 117M0 84H520M0 126H520M0 267H520M0 287H520M118 84V126M392 84V126"/>'
    elif model=='puls-n':
        art=line+'<path d="M80 119Q190 180 420 68M80 149Q210 214 420 108"/>'
    elif model in ('puls-v','kombi'):
        art=''.join(f'<path transform="translate({x} 20)" d="M0 0H78V260H0ZM0 69H78M0 208H78M39 69V120L56 148M39 148V208M12 15H66V48H12ZM12 228H66M12 238H66M12 248H66"/>' for x in (18,110,312,404))
    elif model=='radius':
        art='<path d="M55 205Q56 42 250 42Q444 42 445 205L474 225H26ZM205 110V30H295V110M55 205H445M120 225Q250 390 380 225"/>'
    elif model=='sprut':
        art='<path d="M53 297L61 24H77L85 297M59 78H79L491 257M7 270L423 65H449M420 297L428 20H444L452 297M8 286H494"/>'
    else:
        art=line
        if model=='dal':
            art+='<path d="M35 175H65M50 175V278M35 278H65M44 181L50 175L56 181M44 272L50 278L56 272"/>'
        if model in ('iskra','vektor'):
            art+='<circle cx="420" cy="141" r="22"/><circle cx="420" cy="141" r="38"/><circle cx="420" cy="141" r="54"/>'
    return f'<svg viewBox="0 0 500 310" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5">{art}</svg>'
