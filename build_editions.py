"""Run after rebuilding original HTML. Both editions share source copy and media."""
from pathlib import Path
import re

root = Path(__file__).resolve().parent
home = (root/'new.html').read_text(encoding='utf8')
switch_css = home.split('<style>',1)[1].split('</style>',1)[0]
pages = [root/(name+'.html') for name in ('docs','contacts','faq','news','uslugi')]
pages += sorted((root/'products').glob('*.html'))

def save(path, text):
    path.parent.mkdir(exist_ok=True,parents=True)
    path.write_text(text,encoding='utf8')

from edition_layout import redesign, homepage

save(root/'new.html',homepage(home))

for page in pages:
    rel = page.relative_to(root)
    product = rel.parent.name=='products'
    prefix = '../' if product else ''
    base = '../'+prefix
    src = page.read_text(encoding='utf8')
    # Strip only the generated switch when running again.
    src = re.sub(r'<!-- editions -->.*?<!-- /editions -->\n','',src,flags=re.S)
    def edition():
        first = base+rel.as_posix()
        other = page.name
        active = ' aria-current="page"'
        nav = f"""<!-- editions --><style>{switch_css}</style>
<nav id="preview-versions" aria-label="Версия сайта">
  <a href="{first}">Версия 1</a>
  <a href="{other}"{active}>Версия 2</a>
</nav><!-- /editions -->
"""
        return nav

    s = re.sub(r'="((?:\.\./)?(?:docs|assets|videos)/)',r'="../\1',src)
    s = re.sub(r'="((?:\.\./)?(?:manuals|players)/[^"]+\.html)"',r'="../\1?v=2"',s)
    s = s.replace(f'href="{prefix}index.html"',f'href="{base}new.html#vh-catalog"')
    s = s.replace('new.html#vh-catalog','new.html',1)
    s = s.replace('</head>',f'  <link rel="stylesheet" href="{base}assets/css/edition.css">\n</head>')
    s = s.replace('<body>\n','<body>\n'+edition()+f"""<div class="company-line"><div class="container">ООО «Электробезопасность-Вятка» · Киров<a href="tel:+78332321754">+7 (8332) 32-17-54</a></div></div>
""")
    s = s.replace('<div class="header-actions">',f'<div class="header-actions"><a class="request" href="{base}new.html?quote{("&amp;model="+page.stem) if product else ""}">Запросить КП</a>')
    if product:
        ident = page.stem
        hub = 'training-hub' if 'id="training-hub"' in s else 'downloads'
        # Put description and specs before downloads.
        sections = re.findall(r'<section .*?</section>',s,re.S)
        assert len(sections)==4 and 'specs-table' in sections[2], rel
        hero, docs, specs, gallery = sections
        quick = re.search(r'<div class="quick-dl-strip">.*?</div>',hero,re.S)[0]
        hero = hero.replace(quick,f"""<div class="model-actions">
              <a class="request" href="../../new.html?quote&amp;model={ident}">Запросить КП</a>
              <a href="#{hub}">Документация ↓</a>
              <a href="../../new.html?map&amp;model={ident}">На схеме →</a>
            </div>""")
        specs = specs.replace('<section ', '<section id="description" ',1)
        gallery = gallery.replace('<section ', '<section id="gallery" ',1)
        docs = docs.replace('<div class="container">','<div class="container">'+quick,1)
        if hub=='training-hub':
            docs=docs.replace('hub-tab active','hub-tab').replace('hub-panel active','hub-panel')
            for kind in ('tab','panel'):
                docs=re.sub(f'class="hub-{kind}"([^>]*data-hub-{kind}="downloads")',rf'class="hub-{kind} active"\1',docs)
        anchors=f"""<nav class="model-nav container" aria-label="О приборе"><a href="#description">Описание и характеристики</a><a href="#{hub}">Документы и материалы</a><a href="#gallery">Иллюстрации</a></nav>"""
        s=s[:s.index(sections[0])]+'\n'.join([hero,anchors,specs,docs,gallery])+s[s.rindex('</section>')+10:]
    s = redesign(s,page.stem,base,product)
    save(root/'v2'/rel,re.sub(r'[ \t]+\n', '\n', s))
