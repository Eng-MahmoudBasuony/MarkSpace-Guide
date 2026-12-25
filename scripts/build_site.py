"""Build the two static guide pages from shared bilingual content."""
from pathlib import Path
from html import escape
import json
import re
import handbook

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
STORE = 'https://chromewebstore.google.com/detail/markspace/hchbjfgdblmjefgmemealomnbmpnleoa'
RELEASE = json.loads((DOCS / 'release.json').read_text())
if RELEASE.get('channel') != 'published' or not re.fullmatch(r'\d{1,5}(?:\.\d{1,5}){2,3}', RELEASE.get('version', '')):
 raise ValueError('A confirmed store version is required for the public badge.')

def pair(ar,en): return {'ar':ar,'en':en}
def step(ar,en,image,focus=None): return {'title':pair(ar[0],en[0]),'text':pair(ar[1],en[1]),'image':image,'focus':focus}

FEATURES = [
 {'id':'collections','title':pair('اعثر على مراجع المشروع في مكان واحد','Keep project references together'), 'text':pair('ضع التصميم والتوثيق ولوحة المهام في مجلد واحد. اختر غلافًا تميّزه من بين بقية المشاريع.','Keep designs, documentation and your task board in one folder. Give it a cover you can spot among your other projects.'),'short':pair('تنظيم الروابط','Bookmarks'),'image':'workspace','position':'collections','intro':pair('أنشئ مجلدًا ثم احفظ فيه روابط الموضوع نفسه.','Create a folder for each project or topic and keep its useful links together.'), 'steps':[
 step(('أنشئ مجلدًا', 'في «المجموعات والعلامات»، اضغط «إضافة جديد» ثم «مجلد».'),('Create a folder', 'In Collections & bookmarks, click Add new, then Folder.'),'add-menu'),
 step(('اختر مكان المجلد', 'اكتب الاسم وحدّد مكان الحفظ ثم اضغط «إنشاء مجلد».'),('Choose the location', 'Enter a name, select a location and click Create folder.'),'create-folder'),
 step(('أضف رابطًا إلى المجلد', 'افتح المجلد واضغط «إضافة جديد» ثم «رابط». أدخل عنوان الصفحة واحفظه.'),('Add a link to the folder', 'Open the folder, click Add new, select Link, enter the URL and save.'),'workspace')],
 'extra':pair('تُحفظ التغييرات في علامات Chrome. راجع اسم المجلد قبل حذف أي محتوى.','Changes are saved in Chrome bookmarks. Check the folder name before deleting any content.')},
 {'id':'quick','title':pair('افتح موقعك اليومي بنقرة واحدة','Open a daily site in one click'), 'text':pair('ثبّت رابطًا أو مجلدًا في الوصول السريع. يبقى الأصل في مكانه حتى لو أزلت الاختصار.','Pin a link or folder to Quick Access. Removing the shortcut leaves the original in its folder.'),'short':pair('الوصول السريع','Quick Access'),'image':'workspace','position':'quick','intro':pair('ثبّت رابطًا أو مجلدًا لتفتحه من صفحة التبويب الجديد دون تغيير مكانه.','Choose existing bookmarks or create a new link. Pinning gives you a shortcut without moving the bookmark.'),'steps':[
 step(('افتح قائمة الوصول السريع', 'اضغط «إضافة جديد» بجوار «الوصول السريع».'),('Open the shortcut picker', 'Click Add new beside Quick Access.'),'workspace',[6,25,88,8]),
 step(('ثبّت موقعًا', 'اضغط على رابط محفوظ لتثبيته. لإضافة موقع جديد، اختر «إنشاء رابط وتثبيته».'),('Pin a site', 'Click a saved bookmark to pin it. For a new site, select Create and pin a link.'),'quick-picker'),
 step(('تحقّق من الاختصار', 'ستجد الاختصار في المجموعة الحالية. لإنشاء مجموعة أخرى اضغط علامة الجمع.'),('Find your shortcut', 'Look in the current group for the shortcut. Click the plus sign to create another group.'),'workspace',[6,25,88,18])],
 'extra':pair('إزالة التثبيت أو حذف مجموعة الوصول السريع لا يحذف العلامة الأصلية. ترتيب كل مجموعة مستقل.','Removing a pin or deleting a Quick Access group does not delete its original bookmark. Each group has its own order.')},
 {'id':'sessions','title':pair('أغلق التبويبات دون أن تفقد طريق العودة','Close your tabs without losing your place'), 'text':pair('احفظ صفحات البحث في جلسة باسم المشروع. غدًا، اختر منها ما تحتاجه فقط. احفظ أي تعديلات داخل الصفحات قبل إغلاقها.','Save your research tabs as a named session and reopen just the pages you need tomorrow. Save edits in each page before closing it.'),'short':pair('جلسات العمل','Work sessions'),'image':'sessions','position':'sessions','intro':pair('احفظ عناوين التبويبات المفتوحة لتعود إليها لاحقًا. احفظ أي تعديلات داخل الصفحات قبل إغلاقها.','Starting a project? Keep its design files, references and task board in a named session.'),'steps':[
 step(('اعرض الجلسات المحفوظة', 'اضغط «جلسات العمل» في الشريط العلوي.'),('View saved sessions', 'Click Work sessions in the top bar.'),'workspace'),
 step(('اختر التبويبات المفتوحة', 'اضغط «حفظ التبويبات الحالية». إذا طلب Chrome إذن قراءة التبويبات، فالحفظ يحتاج إلى هذا الإذن.'),('Capture open tabs', 'Click Save current tabs. If Chrome requests access to your tabs, this permission is needed to save them.'),'sessions'),
 step(('احفظ الجلسة', 'اكتب اسمًا للجلسة وحدّد التبويبات المطلوبة ثم اضغط «حفظ الجلسة». ستظل التبويبات مفتوحة.'),('Save the session', 'Name the session, select the tabs and click Save session. The tabs stay open.'),'session-capture'),
 step(('استعد تبويبات محددة', 'اضغط «مراجعة وفتح». حدّد الصفحات ثم اضغط «فتح التبويبات المحددة». يمكنك تخطّي الصفحات المفتوحة بالفعل.'),('Reopen selected tabs', 'Click Review and open, choose the pages and click Open selected tabs. You can skip pages that are already open.'),'session-review')],
 'extra':pair('الجلسات محفوظة حتى بعد فتحها. لمزامنتها، حدّث الأجهزة المتصلة إلى إصدار يدعم الجلسات (0.29.0 أو أحدث).','Opening a session does not delete it. To sync sessions, connected devices need version 0.29.0 or later.')},
 {'id':'search','title':pair('نسيت اسم الصفحة؟ جرّب اسم الموقع','Forgot the page title? Try the site name'), 'text':pair('اكتب جزءًا من العنوان أو النطاق، ثم راجع مسار المجلد لتعرف أي نتيجة تخص مشروعك.','Type part of a title or domain. Use the folder path under each result to find the one that belongs to your project.'),'short':pair('البحث','Search'),'image':'search','position':'search','intro':pair('ابحث في علاماتك بجزء من اسم الصفحة أو عنوانها.','You don’t need to remember where every link lives. Type part of a name or address and check the results.'),'steps':[
 step(('افتح بحث العلامات', 'اضغط Ctrl + K على ويندوز أو ⌘ + K على ماك، أو اضغط زر الاختصار في مربع البحث.'),('Open bookmark search', 'Press Ctrl + K on Windows or ⌘ + K on Mac, or click the shortcut in the search box.'),'workspace',[25,12,50,7]),
 step(('ابحث باسم الموقع', 'اكتب اسم موقع حفظته. يوضّح المسار أسفل النتيجة المجلد الذي يحتويها.'),('Search by site name', 'Type the name of a saved site. Check the folder path under each result.'),'search-results'),
 step(('افتح الصفحة', 'اضغط النتيجة أو حدّدها بالأسهم واضغط Enter. اضغط Esc لإغلاق البحث.'),('Open the page', 'Click a result or select it with the arrow keys and press Enter. Press Esc to close search.'),'search')],
 'extra':pair('للبحث على الإنترنت، اختر محرك بحث من مربع البحث الرئيسي.','This searches saved bookmarks. Web search engines are also available in the main search box.')},
 {'id':'backgrounds','title':pair('اختر خلفية تُبقي روابطك واضحة','Keep your links easy to read'), 'text':pair('جرّب صورة من جهازك. إذا اختفت العناوين بين تفاصيل الصورة، زِد التعتيم قليلًا وراجع المعاينة.','Try a photo from your device. If the details compete with your titles, darken the photo slightly and check the preview.'),'short':pair('الخلفيات','Backgrounds'),'image':'workspace','position':'backgrounds','intro':pair('يمكنك اختيار صورة من جهازك دون حساب أو مفتاح API.','Start with an image from your device. Changing the background needs no account or API key.'),'steps':[
 step(('افتح إعدادات الخلفية', 'اضغط أيقونة الترس ثم اختر «الخلفيات».'),('Open background settings', 'Click the gear icon and choose Backgrounds.'),'workspace',[2,1,3,5]),
 step(('اختر صورة من جهازك', 'اضغط «رفع صورة الخلفية» واختر صورة بصيغة PNG أو JPEG أو WebP ضمن الحجم المسموح به في النافذة.'),('Select a local photo', 'Click Upload background image. Choose a PNG, JPEG or WebP file within the size limit shown.'),'backgrounds'),
 step(('اضبط وضوح الخلفية', 'غيّر السطوع والتعتيم والتمويه حتى تستطيع قراءة النص. تُحفظ التغييرات تلقائيًا.'),('Adjust the background', 'Change brightness, dimming and blur until the text is legible. Changes save automatically.'),'backgrounds'),
 step(('استخدم Pexels اختياريًا', 'إذا كان استخدامك مسموحًا ولديك مفتاح Pexels، افتح «تصفّح الخلفيات» واحفظه في خانة Pexels. راجع شروط الخدمة أدناه.'),('Use Pexels if eligible', 'If your use is permitted, open Browse backgrounds and save your Pexels key in the Pexels field. Review the service notes below.'),'pexels')],
 'extra':pair('لا تشارك مفتاحك أو ملفات النسخ الكاملة. قد تتضمن النسخ والمزامنة المفتاح المحفوظ.','Do not share your key or full backup files. Full backups and sync may include the saved key.')},
 {'id':'sync','title':pair('تابع مشروعك على جهاز آخر','Continue on another device'), 'text':pair('اربط الجهازين بحساب Google نفسه. راجع وقت آخر مزامنة ناجحة قبل أن تعيد إضافة رابط لم يظهر بعد.','Connect both devices to the same Google account. Check the last successful sync before adding a missing link again.'),'short':pair('المزامنة','Sync'),'image':'sync','position':'sync','intro':pair('استخدم حساب Google نفسه على الجهازين. يمكنك العمل محليًا دون حساب.','Use the same Google account on the devices you want to sync. Local use remains available without an account.'),'steps':[
 step(('اربط حساب Google', 'افتح «التخزين والمزامنة» في الإعدادات. اختر Google Drive وتحقق من البريد قبل الربط.'),('Connect a Google account', 'Open Storage & sync in Settings. Choose Google Drive and check the email before connecting.'),'sync'),
 step(('ابدأ المزامنة', 'اضغط «مزامنة الآن». انتظر ظهور وقت آخر مزامنة ناجحة قبل مراجعة الجهاز الآخر.'),('Start syncing', 'Click Sync now. Wait for a successful sync timestamp before checking the other device.'),'sync'),
 step(('حدّد فترة المزامنة', '«مزامنة الآن» تفعّل المزامنة التلقائية أيضًا. اختر الفترة على كل جهاز. إذا ظهر تعارض، قارن النسختين قبل اعتماد التغيير.'),('Set the sync interval', 'Sync now also enables automatic sync. Choose an interval on each device. If a conflict appears, compare both copies before confirming.'),'sync')],
 'extra':pair('تُظهر الصور الإعدادات قبل ربط الحساب. تعمل المزامنة المجدولة أثناء تشغيل Chrome وقد تتأخر بسبب ضعف الاتصال أو سكون الجهاز أو الحاجة لتسجيل الدخول. اختيار نسخة لحل تعارض قد يستبدل المحتوى المتعارض.','Screenshots show where to connect, without a signed-in account. Chrome must be running for scheduled sync. Connectivity, sleep and sign-in can delay it. Resolving a conflict may replace conflicting content.')}
]

ITEM_TYPES = {
 'id':'item-types','title':pair('متى تحتاج مجلدًا أو رابطًا أو ملاحظة؟','Should you save a folder, link or note?'),
 'text':pair('تجهّز لاجتماع؟ اجمع مستنداته في مجلد، واحفظ رابط الاجتماع، واكتب الأسئلة التي تريد طرحها في ملاحظة.','Preparing for a meeting? Group the documents in a folder, save the meeting link and jot down your questions in a note.'),
 'short':pair('أنواع العناصر','Item types'),'image':'item-types','position':'item-types',
 'intro':pair('اختر نوع العنصر الذي تريد إضافته.','The screenshot shows all three together: a project folder, a link to a page, and a note for tasks.'),
 'steps':[
 step(('حدّد ما تريد حفظه', 'اختر مجلدًا لجمع الروابط، أو رابطًا لحفظ صفحة، أو ملاحظة لكتابة نص.'),('Choose what to save', 'Use a folder to group links, a bookmark to save a page or a note to write text.'),'item-types'),
 step(('افتح قائمة الإضافة', 'اضغط «إضافة جديد» في «المجموعات والعلامات» ثم اختر نوع العنصر.'),('Open the menu', 'Click Add new under Collections & bookmarks and select an item type.'),'add-menu'),
 step(('أنشئ مجلدًا', 'اختر «مجلد»، واكتب اسمه وحدّد مكانه ثم اضغط «إنشاء مجلد».'),('Create a folder', 'Select Folder, enter a name, choose a location and click Create folder.'),'create-folder'),
 step(('احفظ رابطًا', 'اختر «رابط»، والصق عنوان الصفحة وحدّد الاسم والمجلد ثم احفظ.'),('Save a bookmark', 'Select Link, paste the URL, enter a name, choose a folder and save.'),'create-link'),
 step(('اكتب ملاحظة', 'اختر «ملاحظة لاصقة». اكتب العنوان والنص وحدّد اللون ومكان الحفظ ثم احفظها.'),('Write a note', 'Select Sticky note. Enter a title and text, choose a colour and location, then save.'),'create-note')],
 'extra':pair('يمكنك حفظ الرابط أو الملاحظة داخل مجلد. لتعديل أي عنصر افتح قائمة ⋯.','Use folders to organize, links to open pages, and notes for text. Links and notes can be saved inside a folder, and items edited from their ⋯ menu.'),
 'choices':[
 {'title':pair('مجلد','Folder'),'text':pair('اجمع جدول الأعمال والمراجع لتفتحها من مكان واحد.','Keep the agenda and references together.'),'action':pair('شاهد كيف تنشئ مجلدًا','See how to create a folder'),'step':2},
 {'title':pair('رابط','Link'),'text':pair('احفظ عنوان الاجتماع لتدخله دون البحث في البريد.','Join the meeting without searching your inbox.'),'action':pair('شاهد كيف تحفظ رابطًا','See how to save a link'),'step':3},
 {'title':pair('ملاحظة لاصقة','Sticky note'),'text':pair('دوّن أسئلتك قبل الاجتماع والمهام المتفق عليها بعده.','Write down questions before the meeting and action items afterward.'),'action':pair('شاهد كيف تكتب ملاحظة','See how to write a note'),'step':4}]
}
GUIDES = [*FEATURES, ITEM_TYPES]

# Topic boundaries keep each illustrated task short and independently selectable.
collection = FEATURES[0]
collection['steps'][2]['image'] = 'item-types'
collection['steps'] += [
 step(('افتح قائمة التعديل', 'اضغط ⋯ على البطاقة. اختر «تعديل الاسم» للمجلد أو «تعديل الرابط» للصفحة.'),('Open the edit menu', 'Click ⋯ on the card. Choose Rename for a folder or Edit link for a bookmark.'),'item-menu'),
 step(('احفظ التعديلات', 'عدّل الاسم أو عنوان الصفحة ثم اضغط «حفظ».'),('Save changes', 'Edit the name or URL, then click Save.'),'edit-item'),
 step(('اختر «نقل»', 'اضغط ⋯ على البطاقة ثم اختر «نقل». سيغيّر هذا مكان العنصر دون إنشاء نسخة.'),('Select Move', 'Click ⋯ on the card and select Move. This changes the location without creating a copy.'),'item-menu'),
 step(('حدّد المجلد الجديد', 'اختر الوجهة واضغط «نقل». ينتقل المجلد بمحتوياته. لا يمكنك نقله داخل نفسه أو أحد مجلداته الفرعية.'),('Choose a destination', 'Select the destination and click Move. Folders move with their contents. You cannot move a folder into itself or a subfolder of itself.'),'move-item'),
 step(('افتح إعدادات المجلد', 'اضغط ⋯ على المجلد واختر «تخصيص». هذا الخيار خاص بالمجلدات.'),('Open folder settings', 'Click ⋯ on a folder and choose Customize. This option is available only for folders.'),'item-menu'),
 step(('غيّر الغلاف', 'اختر لونًا أو تدرّجًا أو صورة من جهازك ثم احفظ. تبقى الروابط كما هي.'),('Change the cover', 'Choose a colour, gradient or local photo and save. The links stay unchanged.'),'folder-cover'),
 step(('راجع ما سيُحذف', 'اضغط ⋯ ثم «حذف». راجع اسم العنصر ومحتوياته قبل التأكيد.'),('Check what will be deleted', 'Click ⋯ and choose Delete. Check the item name and contents before confirming.'),'item-menu'),
 step(('أكّد الحذف أو ألغِه', 'حذف المجلد يحذف محتوياته أيضًا. إذا أردت الاحتفاظ بها، اضغط «إلغاء». احفظ نسخة احتياطية قبل حذف بيانات مهمة.'),('Confirm or cancel', 'Deleting a folder also deletes its contents. Click Cancel to keep them. Back up important data before deleting it.'),'delete-item')
]
TOPICS = {
 'collections': [
  ('choose',pair('أي نوع أختار؟','Which type should I choose?'),[ITEM_TYPES['steps'][0]]),
  ('folder',pair('إنشاء مجلد وإضافة روابط','Create a folder and add links'),collection['steps'][:3]),
  ('link',pair('إضافة رابط','Add a link'),[ITEM_TYPES['steps'][1],ITEM_TYPES['steps'][3],step(('افتح الرابط المحفوظ','افتح المجلد الذي اخترته واضغط اسم الرابط لزيارة الصفحة. لتعديله اضغط ⋯.'),('Find your saved link','Find your link in the folder you chose. Open it to visit the page, or use ⋯ to edit its name or address.'),'item-types')]),
  ('note',pair('كتابة ملاحظة','Write a sticky note'),[ITEM_TYPES['steps'][1],ITEM_TYPES['steps'][4],step(('افتح الملاحظة لتعديلها','اضغط على الملاحظة في مساحة العمل لتعديل النص.'),('See your note in the workspace','Click the note in your workspace to edit its text.'),'item-types')]),
  ('edit',pair('تعديل عنصر','Edit an item'),collection['steps'][3:5]),
  ('move',pair('نقل عنصر','Move an item'),collection['steps'][5:7]),
  ('cover',pair('تغيير غلاف المجلد','Change a folder cover'),collection['steps'][7:9]),
  ('delete',pair('حذف عنصر','Delete an item'),collection['steps'][9:11])],
 'item-types': [('choose',pair('أي نوع أختار؟','Which type should I choose?'),ITEM_TYPES['steps'][:1]),('folder',pair('إضافة مجلد','Add a folder'),[ITEM_TYPES['steps'][1],ITEM_TYPES['steps'][2]]),('link',pair('إضافة رابط','Add a link'),[ITEM_TYPES['steps'][1],ITEM_TYPES['steps'][3],step(('افتح الرابط المحفوظ','افتح المجلد الذي اخترته واضغط اسم الرابط لزيارة الصفحة. لتعديله اضغط ⋯.'),('Find your saved link','Find your link in the folder you chose. Open it to visit the page, or use ⋯ to edit its name or address.'),'item-types')]),('note',pair('كتابة ملاحظة','Write a sticky note'),[ITEM_TYPES['steps'][1],ITEM_TYPES['steps'][4],step(('افتح الملاحظة لتعديلها','اضغط على الملاحظة في مساحة العمل لتعديل النص.'),('See your note in the workspace','Click the note in your workspace to edit its text.'),'item-types')])]
}
for f in FEATURES[1:]:
 ranges = {'quick':[(0,2),(2,3)],'sessions':[(0,3),(3,4)],'search':[(0,2),(2,3)],'backgrounds':[(0,2),(2,3),(3,4)],'sync':[(0,2),(2,3)]}[f['id']]
 TOPICS[f['id']] = [(str(i), f['steps'][a]['title'], f['steps'][a:b]) for i,(a,b) in enumerate(ranges)]

UI = {
 'brandline':pair('روابطك وملاحظاتك ومهامك معًا في كل تبويب جديد.','Your links, notes and tasks together in every new tab.'),
 'title':pair('وقت أقل في البحث.<br>وتركيز أكبر على شغلك.','Less time searching.<br>More focus on your work.'),
 'intro':pair('اجمع روابطك وملاحظاتك ومهامك في تبويب جديد. تعلّم بالصور كيف تحفظ جلسات العمل وتنقل مساحتك بين المتصفحات المدعومة.','Keep links, notes and tasks in every new tab. Follow illustrated steps to save work sessions and move your workspace between supported browsers.'),
 'install':pair('أضف إلى Chrome مجانًا ↗','Add to Chrome — free ↗'), 'installshort':pair('ثبّت مجانًا ↗','Install free ↗'),
 'explore':pair('شوف إزاي تستخدمها ↓','See how it works ↓'),
 'trust':pair('مجانية · تدعم العربية والإنجليزية · الاستخدام المحلي لا يحتاج حسابًا','Free to use · Arabic & English · Local use needs no account'),
 'latest':pair('آخر إصدار','Latest version'),
 'features':pair('شرح بالصور','Illustrated guides'), 'featuresTitle':pair('من أول رابط تحفظه إلى مشروع تعود إليه','From saving one link to reopening a project'),
 'featuresIntro':pair('تفتح الصفحة كل يوم؟ ثبّتها في الوصول السريع. تحتاج عدة صفحات لمهمة واحدة؟ احفظها في جلسة عمل.','Open a page every day? Pin it to Quick Access. Need several pages for one task? Save them as a work session.'),
 'how':pair('شاهد الخطوات','View steps'), 'start':pair('ابدأ الاستخدام','Getting started'),
 'startTitle':pair('أضف اختصارًا لبريدك الإلكتروني','Add a shortcut to your inbox'),
 'faq':pair('أسئلة شائعة','Questions'), 'faqTitle':pair('ما الذي تحتاجه لتبدأ؟ وأين يُحفظ عملك؟','What do you need to start, and where is your work saved?'),
 'cta':pair('ابدأ بموقع تفتحه كل يوم. ثبّته لتجده في كل تبويب جديد.','Start with a site you use every day. Pin it to every new tab.'),
 'copyright':pair('جميع الحقوق محفوظة.','All rights reserved.'), 'creator':pair('تطوير وتصميم','Created by'),
 'support':pair('اطلب المساعدة أو أبلغ عن مشكلة ↗','Get help or report a problem ↗'), 'privacy':pair('سياسة الخصوصية ↗','Privacy policy ↗'),
 'guide':pair('دليل الاستخدام','User guide'), 'links':pair('روابط مفيدة','Useful links'),
 'free':pair('مجانية للاستخدام','Free to use'), 'close':pair('إغلاق','Close'),
 'next':pair('التالي','Next'), 'previous':pair('السابق','Previous'), 'done':pair('العودة إلى الشروحات','Back to guides'),
 'topics':pair('موضوعات الدليل','Guide topics'), 'topicDone':pair('اختار موضوعًا آخر','Choose another topic'),
 'step':pair('الخطوة','Step'), 'of':pair('من','of'),
 'zoom':pair('تكبير الصورة','Enlarge image'), 'zoomHint':pair('اضغط الصورة لتكبيرها','Select the image to enlarge it'),
 'screenshotNote':pair('صور من الإضافة ببيانات تجريبية؛ بدون حساب متصل أو مفتاح حقيقي.','Screenshots use sample data, with no connected account or real API key.'),
 'syncScreenshot':pair('صورة إرشادية لمكان ربط الحساب، وليست نتيجة مزامنة فعلية.','A guide to where you connect an account, not a live sync result.'),
 'skip':pair('انتقل للمحتوى','Skip to content'), 'featurePrev':pair('الميزة السابقة','Previous feature'), 'featureNext':pair('الميزة التالية','Next feature')
}
SUGGESTIONS = {
 'tab':pair('اقترح ميزة','Suggest a feature'),
 'title':pair('ما الخطوة التي تتمنى اختصارها؟','Which step would you like to make easier?'),
 'intro':pair('فكّر في آخر مرة كررت فيها الخطوات نفسها. أخبرنا بما كنت تحاول إنجازه وأين ضاع وقتك.','Think of the last time you repeated the same steps. Tell us what you wanted to finish and where you lost time.'),
 'existing':pair('ابحث عن فكرتك في الاقتراحات ↗','Check whether someone has suggested it ↗'),
 'existingText':pair('وجدت الفكرة نفسها؟ أضف تفاعل 👍 أو اشرح في تعليق كيف ستفيدك.','If you find a match, add a 👍 or leave a comment explaining how it would help you.'),
 'privacy':pair('سيظهر اقتراحك للعامة على GitHub وتحتاج إلى حساب لنشره. احذف أي بريد أو كلمة مرور أو مفتاح خاص، ولا ترفق نسخًا احتياطية.','Suggestions are public on GitHub. You need an account to post. Leave out email addresses, passwords, private keys and backup files.'),
 'expectation':pair('تساعدنا الأمثلة على ترتيب الأولويات. لا نضمن تنفيذ كل اقتراح أو موعدًا محددًا.','Examples help us prioritize requests. We can’t promise a feature or a release date.'),
 'heading':pair('اكتب اقتراحك','Describe your idea'),
 'name':pair('عنوان الفكرة','Idea title'),
 'nameHint':pair('مثال على اقتراح جديد — فتح جلسة العمل بترتيب أحدّده','Example request — Open a saved session in my preferred order'),
 'problem':pair('ماذا تفعل الآن؟','What do you do today?'),
 'problemHint':pair('مثلًا، أفتح جلسة المشروع كل صباح ثم أعيد ترتيب التبويبات يدويًا.','Every morning I open my project session and rearrange the tabs by hand.'),
 'solution':pair('ما النتيجة التي تريدها؟ (اختياري)','What would you like to happen? (optional)'),
 'solutionHint':pair('أتمنى أن تفتح لوحة المهام أولًا، ثم المستندات بالترتيب الذي اخترته.','I’d like my task board first, followed by my documents in the order I chose.'),
 'review':pair('راجع اقتراحك','Review your suggestion'),
 'reviewTitle':pair('هل يوضّح الاقتراح ما تحتاجه؟','Does this describe what you need?'),
 'continue':pair('متابعة إلى GitHub ↗','Continue on GitHub ↗'),
 'finishHint':pair('لم يُرسل شيء بعد. افتح GitHub لمراجعة النص في تبويب جديد، ثم اضغط Create لنشره.','Nothing has been sent yet. Continue to GitHub to check the draft in a new tab, then select Create to post it.'),
 'edit':pair('تعديل الاقتراح','Edit suggestion'),
 'direct':pair('أو اكتب اقتراحك مباشرة على GitHub ↗','Or write directly on GitHub ↗'),
 'formLabel':pair('نموذج اقتراح ميزة','Feature suggestion form'),
 'error':pair('اكتب عنوان الفكرة وصف ما تحاول إنجازه. المسافات وحدها لا تكفي.','Enter a title and describe what you’re trying to do. Spaces alone don’t count.')
}
ISSUES = 'https://github.com/Eng-MahmoudBasuony/MarkSpace-Guide/issues'

FAQ = [
 pair(('هل أستطيع البدء مجانًا دون حساب؟','نعم. افتح تبويبًا جديدًا ونظّم روابطك محليًا. إذا أردت مزامنتها عبر Google Drive، اربط حساب Google. تستخدم المزامنة مساحة من حسابك وتخضع لحدوده.'),('Can I start for free without an account?','Yes. Open a new tab and organise your links locally. To sync through Google Drive, connect a Google account. Sync uses your available storage and is subject to account limits.')),
 pair(('هل أحتاج إلى مفتاح API لتغيير الخلفية؟','يمكنك اختيار صورة من جهازك دون مفتاح. للبحث في مكتبة خارجية، اختر Unsplash أو Pexels واتبع تعليمات الخدمة لإعداد المفتاح عند طلبه. لكل خدمة شروطها وحدودها.'),('Do I need an API key to change my background?','Choose a photo from your device without a key. To search an online library, choose Unsplash or Pexels and follow the setup instructions if prompted for a key. Each service has its own terms and limits.')),
 pair(('لماذا لم تظهر تعديلاتي على الجهاز الآخر بعد؟','تعمل مزامنة Drive على فترات، فقد تتأخر التغييرات. تأكد من ربط الجهازين بالحساب نفسه. تشمل المزامنة العلامات والمجلدات والإعدادات والخلفيات المختارة والجلسات المحفوظة ومجموعات الوصول السريع في الإصدارات الداعمة. مزامنة علامات Chrome خدمة منفصلة.'),('Why haven’t my changes appeared on my other device yet?','Drive sync runs on a schedule. Check that both devices use the same account. Supported versions sync bookmarks, folders, settings, selected backgrounds, saved sessions and Quick Access groups. Chrome bookmark sync is separate.')),
 pair(('أين تُحفظ بياناتي؟','تُحفظ علاماتك في ملف المتصفح وتفضيلاتك على جهازك. إذا فعّلت المزامنة، تُنسخ البيانات المشمولة إلى حسابك في Google Drive. راجع سياسة الخصوصية قبل الربط.'),('Where is my data stored?','Your bookmarks live in your browser profile and your preferences stay on your device. If you enable sync, a copy of the synced data goes to your Google Drive account. Review the privacy policy before connecting.')),
 pair(('كيف أنقل مساحتي إلى متصفح آخر؟','افتح «الاستيراد والتصدير» في الإعدادات وصدّر نسخة احتياطية. استوردها في المتصفح الجديد وراجع المعاينة قبل تطبيق التغييرات. احتفظ بالنسخة في مكان خاص، فقد تشمل صورًا وصوتًا وموقع مواقيت الصلاة ومفتاح Pexels.'),('How do I move my workspace to another browser?','Open Import & export in Settings and export a backup. Import it in the new browser and review the preview before applying changes. Keep backups private. A full backup may include photos, audio, your prayer times location and a Pexels key.')),
 pair(('أين أجد الكود المصدري للإضافة؟','الكود المصدري للإضافة خاص. يمكنك استخدام الإضافة مجانًا والرجوع إلى هذا الدليل للصور والخطوات وسجل الإصدارات.'),('Is the extension source code available?','The extension source code is private. You can use MarkSpace for free and find illustrated instructions and release notes here.')),
 pair(('كيف أساعد فريق الدعم على تكرار المشكلة؟','اذكر اسم المتصفح وإصدار MarkSpace وما فعلته قبل ظهور المشكلة، ثم أضف نص الخطأ. أخفِ البريد والمفاتيح وأي معلومات شخصية من الصور، ولا ترسل ملفات النسخ الاحتياطي.'),('How can I help support reproduce a problem?','Include your browser, MarkSpace version, the steps you took and any error message. Remove email addresses, keys and personal details from screenshots. Never attach a backup.')),
]
START = [
 pair(('ثبّت MarkSpace','اضغط «تثبيت مجاني» ثم «إضافة إلى Chrome» وأكّد التثبيت.'),('Install MarkSpace','Select Install free, then Add to Chrome and confirm.')),
 pair(('افتح تبويبًا جديدًا','في قسم «الوصول السريع»، اضغط «إضافة جديد».'),('Open a new tab','Click Add new in Quick Access.')),
 pair(('أضف بريدك','ابحث عن Gmail واضغط على النتيجة. إذا لم تجده، اختر «إنشاء رابط وتثبيته» وأدخل عنوان بريد الويب مثل https://mail.google.com ثم احفظه.'),('Pin your inbox','Search for Gmail and click the result. If it’s missing, select Create and pin a link, enter the site name and address, such as https://mail.google.com, and save.')),
]

# Keep the dated, detailed provider instructions already reviewed in the guide.
old_ar = (DOCS/'index.html').read_text()
old_en = (DOCS/'en.html').read_text()
provider_cache=ROOT/'scripts/provider-notes.json'
if not provider_cache.exists():
 import re
 notes={}
 for lang,old in [('ar',old_ar),('en',old_en)]:
  bg=old[old.index('<section id="backgrounds">'):old.index('<section id="sync">')]
  notes[lang]=re.search(r'<aside class="notice">[\s\S]*?</aside>',bg).group(0)+re.search(r'<div class="notes">[\s\S]*?</div>',bg).group(0)
 provider_cache.write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
PROVIDER=json.loads(provider_cache.read_text())

SOCIAL_LINKS = (
 '<div class="social-links" dir="ltr">'
 '<a href="https://www.youtube.com/@MBasuony94" target="_blank" rel="noopener noreferrer" aria-label="Mahmoud Basuony on YouTube" title="YouTube">'
 '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8ZM9.6 15.6V8.4l6.2 3.6-6.2 3.6Z"/></svg></a>'
 '<a href="https://www.linkedin.com/in/mbasuony94" target="_blank" rel="noopener noreferrer" aria-label="Mahmoud Basuony on LinkedIn" title="LinkedIn">'
 '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M20.45 0H3.55A3.55 3.55 0 0 0 0 3.55v16.9A3.55 3.55 0 0 0 3.55 24h16.9A3.55 3.55 0 0 0 24 20.45V3.55A3.55 3.55 0 0 0 20.45 0ZM7.1 20.45H3.55V9H7.1v11.45ZM5.33 7.44a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12ZM20.45 20.45H16.9v-5.57c0-1.33-.02-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.36V9h3.41v1.56h.05c.48-.9 1.63-1.85 3.36-1.85 3.59 0 4.27 2.36 4.27 5.43v6.31Z"/></svg></a></div>'
)

for lang in ['ar','en']:
 tr=lambda key:UI[key][lang]
 suggestion=lambda key:SUGGESTIONS[key][lang]
 n=lambda i: str(i).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) if lang=='ar' else str(i)
 captures=json.loads((DOCS/f'assets/steps/{lang}-captures.json').read_text())
 def asset(key):
  if key=='workspace':return f'assets/workspace-photo-{lang}.png'
  return captures[key]['image']
 def feature_image(f):return asset(f['image'])
 slides=['workspace','item-types','collections','sessions','backgrounds','sync']
 # Include a dedicated overview in the carousel, followed by focused feature views.
 showcase=[{'id':'workspace','short':pair('مساحة العمل','Workspace'),'title':pair('ما أول موقع تفتحه كل صباح؟','Which site do you open first each morning?'),'text':pair('ثبّت رابط البريد أو لوحة المهام في الوصول السريع لتفتحه مباشرة من تبويب جديد.','Pin your inbox or task board to Quick Access so you can open it straight from a new tab.'),'image':'workspace','position':'overview'},*[f for id in slides[1:] for f in GUIDES if f['id']==id]]
 cards=''.join(f'''<article class="feature-card"><div class="card-copy"><span class="card-number">{n(f'{i:02d}')}</span><h3>{escape(f['title'][lang])}</h3><p>{escape(f['text'][lang])}</p></div><a class="card-picture {f['position']}" href="#guide-{f['id']}" data-guide="{f['id']}" aria-label="{escape(f['title'][lang])}"><img src="{feature_image(f)}" loading="lazy" width="1440" height="960" alt="{escape(f['title'][lang])}"></a><div class="card-foot"><a class="guide-button" href="#guide-{f['id']}" data-guide="{f['id']}">{tr('how')} <span aria-hidden="true">{'←' if lang=='ar' else '→'}</span></a></div></article>''' for i,f in enumerate(FEATURES,1))
 fallback=''.join(f'''<details id="guide-{f['id']}" class="fallback-guide"><summary>{escape(f['title'][lang])} — {tr('how')}</summary><p>{escape(f['intro'][lang])}</p>{''.join(f'<section><h3>{escape(title[lang])}</h3><ol>'+''.join(f'<li><h4>{escape(item["title"][lang])}</h4><p>{escape(item["text"][lang])}</p><a href="{asset(item["image"])}"><img src="{asset(item["image"])}" alt="{escape(item["title"][lang])}" width="1440" height="960" loading="lazy"></a></li>' for item in steps)+'</ol></section>' for _,title,steps in TOPICS[f['id']])}<p>{escape(f['extra'][lang])}</p>{PROVIDER[lang] if f['id']=='backgrounds' else ''}</details>''' for f in GUIDES)
 serialized={'lang':lang,'ui':{k:v[lang] for k,v in UI.items()},'features':[], 'slides':[]}
 for f in GUIDES:
  guide={'id':f['id'],'title':f['title'][lang],'intro':f['intro'][lang],'extra':f['extra'][lang],'steps':[]}
  for s in f['steps']:
   c=captures.get(s['image'],{})
   focus=s.get('focus') or c.get('focus')
   if f['id']=='backgrounds' and s['image']=='workspace' and lang=='en':focus=[95,1,3,5]
   if s['image']=='backgrounds':focus=None
   if f['id']=='sessions' and s['image']=='workspace':focus=captures['workspace']['focus']
   if f['id']=='collections' and s['image']=='workspace':focus=None
   if s['image']=='sync':focus=None
   guide['steps'].append({'title':s['title'][lang],'text':s['text'][lang],'image':asset(s['image']),'focus':focus})
  guide['topics'] = []
  for topic_id, title, steps in TOPICS[f['id']]:
   topic_steps=[]
   for item in steps:
    c=captures.get(item['image'],{})
    topic_steps.append({'title':item['title'][lang],'text':item['text'][lang],'image':asset(item['image']),'focus':item.get('focus') or c.get('focus')})
   guide['topics'].append({'id':topic_id,'title':title[lang],'steps':topic_steps})
  serialized['features'].append(guide)
 for f in showcase:
  serialized['slides'].append({'id':f['id'],'tab':f['short'][lang],'title':f['title'][lang],'text':f['text'][lang],'image':feature_image(f),'position':f['position'],'guide':'quick' if f['id']=='workspace' else f['id'],'choices':[{k:(v[lang] if isinstance(v,dict) else v) for k,v in c.items()} for c in f.get('choices',[])]})
 (DOCS/f'content-{lang}.json').write_text(json.dumps(serialized,ensure_ascii=False,indent=2)+'\n')
 tabs=''.join(f'<button type="button" role="tab" id="slide-tab-{i}" aria-controls="slide-panel" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}" data-slide="{i}">{escape(f["short"][lang])}</button>' for i,f in enumerate(showcase))
 first=serialized['slides'][0]
 html=f'''<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{escape(UI['intro'][lang],quote=True)}"><title>MarkSpace — {'دليل الاستخدام' if lang=='ar' else 'User guide'}</title><link rel="icon" href="assets/markspace.png"><link rel="stylesheet" href="style.css?v=20261201-suggestions"><meta property="og:title" content="MarkSpace — {tr('guide')}"><meta property="og:image" content="https://eng-mahmoudbasuony.github.io/MarkSpace-Guide/assets/v2/workspace-{lang}.jpg"><link rel="stylesheet" href="landing.css"><link rel="stylesheet" href="glass.css"><script src="theme.js"></script><script src="site.js?v=20261224-direct" defer></script></head><body>
<a class="skip-link" href="#main">{tr('skip')}</a><header class="topbar"><nav aria-label="{'التنقل الرئيسي' if lang=='ar' else 'Main navigation'}"><div class="brand-block"><a href="#" class="brand"><img src="assets/markspace.png" width="44" height="44" alt=""><span dir="ltr">MarkSpace</span></a><a class="release-badge" href="{STORE}" title="{tr('latest')}"><span class="release-dot" aria-hidden="true"></span><span>{tr('latest')}</span><bdi class="release-version">{RELEASE['version']}</bdi></a></div><div class="nav-links"><a href="#handbook">{tr('guide')}</a><a href="#start">{tr('start')}</a><a href="#faq">{tr('faq')}</a><a href="#suggestions">{suggestion('tab')}</a></div><div class="header-actions"><button data-theme aria-label="{'تغيير المظهر' if lang=='ar' else 'Change theme'}">◐</button><a class="language" href="{'en.html' if lang=='ar' else 'index.html'}" lang="{'en' if lang=='ar' else 'ar'}">{'English' if lang=='ar' else 'عربي'}</a><a class="button primary small" href="{STORE}">{tr('installshort')}</a></div></nav></header>
<main id="main"><section class="welcome"><div><p class="section-label">MarkSpace　/　{'دليل الاستخدام' if lang=='ar' else 'Illustrated guide'}</p>
<h1>{'متصفحك. <br>مساحة عملك. <br>بطريقتك.' if lang=='ar' else 'Your browser. <br>Your workspace. <br>Your way.'}</h1>
<p>{'حوّل كل تبويب جديد إلى مساحة عمل تجمع روابطك ومشاريعك وملاحظاتك ومهامك وأدوات التركيز. صمّمها بما يناسبك، واحتفظ بها معك عند الانتقال بين أجهزتك ومتصفحاتك المدعومة، مع تحكّمك في بياناتك وخصوصيتك.' if lang=='ar' else 'Turn every new tab into a personal workspace for your bookmarks, projects, notes, tasks, and focus tools. Make it yours, take it across supported browsers and devices, and stay in control of your data.'}</p>
<div class="hero-actions"><a class="button primary" href="{lang}/start.html">{'ابدأ من هنا' if lang=='ar' else 'Get started'}</a><a class="button secondary" href="#handbook">{'كل المواضيع' if lang=='ar' else 'Browse all topics'}</a><a hidden id="continue-guide">{'تابع القراءة' if lang=='ar' else 'Continue reading'} · </a></div>
{handbook.pending_notice(lang)}<p class="trust">{tr('trust')}</p></div><a class="cover" href="{lang}/workspace.html"><img src="assets/v2/workspace-{lang}.jpg" alt="{'استكشف مساحة العمل' if lang=='ar' else 'Explore the workspace'}"></a></section>
{handbook.build(lang,STORE)}
<section class="hero"><h2>{'شاهد كيف تبدأ يومك في تبويب جديد' if lang=='ar' else 'See how a new tab can start your day'}</h2><p>{'اختر مهمة ثم افتح الخطوات لتجربتها. تعرض بعض الجولات واجهة أقدم، وستجد الصور الحالية في الدليل أعلاه.' if lang=='ar' else 'Choose a task and open its steps to follow along. Some tours show earlier versions. The guides above show the current interface.'}</p>
<div class="showcase" aria-label="{tr('features')}"><div class="browser-bar" aria-hidden="true"><span>● ● ●</span><span>MarkSpace / New tab</span><span>＋</span></div><div id="slide-panel" role="tabpanel" aria-labelledby="slide-tab-0" tabindex="0"><div class="showcase-screen overview"><img id="slide-image" src="{first['image']}" alt="{escape(first['title'])}" width="1440" height="960" fetchpriority="high"><button class="slide-arrow previous" type="button" aria-label="{tr('featurePrev')}"><span aria-hidden="true">‹</span></button><button class="slide-arrow next" type="button" aria-label="{tr('featureNext')}"><span aria-hidden="true">›</span></button><span class="slide-count" dir="ltr" aria-live="polite">01 / {len(showcase):02d}</span></div></div><div class="showcase-tabs" role="tablist" aria-label="{tr('features')}">{tabs}</div><div id="slide-choices" class="slide-choices" hidden></div><div class="showcase-description"><div><h2 id="slide-title">{escape(first['title'])}</h2><p id="slide-text">{escape(first['text'])}</p></div><a id="slide-guide" class="button dark" href="#guide-quick" data-guide="quick">{tr('how')} {'←' if lang=='ar' else '→'}</a></div></div><p class="image-note">{tr('screenshotNote')}</p></section>
<section id="features"><div class="section-heading"><p class="section-label">{tr('features')}</p><h2>{tr('featuresTitle')}</h2><p>{tr('featuresIntro')}</p></div><div class="feature-grid">{cards}</div></section>
<section id="start"><div class="section-heading"><p class="section-label">{tr('start')}</p><h2>{tr('startTitle')}</h2></div><ol class="start-steps">{''.join(f'<li><span class="number">{n(i)}</span><h3>{escape(s[lang][0])}</h3><p>{escape(s[lang][1])}</p></li>' for i,s in enumerate(START,1))}</ol></section>
<section id="faq"><div class="section-heading"><h2>{tr('faqTitle')}</h2></div><div class="faq">{''.join(f'<details><summary>{escape(f[lang][0])}</summary><p>{escape(f[lang][1])}</p></details>' for f in FAQ)}</div></section>
<section id="suggestions" aria-labelledby="suggestions-title"><div class="suggestion-layout"><div class="suggestion-intro"><p class="section-label">{suggestion('tab')}</p><h2 id="suggestions-title">{suggestion('title')}</h2><p>{suggestion('intro')}</p><a class="button secondary" href="{ISSUES}?q=is%3Aissue%20%5BFeature%5D" target="_blank" rel="noopener noreferrer">{suggestion('existing')}</a><p class="suggestion-tip">{suggestion('existingText')}</p><p class="suggestion-expectation">{suggestion('expectation')}</p></div><div class="suggestion-card"><form id="suggestion-form" aria-label="{suggestion('formLabel')}"><h3>{suggestion('heading')}</h3><label for="idea-title">{suggestion('name')}</label><input id="idea-title" name="title" type="text" maxlength="80" required aria-describedby="idea-title-hint"><small id="idea-title-hint">{suggestion('nameHint')}</small><label for="idea-problem">{suggestion('problem')}</label><textarea id="idea-problem" name="problem" rows="3" maxlength="280" required aria-describedby="idea-problem-hint"></textarea><small id="idea-problem-hint">{suggestion('problemHint')}</small><label for="idea-solution">{suggestion('solution')}</label><textarea id="idea-solution" name="solution" rows="3" maxlength="280" aria-describedby="idea-solution-hint"></textarea><small id="idea-solution-hint">{suggestion('solutionHint')}</small><p id="suggestion-error" role="alert" hidden>{suggestion('error')}</p><button class="button primary" type="submit">{suggestion('review')}</button></form><div id="suggestion-preview" hidden><h3 id="suggestion-review-title" tabindex="-1">{suggestion('reviewTitle')}</h3><h4 id="suggestion-preview-title" dir="auto"></h4><p id="suggestion-preview-problem" dir="auto"></p><p id="suggestion-preview-solution" dir="auto"></p><p>{suggestion('finishHint')}</p><div class="suggestion-actions"><a id="send-suggestion" class="button primary" target="_blank" rel="noopener noreferrer">{suggestion('continue')}</a><button id="edit-suggestion" class="button secondary" type="button">{suggestion('edit')}</button></div></div><p class="suggestion-privacy">{suggestion('privacy')}</p><a href="{ISSUES}/new?template=feature-request.yml" target="_blank" rel="noopener noreferrer">{suggestion('direct')}</a></div></div></section>
<section class="cta"><h2>{tr('cta')}</h2><a class="button primary" href="{STORE}">{tr('install')}</a></section>
<section class="fallback-guides" aria-label="{tr('guide')}">{fallback}</section>
<footer class="site-footer"><img class="footer-watermark" src="assets/mahmoud-basuony.png" alt="" width="350" height="350" loading="lazy"><div class="footer-main"><div><a class="brand" href="#"><img src="assets/markspace.png" width="44" height="44" alt=""><span dir="ltr">MarkSpace</span></a><p>{tr('brandline')}</p><div class="footer-links"><a href="#handbook">{tr('guide')}</a><a href="https://basuony.com/markspace/">{tr('support')}</a><a href="https://basuony.com/markspace/privacy/">{tr('privacy')}</a></div></div><div class="signature"><img src="assets/mahmoud-basuony.png" alt="Mahmoud Basuony — Software Engineer" width="120" height="120" loading="lazy"><div><small>{tr('creator')}</small><b dir="ltr">Mahmoud Basuony</b>{SOCIAL_LINKS}</div></div></div><div class="footer-bottom"><span>© 2026 <bdi>Mahmoud Basuony.</bdi> {tr('copyright')}</span><span>MarkSpace · {tr('free')}</span></div></footer></main>
<dialog id="guide-dialog" aria-labelledby="guide-title"><div class="dialog-header"><span id="guide-breadcrumb"></span><button class="icon-button close-guide" aria-label="{tr('close')}" type="button">×</button></div><div class="guide-layout"><aside class="guide-topic-panel"><button id="toggle-topics" class="button secondary" type="button" aria-expanded="false" aria-controls="guide-topics">{tr('topics')}</button><h3 class="topics-label">{tr('topics')}</h3><nav id="guide-topics" aria-label="{tr('topics')}"></nav></aside><div class="guide-scroll"><div class="guide-heading"><h2 id="guide-title"></h2><span id="step-count" class="step-count"></span></div><p id="guide-intro"></p><h3 id="topic-title" tabindex="-1"></h3><div id="type-comparison" class="type-comparison" hidden></div><div id="step-progress" class="step-progress" role="group" aria-label="{tr('step')}"></div><div class="guide-stage"><button id="zoom-step" type="button" aria-label="{tr('zoom')}"><img id="step-image" alt="" width="1440" height="960"><span id="focus-box" aria-hidden="true"><span id="focus-number"></span></span><span id="focus-callout" hidden></span><span class="zoom-label">⊕ {tr('zoomHint')}</span></button></div><div class="step-instruction"><h3 id="step-title"></h3><p id="step-text"></p></div><p class="image-note" id="step-image-note"></p><aside id="guide-extra"></aside><div id="provider-notes" hidden>{PROVIDER[lang]}</div></div></div><div class="dialog-footer"><button class="button secondary" id="previous-step" type="button">{tr('previous')}</button><span id="next-hint"></span><button class="button primary" id="next-step" type="button">{tr('next')}</button></div></dialog>
<dialog id="image-dialog" aria-label="{tr('zoom')}"><button class="icon-button close-image" aria-label="{tr('close')}" type="button">×</button><div class="image-scroll"><img id="enlarged-image" alt=""></div></dialog>
</body></html>'''
 (DOCS/('index.html' if lang=='ar' else 'en.html')).write_text(html)
print('Built Arabic and English guide pages and shared content files.')
