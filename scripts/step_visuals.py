"""A screenshot or a localized process illustration for each action, in reading order."""
from html import escape


ROWS = """
start
workspace|Install the extension and open a new tab|ثبّت الإضافة وافتح تبويبًا جديدًا
@workspace|Click Add new in Quick Access|اضغط «إضافة جديد» في «الوصول السريع»
picker|Search for Gmail and select it|ابحث عن Gmail واختره
@create-link|If Gmail is missing, add its address|إذا لم تجد Gmail، أضف عنوانه
workspace
bookmarks|Choose a home folder|اختر المجلد الرئيسي
Settings > Bookmarks > Default folder/الإعدادات > العلامات > مجلد الحفظ|Choose where new links go|حدّد أين تُحفظ الروابط الجديدة
manager|Go up one folder without starting over|ارجع مستوى واحدًا دون العودة للبداية
spaces
spaces-switcher|Switch to a project workspace|انتقل إلى مساحة مشروعك
spaces-templates|Start with a template or a blank workspace|ابدأ بقالب أو مساحة فارغة
spaces-shortcuts|Add a folder, link or note as a shortcut|أضف اختصارًا لمجلد أو رابط أو ملاحظة
spaces-menu|Remove a shortcut and keep the original|أزل الاختصار واحتفظ بالأصل
spaces-direct|Save a link or note directly in a workspace|احفظ رابطًا أو ملاحظة داخل المساحة مباشرة
collections
@create-folder|Create a folder called References|أنشئ مجلدًا باسم «المراجع»
@create-link|Choose a link to move|اختر الرابط الذي تريد نقله
Link > Folder outline > Release/الرابط > ظهور الإطار > أفلت الرابط|Wait for the outline before dropping|انتظر ظهور الإطار قبل إفلات الرابط
manager|Check the link appears only once|تأكد أن الرابط موجود مرة واحدة
folders
@item-menu|Change the folder icon or colour|غيّر أيقونة المجلد أو لونه
folders|Choose what the card shows|اختر ما يظهر على البطاقة
@folder-cover|Keep the name clear over the photo|اجعل الاسم واضحًا فوق الصورة
quick
workspace|Select a Quick Access group|اختر مجموعة الوصول السريع
picker|Use the path to pick the right folder|ميّز المجلد الصحيح من مساره
Folder > Pin > Drag/المجلد > تثبيت > سحب|Pin and reorder the folder|ثبّت المجلد وغيّر ترتيب الاختصار
quick-visibility|Show a pinned link in collections|أظهر رابطًا مثبّتًا في المجموعات
search
@search|Find a page by its domain|ابحث باسم الموقع إذا نسيت العنوان
search|Tell similar results apart|ميّز النتائج المتشابهة من مسارها
↑ ↓ > Enter or Esc/↑ ↓ > Enter أو Esc|Open a result or close search|افتح النتيجة أو ارجع إلى عملك
@engines|Select a web engine|اختر محرك البحث
sessions
@session-capture|Save just the tabs for this project|احفظ تبويبات المشروع وحدها
~library|Name and save the session|سمِّ الجلسة واحفظها
@grouped|Reopen only the pages you need|افتح فقط الصفحات التي تحتاجها الآن
~tree|Check tab access|تحقّق من إذن قراءة التبويبات
~resume|Resume from the widget|استأنف من الويدجت
notes
~paper|Create a note in your folder|أنشئ ملاحظة داخل مجلدك
~list|Create a checklist|أنشئ قائمة مهام
widgets|Bring today’s tasks into view|ضع مهام اليوم أمامك
~timer|Choose a timer for this task|اختر مؤقّتًا لهذه المهمة
~ring|Start the countdown|ابدأ العد التنازلي
~running|Read the flip digits|تابع الوقت بالأرقام المتقلّبة
~shapes|Preview the saved card|عاين شكل البطاقة
widgets
widgets|Add two widgets|أضف أداتين من المكتبة
workspace|Place related widgets together|ضع الودجات المرتبطة بجوار بعضها
~list|Pick up to three priorities from your notes|اختر من ملاحظاتك ثلاث أولويات كحد أقصى
Start > Focus now > Pause/ابدأ > التركيز الآن > إيقاف مؤقت|Track time while you work|تابع الوقت أثناء العمل
pomodoro
pomodoro|Choose a timer style|اختر شكل المؤقّت
pomodoro-2|Set focus and break times|حدّد مدة التركيز والاستراحة
pomodoro-3|Tell a break from a new session by sound|ميّز بداية الاستراحة من صوت التنبيه
workspace|Pause and continue without starting over|أوقف المؤقّت مؤقتًا وأكمل من حيث توقفت
calendar
workspace|Select the date|اختر تاريخ الموعد
calendar|Enter the event name and time|أدخل اسم الموعد ووقته
Next month > Today > Agenda/الشهر التالي > اليوم > جدول الأعمال|Switch months or return to today|تنقّل بين الشهور أو عُد إلى اليوم
prayer
prayer|Set your city and time zone|حدّد المدينة والمنطقة الزمنية
Method > Next prayer > Local timetable/طريقة الحساب > الصلاة القادمة > التوقيت المحلي|Compare with your local timetable|قارن الموعد بجدول منطقتك
widgets|See the next prayer beside your plans|اعرض الصلاة القادمة بجوار مواعيدك
Preview > Select prayers > Reminders/معاينة > اختيار الصلوات > التذكيرات|Choose when to hear an alert|اختر متى تسمع التنبيه
appearance
appearance|Select the interface language|اختر لغة الواجهة
workspace|Check menu contrast on your wallpaper|تأكد أن القوائم واضحة فوق خلفيتك
Small > Medium > Large/صغير > متوسط > كبير|Balance card size and visible detail|وازن بين حجم البطاقات ووضوح النص
collections|Make sure names still fit a narrow window|تأكد من وضوح الأسماء عند تضييق النافذة
backgrounds
providers|Start with photos from your device|ابدأ بصور من جهازك
Favorites > Select two > Rotation/المفضلة > اختيار صورتين > التغيير التلقائي|Skip a picture without losing it|استبعد صورة من التغيير دون حذفها
rotation|Set the interval and transition|حدّد متى تتغيّر الخلفية وكيف
Previous > Pause > Next/السابقة > إيقاف مؤقت > التالية|Keep a favorite on screen longer|احتفظ بخلفيتك المفضلة مدة أطول
providers
providers|Choose a photo service|اختر خدمة الصور
unsplash|Find the Unsplash Access Key|اعثر على مفتاح الوصول إلى Unsplash
pexels|Save the key under the correct service|احفظ كل مفتاح في خانة خدمته
Balance > Last update > Search/المتبقي > آخر تحديث > بحث|Check your quota before searching again|راجع الحصة المتبقية قبل تكرار البحث
sync
backup|Back up both devices|احفظ نسخة احتياطية من كل جهاز
sync|Confirm the account on your first device|تأكد من الحساب على الجهاز الأول
Device A > Same account > Device B/الجهاز الأول > نفس الحساب > الجهاز الثاني|Compare changes before accepting them|قارن التغييرات قبل اعتمادها
manager|Test one folder move before moving more|جرّب نقل مجلد واحد قبل نقل الباقي
backups
backup|Back up your current workspace|احفظ نسخة من مساحة العمل الحالية
Backup date > Preview > Missing folder/تاريخ النسخة > المعاينة > المجلد المفقود|Locate the folder before restoring|ابحث عن المجلد في المعاينة أولًا
Original > Separate copy > Compare/الأصل > نسخة مستقلة > مقارنة|Recover a folder alongside your current work|استعد المجلد مع الاحتفاظ بعملك الحالي
manager|Check both old and new links|جرّب رابطًا مستعادًا وآخر حديثًا
browsers
backup|Take a copy before switching browsers|خذ نسخة قبل تغيير المتصفح
New browser > Profile > MarkSpace/المتصفح الجديد > الملف الشخصي > MarkSpace|Install in the profile you’ll use|ثبّت الإضافة في الملف الذي ستستخدمه
Backup > Preview > Import/نسخة احتياطية > معاينة > استيراد|Check what the import will change|راجع ما سيتغيّر قبل الاستيراد
workspace|Compare your shortcuts in both browsers|قارن اختصاراتك في المتصفحين
privacy
Browser > Profile > Workspace/المتصفح > الملف الشخصي > مساحة العمل|Check the active browser profile|تحقّق من الملف الشخصي في المتصفح
sync|See which account receives your data|تحقّق من الحساب الذي يستقبل بياناتك
Extensions > MarkSpace > Site access/الإضافات > MarkSpace > الوصول للمواقع|Review which sites the extension can access|راجع المواقع التي يمكن للإضافة الوصول إليها
private
private-create|Choose Private before entering content|اختر «خاص» قبل كتابة المحتوى
private-visibility|Set a password and choose what stays visible|حدّد كلمة المرور وما يظهر عند القفل
private-cards|Open a locked card or a hidden item|افتح بطاقة مقفلة أو عنصرًا مخفيًا
private-customize|Resize or pin a private folder|غيّر حجم المجلد الخاص أو ثبّته
private-grid|Use the familiar folder controls after unlocking|استخدم أدوات المجلد بعد فتح القفل
private-search|Choose a local filter or a web provider|اختر نوع العنصر أو محرك بحث
troubleshooting
search|Check whether a missing link moved|تأكد إن كان الرابط المفقود قد انتقل
backup|Protect both copies before a repair|احمِ النسختين قبل محاولة الإصلاح
sync|Repeat the same test after sync|أعد الاختبار نفسه بعد المزامنة
releases
releases|Identify the version you actually have|اعرف الإصدار المثبّت لديك
Version > Release notes > Changes/رقم الإصدار > سجل الإصدارات > التغييرات|Find the changes that apply to you|اعرف ما تغيّر منذ إصدارك السابق
spaces-shortcuts|Try an updated feature|جرّب ميزة محدّثة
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
    note = ('لقطة من إصدار سابق' if lang == 'ar' else 'Earlier version') if legacy and source not in {"@grouped","@engines"} else ''
    if source.startswith('~'):
        asset = f'preview-1.40.7/{source[1:]}-{lang}.png'
        note = 'إصدار 1.40.7' if lang == 'ar' else 'Version 1.40.7'
    caption = f'<figcaption>{note}</figcaption>' if note else ''
    return f'''<figure><a class="zoom" href="../assets/{asset}" aria-label="{zoom} · {escape(label)}">
<img src="../assets/{asset}" alt="{escape(label)}" loading="lazy"><span>⤢</span></a>
<span hidden>{prose(label)}</span>{caption}</figure>'''
