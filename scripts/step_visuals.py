"""A screenshot or a localized process illustration for each action, in reading order."""
from html import escape


ROWS = """
start
workspace|Start working without an account|ابدأ العمل دون حساب
collections|Find the folders you already use|اعثر على مجلداتك المعتادة
picker|Keep your project board one click away|افتح لوحة مشروعك بنقرة
sessions|Reopen your research pages together|عُد إلى صفحات البحث معًا
workspace
bookmarks|Open your work folder first|ابدأ يومك من مجلد العمل
Work > Save link > Read later/العمل > حفظ رابط > للقراءة لاحقًا|Choose where new links go|حدّد أين تُحفظ الروابط الجديدة
manager|Go up one folder without starting over|ارجع مستوى واحدًا دون العودة للبداية
collections
@create-folder|Give project references a home|اجمع مراجع المشروع في مجلد
@create-link|Save a page you’ll need again|احفظ صفحة ستحتاجها لاحقًا
Link > Folder outline > Release/الرابط > ظهور الإطار > أفلت الرابط|Wait for the outline before dropping|انتظر ظهور الإطار قبل إفلات الرابط
manager|Check the link appears only once|تأكد أن الرابط موجود مرة واحدة
folders
@item-menu|Make the folder easy to spot|ميّز المجلد من النظرة الأولى
folders|Choose what the card shows|اختر ما يظهر على البطاقة
@folder-cover|Keep the name clear over the photo|اجعل الاسم واضحًا فوق الصورة
quick
workspace|Keep work shortcuts together|اجمع اختصارات العمل في مجموعة
picker|Use the path to pick the right folder|ميّز المجلد الصحيح من مساره
Invoices > Pin > First position/الفواتير > تثبيت > أول المجموعة|Put your most-used shortcut first|ضع الاختصار الأكثر استخدامًا أولًا
search
@search|Find a page by its domain|ابحث باسم الموقع إذا نسيت العنوان
search|Tell similar results apart|ميّز النتائج المتشابهة من مسارها
↑ ↓ > Enter or Esc/↑ ↓ > Enter أو Esc|Open a match or return to work|افتح النتيجة أو ارجع إلى عملك
sessions
@session-capture|Save just the tabs for this project|احفظ تبويبات المشروع وحدها
sessions|Name the next action so you remember it|سمّ الجلسة بما تريد فعله عند العودة
@session-review|Reopen only the pages you need|افتح فقط الصفحات التي تحتاجها الآن
notes
@create-note|Keep the idea beside its references|احتفظ بالفكرة بجوار مراجعها
notes|Turn a presentation into small tasks|قسّم إعداد العرض إلى مهام صغيرة
widgets|Bring today’s tasks into view|ضع مهام اليوم أمامك
Task > Timer > Focus now/المهمة > المؤقّت > التركيز الآن|See how long a task takes|تابع الوقت الذي تستغرقه المهمة
widgets
widgets|Choose what you want to see each morning|اختر ما تراه كل صباح
workspace|Place related widgets together|ضع الودجات المرتبطة بجوار بعضها
notes|Pick up to three priorities from your notes|اختر من ملاحظاتك ثلاث أولويات كحد أقصى
Start > Focus now > Pause/ابدأ > التركيز الآن > إيقاف مؤقت|Track time while you work|تابع الوقت أثناء العمل
pomodoro
pomodoro|Choose a timer you can read at a glance|اختر مؤقّتًا تقرؤه بنظرة
pomodoro-2|Fit the session to your task|اضبط مدة التركيز حسب مهمتك
pomodoro-3|Tell a break from a new session by sound|ميّز بداية الاستراحة من صوت التنبيه
workspace|Pause and continue without starting over|أوقف المؤقّت مؤقتًا وأكمل من حيث توقفت
calendar
workspace|Check the day before scheduling|تأكد من اليوم قبل تحديد الموعد
calendar|Add your review meeting to the agenda|أضف اجتماع المراجعة إلى جدولك
Next month > Today > Agenda/الشهر التالي > اليوم > جدول الأعمال|Return to today after browsing ahead|عُد إلى اليوم بعد تصفّح الأشهر القادمة
prayer
prayer|Match the times to your city|اضبط المواقيت حسب مدينتك
Method > Next prayer > Local timetable/طريقة الحساب > الصلاة القادمة > التوقيت المحلي|Compare with your local timetable|قارن الموعد بجدول منطقتك
widgets|See the next prayer beside your plans|اعرض الصلاة القادمة بجوار مواعيدك
Preview > Select prayers > Reminders/معاينة > اختيار الصلوات > التذكيرات|Choose when to hear an alert|اختر متى تسمع التنبيه
appearance
appearance|Read menus in your preferred language|اقرأ القوائم بلغتك المفضلة
workspace|Check menu contrast on your wallpaper|تأكد أن القوائم واضحة فوق خلفيتك
Small > Medium > Large/صغير > متوسط > كبير|Balance card size and visible detail|وازن بين حجم البطاقات ووضوح النص
collections|Make sure names still fit a narrow window|تأكد من وضوح الأسماء عند تضييق النافذة
backgrounds
providers|Start with photos from your device|ابدأ بصور من جهازك
Favorites > Select two > Rotation/المفضلة > اختيار صورتين > التغيير التلقائي|Skip a picture without losing it|استبعد صورة من التغيير دون حذفها
rotation|Choose how often the scene changes|حدّد متى تتغيّر الخلفية وكيف
Previous > Pause > Next/السابقة > إيقاف مؤقت > التالية|Keep a favorite on screen longer|احتفظ بخلفيتك المفضلة مدة أطول
providers
providers|Pick a source that works for you|اختر مصدر الصور المناسب لك
unsplash|Find the Unsplash Access Key|اعثر على مفتاح الوصول إلى Unsplash
pexels|Match each key to its service|احفظ كل مفتاح في خانة خدمته
Balance > Last update > Search/المتبقي > آخر تحديث > بحث|Check your quota before searching again|راجع الحصة المتبقية قبل تكرار البحث
sync
backup|Give each device its own recovery copy|احتفظ بنسخة مستقلة لكل جهاز
sync|Confirm the account on your first device|تأكد من الحساب على الجهاز الأول
Device A > Same account > Device B/الجهاز الأول > نفس الحساب > الجهاز الثاني|Compare changes before accepting them|قارن التغييرات قبل اعتمادها
manager|Test one folder move before moving more|جرّب نقل مجلد واحد قبل نقل الباقي
backups
backup|Keep a way back to today’s data|احفظ نسخة من بيانات اليوم قبل الاستعادة
Backup date > Preview > Missing folder/تاريخ النسخة > المعاينة > المجلد المفقود|Locate the folder before restoring|ابحث عن المجلد في المعاينة أولًا
Original > Separate copy > Compare/الأصل > نسخة مستقلة > مقارنة|Recover a folder alongside your current work|استعد المجلد مع الاحتفاظ بعملك الحالي
manager|Check both old and new links|جرّب رابطًا مستعادًا وآخر حديثًا
browsers
backup|Take a copy before switching browsers|خذ نسخة قبل تغيير المتصفح
New browser > Profile > MarkSpace/المتصفح الجديد > الملف الشخصي > MarkSpace|Install in the profile you’ll use|ثبّت الإضافة في الملف الذي ستستخدمه
Backup > Preview > Import/نسخة احتياطية > معاينة > استيراد|Check what the import will change|راجع ما سيتغيّر قبل الاستيراد
workspace|Compare your shortcuts in both browsers|قارن اختصاراتك في المتصفحين
privacy
Browser > Profile > Workspace/المتصفح > الملف الشخصي > مساحة العمل|Keep personal notes in your own profile|احفظ ملاحظاتك في ملفك الشخصي
sync|See which account receives your data|تحقّق من الحساب الذي يستقبل بياناتك
Extensions > MarkSpace > Site access/الإضافات > MarkSpace > الوصول للمواقع|Review which sites the extension can access|راجع المواقع التي يمكن للإضافة الوصول إليها
troubleshooting
search|Check whether a missing link moved|تأكد إن كان الرابط المفقود قد انتقل
backup|Protect both copies before a repair|احمِ النسختين قبل محاولة الإصلاح
sync|Repeat the same test after sync|أعد الاختبار نفسه بعد المزامنة
releases
releases|Identify the version you actually have|اعرف الإصدار المثبّت لديك
Version > Release notes > Changes/رقم الإصدار > سجل الإصدارات > التغييرات|Find the changes that apply to you|اعرف ما تغيّر منذ إصدارك السابق
workspace|Try the fix in a fresh tab|جرّب الإصلاح في تبويب جديد
"""

def parse():
    groups = {}
    for row in ROWS.strip().splitlines():
        if '|' not in row:
            steps = groups[row] = []
        else:
            visual, en, ar = row.split('|')
            steps.append((visual, en, ar))
    return groups

STEPS = parse()

def visual_html(source, lang, label, zoom, prose):
    if '>' in source:
        parts = source.split('/')[int(lang == 'ar')].split(' > ')
        arrow = '←' if lang == 'ar' else '→'
        nodes = f'<i aria-hidden="true">{arrow}</i>'.join(f'<b>{prose(part)}</b>' for part in parts)
        return f'<figure class="process"><div>{nodes}</div></figure>'
    legacy = source.startswith('@')
    asset = f'steps/{lang}-{source[1:]}.png' if legacy else f'v2/{source}-{lang}.jpg'
    note = ('لقطة من إصدار سابق' if lang == 'ar' else 'Earlier version') if legacy else ''
    return f'''<figure><a class="zoom" href="../assets/{asset}" aria-label="{zoom} · {escape(label)}">
<img src="../assets/{asset}" alt="{escape(label)}" loading="lazy"><span>⤢</span></a>
<figcaption>{prose(label)}{' · ' + note if note else ''}</figcaption></figure>'''
