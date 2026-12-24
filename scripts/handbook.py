"""Render standalone, linkable guides. Search and reader preferences are progressive enhancements."""
from html import escape as e
from pathlib import Path
import json
import guide_daily, guide_advanced, guide_widgets

DOCS = Path(__file__).resolve().parents[1] / 'docs'
VERSION = '1.38.7'
HISTORY = 'https://github.com/Eng-MahmoudBasuony/MarkSpace-Guide/blob/main/releases/README.md'
GROUPS = [
    ('Getting started','البداية','start workspace'),
    ('Bookmarks & tabs','العلامات والتبويبات','collections folders quick search sessions'),
    ('Planning & focus','التخطيط والتركيز','notes widgets pomodoro calendar prayer'),
    ('Personalization','التخصيص','appearance backgrounds providers'),
    ('Your data','بياناتك','sync backups browsers privacy'),
    ('Help & updates','المساعدة والتحديثات','troubleshooting releases')]
IDS = ' '.join(g[2] for g in GROUPS).split()
IMAGES = dict(start='workspace',workspace='workspace bookmarks',collections='quick collections manager',
    quick='picker',pomodoro='pomodoro pomodoro-2 pomodoro-3',backgrounds='providers rotation wallpaper',
    providers='unsplash pexels',backups='backup',browsers='backup sync',privacy='sync',troubleshooting='search sync',releases='releases')

def build(lang, store):
    ar = lang == 'ar'
    def t(en,arabic): return arabic if ar else en
    other = t('ar','en')
    home = t('en.html','index.html')
    data = guide_daily.topics + guide_widgets.topics + guide_advanced.topics
    topics = {row['id']:row[lang] for row in data}
    assert len(data)==len(IDS) and set(topics)==set(IDS),set(topics)^set(IDS)
    out = DOCS / lang
    out.mkdir(exist_ok=True)
    (out/'search.json').write_text(json.dumps(topics,ensure_ascii=False))
    def title(key): return e(topics[key][0])
    def group(row): return row[int(ar)]
    def nav(row):
        links=''.join(f'<a data-key="{key}" href="{key}.html">{title(key)}</a>' for key in row[2].split())
        return f'<details open><summary>{group(row)}</summary>{links}</details>'
    sidebar=''.join(map(nav,GROUPS))
    for i,key in enumerate(IDS):
        name,intro,path,steps,options,tip,problem=topics[key]
        section=next(group(row) for row in GROUPS if key in row[2].split())
        def adjacent(j,label):
            if not 0<=j<len(IDS): return ''
            return f'<a href="{IDS[j]}.html"><small>{label}</small>{title(IDS[j])}</a>'
        pictures=IMAGES.get(key,key).split()
        if (DOCS/f'assets/v2/{key}-2-{lang}.jpg').exists() and key not in IMAGES:
            pictures += [f'{key}-{n}' for n in range(2,10) if (DOCS/f'assets/v2/{key}-{n}-{lang}.jpg').exists()]
        zoom=t('Enlarge image','تكبير الصورة')
        def picture(n,img):
            label=caption(img,ar) or name
            return f'<figure><a class="zoom" href="../assets/v2/{img}-{lang}.jpg" aria-label="{zoom} · {e(label)}"><img src="../assets/v2/{img}-{lang}.jpg" alt="{e(label)}" loading="lazy"><span>⤢</span></a><figcaption>{e(label)} · {n}/{len(pictures)}</figcaption></figure>'
        gallery=''.join(picture(n,img) for n,img in enumerate(pictures,1))
        actions=''.join(f'<li id="step-{n}"><a href="#step-{n}" aria-label="{t("Link to step","رابط الخطوة")} {n}">{n}</a><div><h3>{e(label)}</h3><p>{e(text)}</p></div></li>' for n,(label,text) in enumerate(steps,1))
        choices=''.join(f'<div><dt>{e(label)}</dt><dd>{e(text)}</dd></div>' for label,text in options)
        extra={'releases':f'<a href="{HISTORY}">{t("Full release history in English","كل الإصدارات بالإنجليزية")} ↗</a>',
        'privacy':f'<a href="../privacy.html">{t("Privacy policy","سياسة الخصوصية")} ↗</a>',
        'providers':'<a href="https://unsplash.com/developers">Unsplash ↗</a> · <a href="https://www.pexels.com/api/">Pexels ↗</a>',
        'troubleshooting':f'<a href="../{home}#suggestions">{t("Send feedback","أرسل اقتراحك")}</a>',
        'start':f'<a href="{store}">{t("Open Chrome Web Store","افتح متجر Chrome")} ↗</a>'}.get(key,'')
        guide=t('Guide','الدليل')
        if key=='providers':
            notes=json.loads(Path(__file__).with_name('provider-notes.json').read_text())[lang]
            extra+=f'<details class="help"><summary>{t("Pexels availability and key safety","توفر مفاتيح Pexels وحمايتها")}</summary>{notes}</details>'
        page=f'''<!doctype html>
<html lang="{lang}" dir="{t('ltr','rtl')}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title(key)} · MarkSpace {guide}</title><meta name="description" content="{e(intro)}">
<link rel="icon" href="../assets/markspace.png"><link rel="stylesheet" href="../guide.css"><script src="../theme.js"></script><script src="../guide.js" defer></script></head>
<body data-topic="{key}"><a class="skip" href="#article">{t('Skip to article','انتقل للشرح')}</a>
<header><div><a class="brand" href="../{home}"><img src="../assets/markspace.png" width="36" height="36" alt="">MarkSpace</a><span>/ {guide}</span>
<a id="lang" href="../{other}/{key}.html">{t('العربية','English')}</a><button data-theme aria-label="{t('Change theme','تغيير المظهر')}">◐</button>
<a class="install" href="{store}">{t('Install free','تثبيت مجاني')}</a></div></header>
<div class="layout"><button id="toggle" aria-controls="topics" aria-expanded="false">☰　{t('Browse & search','تصفح وبحث')}</button>
<nav id="topics" aria-label="{guide}"><div class="find"><input type="search" placeholder="{t('Search the guide…','ابحث في الدليل…')}" aria-label="{t('Search the guide','ابحث في الدليل')}">
<p role="status" hidden>{t('No matches. Try a shorter phrase.','لا توجد نتائج. جرّب كلمة أقصر.')}</p></div>{sidebar.replace(f'data-key="{key}"','aria-current="page" data-key="'+key+'"')}
<a id="resume" hidden>{t('Continue reading','تابع القراءة')} · </a><a class="history" href="{HISTORY}">MarkSpace v{VERSION} ↗</a></nav>
<main id="article"><div class="crumb"><a href="../{home}">{t('Home','الرئيسية')}</a> / {guide} / {section}</div>
<small>{section}　·　<bdi dir="ltr">{i+1:02} / {len(IDS)}</bdi></small><h1>{title(key)}</h1><p class="intro">{e(intro)}</p>
<div class="path">{e(path)}</div>{extra}{gallery if len(pictures)==1 else '<div class="gallery">'+gallery+'</div>'}
<h2>{t('Step by step','الخطوات')}</h2><ol>{actions}</ol>
{'<h2>'+t('Details & options','التفاصيل والخيارات')+'</h2><dl>'+choices+'</dl>' if choices else ''}
<aside><strong>{t('Tip','نصيحة')}</strong><p>{e(tip)}</p></aside>
<details class="help"><summary>{t('If something goes wrong','لو واجهتك مشكلة')}</summary>{e(problem)}</details>
<footer>{adjacent(i-1,t('Previous','السابق'))}{adjacent(i+1,t('Next','التالي'))}</footer></main></div>
<dialog aria-label="{zoom}"><form method="dialog"><button aria-label="{t('Close','إغلاق')}">×</button></form><div><img alt=""></div>
<section><button id="prev">{t('Previous','السابق')}</button><span aria-live="polite"></span><button id="next">{t('Next','التالي')}</button></section></dialog></body></html>'''
        (out/f'{key}.html').write_text(page)
    def directory(row):
        links=''.join(f'<a href="{lang}/{key}.html">{title(key)}</a>' for key in row[2].split())
        return f'<div><h3>{group(row)}</h3>{links}</div>'
    return f'''<section class="directory" id="handbook"><p class="section-label">MarkSpace · v{VERSION}</p>
<h2>{t('What would you like to do?','ماذا تريد أن تفعل؟')}</h2><div>{''.join(map(directory,GROUPS))}</div></section>'''

def caption(img,ar):
    return {
    'providers':('Background settings','إعدادات الخلفية'),
    'unsplash':('Unsplash · Access Key','مفتاح الوصول إلى Unsplash'),
    'pexels':('Pexels · API key','مفتاح Pexels'),
    'manager':('Bookmark manager and folder tree','مدير العلامات وشجرة المجلدات'),
    'workspace':('A new tab with widgets, shortcuts and collections','تبويب جديد يضم الودجات والاختصارات والمجموعات'),
    'quick':('Choose what to add to your workspace','اختيار ما تضيفه لمساحتك'),
    'picker':('Pin a saved item to Quick Access','تثبيت عنصر محفوظ في الوصول السريع'),
    'collections':('Folder cards in the workspace','بطاقات المجلدات في مساحة العمل'),
    'bookmarks':('Bookmark settings','إعدادات العلامات المرجعية'),
    'pomodoro':('Choose a timer face','اختيار شكل المؤقّت'),
    'pomodoro-2':('Set the session lengths','ضبط مدد الجلسات'),
    'pomodoro-3':('Preview sounds and adjust alerts','معاينة الأصوات وضبط التنبيهات'),
    'sync':('Storage and sync controls','خيارات التخزين والمزامنة'),
    'backup':('Import and export settings','إعدادات الاستيراد والتصدير'),
    'search':('Search results for TypeScript','نتائج البحث عن TypeScript'),
    'rotation':('Automatic wallpaper rotation','تغيير الخلفيات تلقائيًا'),
    'wallpaper':('Background editor','محرّر الخلفيات')
    }.get(img,('',''))[int(ar)]
