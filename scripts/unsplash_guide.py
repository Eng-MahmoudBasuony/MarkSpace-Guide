"""Illustrated developer setup. Never embed account credentials."""

TITLE = ('How to get an Unsplash Access Key', 'كيف تحصل على مفتاح Unsplash؟')
APPS = 'https://unsplash.com/oauth/applications'
DEV = 'https://unsplash.com/developers'
RULES = 'https://help.unsplash.com/en/articles/2511245-unsplash-api-guidelines'
DOCS = 'https://unsplash.com/documentation#registering-your-application'

STEPS = [
    (('Sign in to Unsplash', 'سجّل الدخول إلى Unsplash'),
     ('Open the developer page. Choose Login if you have an account. Otherwise choose Register as a developer and complete registration. If prompted, finish registering for API access.',
      'افتح صفحة المطوّرين. إذا كان لديك حساب، اضغط Login. لإنشاء حساب، اضغط Register as a developer وأكمل التسجيل. إذا طُلب منك تسجيل حسابك لاستخدام الـ API، أكمل هذه الخطوة.')),
    (('Open Your apps', 'افتح صفحة تطبيقاتك'),
     ('Choose New Application. If you already have an app for this use, open it and skip to step 4.',
      'من صفحة Your apps اضغط New Application. إذا سبق أن أنشأت تطبيقًا لهذا الاستخدام، افتحه وانتقل إلى الخطوة الرابعة.')),
    (('Register the application', 'أدخل بيانات التطبيق'),
     ('Read the API guidelines. Only proceed if your use meets them. Enter a name and describe how you will use the photos, then submit the form. If unsure, ask api@unsplash.com before continuing.',
      'اقرأ قواعد استخدام الصور. تابع فقط إذا كان استخدامك يوافقها. اكتب اسم التطبيق واشرح كيف ستستخدم الصور، ثم أرسل النموذج. إذا لم تكن متأكدًا، اسأل api@unsplash.com أولًا.')),
    (('Copy only the Access Key', 'انسخ قيمة Access Key فقط'),
     ('Open your application and find Keys. Copy the value beside Access Key. Leave Secret Key and Application ID alone. Never share a screenshot of your keys.',
      'افتح التطبيق وابحث عن قسم Keys. انسخ القيمة بجوار Access Key فقط. لا تنسخ Secret Key أو Application ID، ولا تشارك صورة لصفحة المفاتيح.')),
    (('Save the key in MarkSpace', 'احفظ المفتاح في MarkSpace'),
     ('Go to Settings → Backgrounds → Explore wallpapers. Select Unsplash, paste the value into Unsplash Access Key and click Save key. If photos appear, you’re done. Otherwise try one search and check the remaining requests.',
      'افتح الإعدادات ثم «الخلفيات» ثم «استكشاف الخلفيات». اختر Unsplash والصق القيمة في خانة Unsplash Access Key واضغط «حفظ المفتاح». إذا ظهرت الصور فقد انتهيت. وإلا جرّب بحثًا واحدًا وراجع عدد الطلبات المتبقية.')),
]

def render(lang, prose):
    ar = lang == 'ar'
    def t(en, arabic): return arabic if ar else en
    def link(url, label):
        return f'<a href="{url}" target="_blank" rel="noopener noreferrer">{label} ↗</a>'
    def shot(src, label):
        return f'''<figure><a class="zoom" href="{src}" aria-label="{t('Enlarge','تكبير')} · {label}">
<img src="{src}" alt="{label}" loading="lazy"><span>⤢</span></a><figcaption>{label}</figcaption></figure>'''
    def diagram(body, caption):
        return f'''<figure><div class="key-example" dir="ltr">{body}</div>
<figcaption>{t('Illustration','رسم توضيحي')} · {caption}</figcaption></figure>'''
    visuals = [
        shot('../assets/unsplash/register.jpg', t('Unsplash developer page','صفحة المطوّرين في Unsplash')),
        diagram('<strong>Your apps</strong><b>＋ New Application</b>', t('Create an application','إنشاء تطبيق')),
        diagram('<strong>Application name</strong><span>My workspace</span><strong>Description</strong><span>Search for photos for my new tab workspace.</span>',
                t('Use your own name and description','اكتب اسمًا ووصفًا يعبّران عن استخدامك الفعلي')),
        diagram('<strong>Keys</strong><b>✓ Access Key　••••••••</b><span>× Secret Key　••••••••</span>',
                t('Only copy the first value shown here','انسخ القيمة المميزة بعلامة صح فقط')),
        shot(f'../assets/v2/unsplash-{lang}.jpg', t('Unsplash Access Key in MarkSpace','خانة مفتاح Unsplash في MarkSpace')),
    ]
    links = [link(DEV, t('Open developer page','افتح صفحة المطوّرين')), link(APPS, 'Your apps'),
             link(RULES, t('Read API guidelines','اقرأ قواعد الاستخدام')), '', '']
    rows = []
    for n, ((heading, text), visual, action) in enumerate(zip(STEPS, visuals, links), 1):
        rows.append(f'''<div class="key-row"><div><h3>{n}. {prose(t(*heading))}</h3>
<p>{prose(t(*text))}</p>{action}</div>{visual}</div>''')
    return f'''<section id="unsplash"><h2>{prose(t(*TITLE))}</h2>
<p>{t('For photos from your device, no key is needed.','لصور جهازك لا تحتاج إلى مفتاح.')} {link(DOCS,t('Official instructions','التعليمات الرسمية'))}</p>
{''.join(rows)}</section>'''
