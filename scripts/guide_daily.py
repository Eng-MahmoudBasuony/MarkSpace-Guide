"""Everyday MarkSpace workflows, in matching English and Arabic editions."""

topics = []

def add(slug, en, ar):
    topics.append(dict(id=slug, en=en, ar=ar))

add("start", [
    "Install MarkSpace and add your first shortcut", "Add a site you use often, such as Gmail, so you can open it from any new tab. You don’t need a MarkSpace account.", "Chrome Web Store → Add to Chrome",
    [["MarkSpace in a new tab", "Open the store link above, select Add to Chrome and confirm. Open a new tab. If you already see MarkSpace, go to step 2."],
     ["The Add new button in Quick Access", "Find Quick Access in the new tab. Click Add new next to that heading. The button under Collections & bookmarks opens a different menu."],
     ["The bookmark search and Create and pin a link button", "Type Gmail in the search box. If you’ve already saved it, click the result to pin it. Otherwise, choose Create and pin a link."],
     ["A new link with a name and web address", "If you chose to create a link, enter Gmail as the name and https://mail.google.com as the address, then save it. If you selected a bookmark, skip this step."]],
    [],
    "Open another new tab. Click Gmail under Quick Access to open your inbox.",
    "If Gmail is marked Pinned, close the window. The shortcut is already in the current Quick Access group."
], [
    "ثبّت MarkSpace وأضف أول اختصار", "ستضيف اختصارًا لبريدك الإلكتروني لتفتحه من أي تبويب جديد. سنستخدم Gmail كمثال. لا تحتاج إلى حساب في MarkSpace.", "متجر Chrome الإلكتروني ← إضافة إلى Chrome",
    [["مساحة العمل عند فتح تبويب جديد", "افتح رابط المتجر أعلاه، واضغط «إضافة إلى Chrome» وأكّد التثبيت. افتح تبويبًا جديدًا. إذا كانت مساحة MarkSpace تظهر لديك بالفعل، انتقل إلى الخطوة الثانية."],
     ["زر «إضافة جديد» في قسم «الوصول السريع»", "ابحث عن قسم «الوصول السريع» في التبويب الجديد. اضغط «إضافة جديد» بجوار اسم القسم. يوجد زر بالاسم نفسه تحت «المجموعات والعلامات» وله وظيفة أخرى."],
     ["حقل البحث وزر «إنشاء رابط وتثبيته»", "اكتب Gmail في حقل البحث. إذا ظهر ضمن الروابط المحفوظة، اضغط عليه لتثبيته. إذا لم يظهر، اختر «إنشاء رابط وتثبيته»."],
     ["خانات اسم الرابط وعنوانه", "إذا اخترت إنشاء رابط، اكتب Gmail في خانة الاسم واكتب https://mail.google.com في خانة العنوان، ثم احفظ الرابط. تخطَّ هذه الخطوة إذا اخترت رابطًا محفوظًا."]],
    [],
    "افتح تبويبًا جديدًا آخر. ستجد Gmail في «الوصول السريع». اضغط عليه لفتح بريدك.",
    "إذا وجدت كلمة «مثبّت» بجوار Gmail، أغلق النافذة. الاختصار موجود بالفعل في مجموعة الوصول السريع الحالية."
])
add("workspace", [
    "Navigate your workspace", "Choose which folder opens first and where new bookmarks are saved. They can be different folders.", "Workspace → Home · Settings → Bookmarks",
    [["Pick a starting point", "In Settings, open Bookmarks and choose an existing home folder. Click Home in the workspace to open it."],
     ["Choose a filing destination", "Choose the default folder for new bookmarks. Its name appears in the folder field when you add a link."],
     ["Follow the path", "Open a subfolder. Click the parent folder’s name in the path above the cards to go back."]],
    [["Current tab", "Open a bookmark in place of the workspace."], ["New tab", "Keep the workspace available while reading a link."], ["Cards or list", "Use cards to recognize covers or a list to scan more names."]],
    '',
    "If a new link seems to disappear, search for its title and check the folder path under the result."
], [
    "تنقّل في مساحة العمل", "اختر المجلد الذي يظهر عند فتح مساحة العمل، والمجلد الذي تُحفظ فيه الروابط الجديدة. يمكن أن يكونا مختلفين.", "مساحة العمل ← الرئيسية · الإعدادات ← العلامات",
    [["اختر نقطة البداية", "افتح «الإعدادات» ثم «العلامات». اختر مجلدًا موجودًا ليكون المجلد الرئيسي. اضغط «الرئيسية» في مساحة العمل لفتحه."],
     ["حدّد مكان الحفظ", "اختر المجلد الافتراضي لحفظ العلامات الجديدة. عند إضافة رابط، سيظهر اسم هذا المجلد في خانة الحفظ."],
     ["اتبع المسار", "افتح مجلدًا فرعيًا. للرجوع إلى المجلد السابق، اضغط اسمه في المسار أعلى الصفحة."]],
    [["التبويب الحالي", "يفتح الرابط مكان مساحة العمل."], ["تبويب جديد", "تبقى مساحة العمل مفتوحة أثناء قراءة الرابط."], ["بطاقات أو قائمة", "تساعدك الأغلفة على تمييز البطاقات، وتعرض القائمة أسماء أكثر."]],
    '',
    "إذا لم تجد رابطًا أضفته، ابحث بعنوانه وراجع مسار المجلد أسفل النتيجة."
])
add("collections", [
    "Organize bookmarks and collections", "Create a folder, drag a bookmark into it and check that the link appears inside.", "Workspace → Collections & bookmarks → Add new",
    [["Create a folder", "Under Collections & bookmarks, click Add new, select Folder and save it as References."],
     ["Save a page", "Choose a link beside the folder. If there are none, click Add new, select Link, enter a name and URL and save."],
     ["Move a card", "Drag the link by the dots on its card. Release it when the References folder lights up. Check the destination before confirming."],
     ["Verify the result", "Open References. Check that the link appears there once."]],
    [["Reorder", "Drop between cards to change their order."], ["Move up", "Use Home or a parent folder as the destination to move out of a nested folder."], ["Edit", "Open the card menu to correct a link or change its location."]],
    "A move changes the browser bookmark itself. If you only need another way to reach it, pin it in Quick Access.",
    "If the cards start rearranging, keep holding the handle and move closer to the destination until its border appears."
], [
    "نظّم المجموعات والعلامات", "أنشئ مجلدًا وانقل إليه رابطًا بالسحب، ثم افتح المجلد لتتأكد من وصول الرابط.", "مساحة العمل ← المجموعات والعلامات ← إضافة جديد",
    [["أنشئ مجلدًا", "في «المجموعات والعلامات»، اضغط «إضافة جديد» ثم «مجلد». اكتب «المراجع» واحفظه."],
     ["احفظ صفحة", "اختر رابطًا بجوار المجلد. إذا لم تجد رابطًا، اضغط «إضافة جديد» ثم «رابط» وأدخل الاسم والعنوان واحفظه."],
     ["انقل بطاقة", "اسحب الرابط من النقاط على بطاقته إلى مجلد «المراجع». أفلت الرابط عندما يضيء إطار المجلد، ثم راجع وجهة النقل قبل التأكيد."],
     ["تأكد من النتيجة", "افتح «المراجع». تأكد أن الرابط يظهر مرة واحدة داخل المجلد."]],
    [["إعادة الترتيب", "أفلت البطاقة بين بطاقتين لتغيير موضعها."], ["النقل لأعلى", "استخدم الرئيسية أو المجلد الأب لإخراج عنصر من مجلد فرعي."], ["التعديل", "افتح قائمة البطاقة لتصحيح الرابط أو تغيير موقعه."]],
    "النقل يغيّر مكان العلامة في المتصفح نفسه. إذا أردت الوصول إليها من مكان إضافي، ثبّتها في الوصول السريع.",
    "إذا بدأت البطاقات تتبدّل، استمر في السحب واقترب من المجلد المطلوب حتى يظهر إطاره."
])
add("folders", [
    "Give each folder a distinct look", "Give one folder a different icon or cover so you can spot it among similar folders.", "Folder menu → Customize appearance",
    [["Set the identity", "Click the three dots on the folder card and choose Customize appearance. Change the icon or colour and check the preview."],
     ["Choose a style", "Open Style. Choose Cover to show a photo or Content preview to show the folder’s links."],
     ["Check readability", "If the name is hard to read, reposition or darken the image. Save to update this folder only."]],
    [["Glass folder", "A raised tab gives the card a folder silhouette."], ["Cover", "An image or color fills the card."], ["Content preview", "See a glimpse of saved links on the cover."], ["Simple", "Keep a quiet card without a custom background."]],
    '',
    "If the preview differs from what you expected, check the selected style. Restore the default appearance to start again."
], [
    "ميّز كل مجلد بمظهره", "غيّر أيقونة مجلد واحد أو غلافه لتتعرف عليه بين المجلدات المتشابهة.", "قائمة المجلد ← تخصيص المظهر",
    [["اضبط الهوية", "اضغط النقاط الثلاث على بطاقة المجلد واختر «تخصيص المظهر». غيّر الأيقونة أو اللون وراجع المعاينة."],
     ["اختر النمط", "افتح «النمط». اختر «غلاف» لعرض صورة، أو «معاينة المحتوى» لإظهار روابط المجلد على البطاقة."],
     ["راجع وضوح العنوان", "إذا صعبت قراءة الاسم، حرّك الصورة أو زد التعتيم. احفظ التغييرات لتطبيقها على هذا المجلد فقط."]],
    [["فولدر زجاجي", "لسان علوي يعطي البطاقة شكل المجلد."], ["غلاف", "لون أو صورة تملأ البطاقة."], ["معاينة المحتوى", "لمحة من الروابط المحفوظة على الغلاف."], ["بسيط", "بطاقة هادئة دون خلفية مخصصة."]],
    '',
    "إذا بدت المعاينة مختلفة عما توقعت، راجع النمط المحدد أو اختر «استعادة الشكل الافتراضي» للبدء من جديد."
])
add("quick", [
    "Keep daily links in Quick Access", "Pin a folder to Quick Access to open it directly while keeping it in its original location.", "Workspace → Quick Access → Add new",
    [["Choose a group", "In Quick Access, select a group. To create one, click the plus sign beside the current group name."],
     ["Find a shortcut", "Click Add new and enter an existing folder name. If several match, check the path under each result."],
     ["Pin and arrange", "Click the folder to pin it. Drag its shortcut to change its position in the group."],
     ["Show a link in both places", "Pinned links, including older pins, leave the main collection automatically. To bring a card back on this device, open the shortcut’s ⋯ menu and select Show in collections. Choose Hide from collections to reverse it. Removing the last pin also brings the card back."]],
    [["Create and pin", "Save a new link and add its shortcut in one step."], ["Hide from Collections", "Clear this option when pinning a link to keep its card in the collection. Bookmarks inside a folder stay in that folder."], ["Group display", "Use a selector to save space or keep each group on a separate row."], ["Manage groups", "Rename or remove a group. Removing a group leaves its original browser bookmarks intact."]],
    '',
    "A dimmed item marked Pinned is already in the selected group. Check the active group before creating a second bookmark."
], [
    "ثبّت روابطك اليومية في الوصول السريع", "ثبّت مجلدًا في «الوصول السريع» لتفتحه مباشرةً دون نقله من مكانه.", "مساحة العمل ← الوصول السريع ← إضافة جديد",
    [["اختر المجموعة", "في «الوصول السريع»، اختر المجموعة التي تريدها. لإنشاء مجموعة، اضغط علامة الجمع بجوار اسم المجموعة الحالية."],
     ["ابحث عن اختصار", "اضغط «إضافة جديد» واكتب اسم مجلد محفوظ لديك. إذا تكرّر الاسم، راجع المسار أسفل كل نتيجة."],
     ["ثبّت ورتّب", "اضغط على المجلد لتثبيته. سيظهر اختصاره في المجموعة الحالية. اسحبه لتغيير ترتيبه."],
     ["أظهر الرابط في المكانين", "تختفي بطاقات الروابط المثبّتة من المجموعات تلقائيًا، حتى لو ثبّتّها قبل التحديث. افتح قائمة ⋯ على الاختصار واختر «إظهار في المجموعات» على هذا الجهاز. لإخفائه مجددًا اختر «إخفاء من المجموعات». تعود البطاقة أيضًا عند إلغاء آخر تثبيت."]],
    [["إنشاء رابط وتثبيته", "احفظ الرابط الجديد وأضف اختصاره في خطوة واحدة."], ["إخفاء من المجموعات", "أزل علامة الاختيار أثناء التثبيت لتبقى بطاقة الرابط في المجموعات. تظل الروابط داخل المجلدات في مكانها."], ["عرض المجموعات", "وفّر المساحة بمحدّد المجموعة أو اعرض كل مجموعة في صف مستقل."], ["إدارة المجموعات", "غيّر اسم المجموعة أو احذفها. تبقى العلامات الأصلية محفوظة في المتصفح عند حذف المجموعة."]],
    '',
    "العنصر الباهت المكتوب بجواره «مثبّت» موجود بالفعل في المجموعة الحالية. راجع المجموعة المختارة قبل إنشاء علامة أخرى."
])
add("search", [
    "Find a bookmark or search the web", "Find a saved page by its domain, such as github.com, even if you forgot the page title.", "Workspace → Search · Ctrl + K on Windows · ⌘ + K on Mac",
    [["Open quick search", "Open Search and select Saved bookmarks. Type part of the page title or a domain such as github.com."],
     ["Check the path", "Use the up and down arrows to move between results. The line below each title shows its folder."],
     ["Open a result", "Press Enter to open the selected result or Esc to close search. "],
     ["Search the web", "Click the engine name beside the search box. Choose Brave, for example, and press Enter to open results in a new tab. Switching engines keeps your text and saves your choice."]],
    [["Saved bookmarks", "Find links and folders already saved in your browser."], ["Web search", "Open the search widget’s selector and choose Google, Bing, DuckDuckGo, Brave, Ecosia or Yahoo. Type a query and press Enter to see results in a new tab."]],
    '',
    "Quick search shows up to 60 results. Add a distinctive word to narrow the list. If you see web results, switch back to saved bookmarks."
], [
    "ابحث في العلامات أو على الويب", "إذا نسيت عنوان صفحة حفظتها، ابحث باسم الموقع مثل github.com.", "مساحة العمل ← بحث · Ctrl + K على ويندوز · ⌘ + K على ماك",
    [["افتح البحث السريع", "افتح البحث واختر «العلامات المحفوظة». اكتب جزءًا من عنوان الصفحة أو اسم الموقع مثل github.com."],
     ["راجع المسار", "استخدم السهمين لأعلى ولأسفل للتنقل. يوضح السطر أسفل كل نتيجة المجلد الذي يحتويها."],
     ["افتح النتيجة", "اضغط Enter لفتح النتيجة أو Esc لإغلاق البحث. "],
     ["ابحث على الويب", "اضغط اسم المحرك بجوار حقل البحث واختر Brave مثلًا. سيبقى النص كما كتبته. اضغط Enter لفتح النتائج في تبويب جديد. يتذكّر MarkSpace اختيارك في المرة القادمة."]],
    [["العلامات المحفوظة", "اعثر على روابط ومجلدات محفوظة بالفعل في المتصفح."], ["البحث على الويب", "افتح قائمة ويدجت البحث واختر Google أو Bing أو DuckDuckGo أو Brave أو Ecosia أو Yahoo. اكتب سؤالك واضغط Enter لعرض النتائج في تبويب جديد."]],
    '',
    "يعرض البحث السريع حتى 60 نتيجة. أضف كلمة مميزة لتضييق القائمة. إذا ظهرت نتائج الويب فارجع إلى العلامات المحفوظة."
])
add("sessions", [
    "Save and reopen work sessions", "Save several tabs under one name. Later, reopen the whole group or just the pages you need.", "App bar → Work sessions → Save current tabs",
    [["Select project tabs", "Open Work sessions and click Save current tabs. Select the pages you want to reopen together."],
     ["Name the session", "Enter a name such as Review slides and save. Your tabs stay open. Use the pencil to edit the saved session or the bin to delete it."],
     ["Resume work", "In Work sessions, select the session and choose Review and open. Search by page title or URL. Expand a site to select individual pages or use compact view. With tab access, check the counts before opening. If 30 of 47 selected pages are open, skipping duplicates opens 17. If all are open, the button is disabled."],
     ["Tab access", "A dash in the counts means the check is pending. Click Check open tabs and allow access to see which pages are already open."],
     ["Work sessions widget", "Add Work sessions from the widget library. Hover over a shortened title to read it in full, then choose Resume session."]],
    [["Skip open sites", "Avoid opening another copy of a page already in use."], ["New window", "Keep the selected pages together away from your current tabs."], ["Edit session", "Update the saved selection as the project changes."], ["Delete session", "Remove an obsolete session from your saved list."]],
    "Save work in web apps before closing their tabs. A session reopens addresses and cannot recover unsaved form entries.",
    "If a page is missing, check for duplicate addresses or unsupported browser pages. When reopening, check whether the site is already open."
], [
    "احفظ جلسات العمل واستأنفها", "احفظ مجموعة تبويبات باسم واحد لتفتحها معًا أو تختار بعضها لاحقًا.", "الشريط العلوي ← جلسات العمل ← حفظ التبويبات الحالية",
    [["حدّد تبويبات المشروع", "افتح «جلسات العمل» واضغط «حفظ التبويبات الحالية». حدّد الصفحات التي تريد فتحها معًا لاحقًا."],
     ["سمِّ الجلسة", "اكتب اسمًا للجلسة مثل «مراجعة العرض» واضغط حفظ. ستبقى التبويبات مفتوحة. لتعديل الجلسة المحفوظة اضغط على القلم، ولحذفها اضغط على سلّة المهملات."],
     ["استأنف العمل", "من «جلسات العمل»، اختر الجلسة ثم راجع الصفحات وحدّد ما تريد فتحه. ابحث بالعنوان أو الرابط، ووسّع اسم الموقع لتحديد صفحاته أو اختر العرض المختصر. عند السماح بقراءة التبويبات وتفعيل التخطّي، إذا كانت ٣٠ صفحة من أصل ٤٧ مفتوحة، يفتح الزر ١٧ فقط. إذا كانت كلها مفتوحة يتعطّل الزر."],
     ["إذن التبويبات", "إذا ظهرت شرطة مكان العدد، اضغط «فحص التبويبات المفتوحة» واسمح بقراءة التبويبات لمعرفة الصفحات المفتوحة بالفعل."],
     ["ويدجت جلسات العمل", "أضف «جلسات العمل» من مكتبة الويدجتس. مرّر المؤشر فوق العنوان المختصر لقراءته كاملًا، ثم اضغط «استكمال الجلسة»."]],
    [["تخطّي المواقع المفتوحة", "تجنّب فتح نسخة إضافية من صفحة تعمل عليها بالفعل."], ["نافذة جديدة", "اجمع الصفحات المختارة في نافذة مستقلة عن تبويباتك الحالية."], ["تعديل الجلسة", "حدّث الصفحات المحفوظة مع تطور المشروع."], ["حذف الجلسة", "أزل جلسة انتهى العمل عليها من القائمة المحفوظة."]],
    "احفظ تعديلاتك في تطبيقات الويب قبل إغلاقها. تعيد الجلسة فتح العناوين ولا تستعيد النصوص غير المحفوظة في النماذج.",
    "إذا غابت صفحة، راجع العناوين المكررة وصفحات المتصفح غير المدعومة. عند الاستئناف تأكد أيضًا مما إذا كانت الصفحة مفتوحة بالفعل."
])
add("notes", [
    "Turn sticky notes into tasks", "Create a note in a folder and turn it into a checklist to track your progress.", "Workspace → Add new → Note",
    [["Write a note", "Open the folder, click Add new and choose Note. Enter a title such as Prepare slides. Choose a paper color and switch between lined and plain paper."],
     ["Build a checklist", "Select Checklist. Add Write the introduction and Choose images as separate items. Tick a completed item to update the progress bar."],
     ["Choose today’s work", "Save the checklist. Add Today’s priorities from the widget library and select up to three tasks."],
     ["Timer settings", "Click the alarm clock with a plus beside a task. Choose a preset or enter hours and minutes. Pick a ring or flip digits, choose a reminder, then save the changes and the checklist."],
     ["Ring", "Reopen the checklist and click Start under the task. The ring shows progress beside the remaining time. Pause when you step away."],
     ["Flip digits", "For larger individual digits, click the duration and select the flip style. Elapsed time shows how long you have worked. Remaining time counts down to zero."],
     ["Card shape", "Open Card shape and select one of the four previews. The green check marks your choice. Save the checklist to see the card in the folder."]],
    [["Appearance and size", "Use color to distinguish projects and choose a size that leaves enough space for the checklist."], ["Pin or collapse", "Keep an important note prominent or fold a long one to save space."], ["Move", "Use the note menu to move it to another folder as the project changes."]],
    "Use Focus now for a specific timed task. Choose Pomodoro when you want a cycle of work and breaks.",
    "If a note is missing from the task picker, check that it contains checklist tasks. If Focus now is empty, start a task timer first."
], [
    "حوّل الملاحظات إلى مهام", "أنشئ ملاحظة داخل مجلد، ثم حوّلها إلى قائمة مهام تتابع إنجازها.", "مساحة العمل ← إضافة جديد ← ملاحظة",
    [["اكتب ملاحظة", "افتح المجلد المطلوب. اضغط «إضافة جديد» ثم «ملاحظة». اكتب عنوانًا مثل «تجهيز العرض». اختر لون الورقة وجرّب المظهر المسطّر أو السادة."],
     ["أنشئ قائمة مهام", "اختر «قائمة مهام». أضف «كتابة المقدمة» و«اختيار الصور» كلًّا في سطر. ضع علامة صح عند إنهاء مهمة ليتحدّث شريط التقدم."],
     ["حدّد عمل اليوم", "احفظ القائمة. من مكتبة الويدجتس أضف «أولويات اليوم»، ثم اختر حتى ثلاث مهام من القائمة."],
     ["إعدادات التايمر", "اضغط على المنبّه بعلامة + بجوار المهمة. اختر مدة جاهزة أو أدخل الساعات والدقائق. حدّد شكل العدّاد والتذكير، ثم اضغط «حفظ التغييرات» واحفظ القائمة."],
     ["حلقة ناعمة", "افتح القائمة مجددًا واضغط «ابدأ» أسفل المهمة. تظهر حلقة بجوار الوقت المتبقي. اضغط «إيقاف مؤقت» إذا احتجت إلى التوقف."],
     ["أرقام متقلّبة", "اضغط على مدة المهمة واختر «أرقام متقلّبة» لعرض كل رقم في خانة. يوضح «المنقضي» الوقت الذي قضيته في المهمة، ويعدّ «المتبقي» تنازليًا حتى الصفر."],
     ["شكل البطاقة", "افتح «شكل البطاقة» واختر إحدى المعاينات الأربع. تظهر علامة صح خضراء بجوار اختيارك. احفظ القائمة لترى البطاقة داخل المجلد."]],
    [["المظهر والحجم", "ميّز المشاريع بالألوان واختر حجمًا يتّسع لقائمة المهام."], ["التثبيت والطيّ", "ثبّت الملاحظة المهمة أو اطوِ الملاحظة الطويلة لتوفير المساحة."], ["النقل", "استخدم قائمة الملاحظة لنقلها إلى مجلد آخر مع تطوّر المشروع."]],
    "استخدم «التركيز الآن» لمهمة محددة بوقت، واختر «بومودورو» للتناوب بين العمل والاستراحة.",
    "إذا لم تظهر الملاحظة عند اختيار المهام، فتأكد من احتوائها على قائمة مهام. وإذا كان «التركيز الآن» فارغًا، شغّل مؤقّت مهمة أولًا."
])


add("spaces", [
    "Choose a workspace and add shortcuts", "Keep the same reference folder, link or note handy in two projects. A shortcut opens the original wherever you use it.", "Workspaces → Add new → Add shortcut",
    [["Workspace covers and the search field", "Open Workspaces in the top bar. If your project already has a workspace, find it by name or cover, select it and skip to step 3. Other tabs stay as they are."],
     ["Workspace templates and the blank workspace option", "Choose Explore templates, select a template and click Customize workspace. You can also start with Blank workspace. Name the workspace, review any suggested folders and choose Create workspace."],
     ["Folder, link and note cards with search and filters", "Open your project workspace and stay outside its folders. Choose Add new, then Add shortcut. Search by name or path, or filter by type and source. Select one or more cards and confirm with Add shortcut or Add shortcuts."],
     ["Actions in a workspace card menu", "Open the shortcut’s card menu and choose Remove shortcut. Return to the original location and check that the item still opens."],
     ["Save to shows the workspace name", "To save a new item directly, open a blank workspace and choose Add link or Sticky note. For a regular item, leave Save to set to the workspace. Save and look for the new card. Choose a folder shortcut only if you want to save inside the original folder."]],
    [["Chrome bookmarks", "Creating an empty workspace adds no folder card to Main. New storage folders usually live under Other bookmarks → MarkSpace · Spaces. Recognized storage folders stay out of the cards. Ordinary folders with the same name remain visible. Chrome keeps regular bookmarks if you remove the extension. Export a full backup first to keep your workspace settings and note text."],
     ["Already added", "That item already has a shortcut in this workspace."],
     ["Short windows", "Scroll through the search box, filters and cards together. The add button stays within reach."],
     ["Card actions", "Colored icons help you find an action. Check its name before you act. Renaming a linked folder also changes its original name."]],
    "If you see the Main workspace or the inside of a folder, return to the top level of your project workspace to find Add shortcut.",
    "If another tab changes the workspace before you save, focus moves to the error message. Press Escape, check the latest cards, then reopen Add shortcut and select only the missing items."
], [
    "اختر مساحة عمل وأضف اختصارات", "يمكنك فتح المجلد أو الرابط أو الملاحظة نفسها من مشروعين مختلفين. يفتح الاختصار العنصر الأصلي أينما استخدمته.", "مساحات العمل ← إضافة جديد ← إضافة اختصار",
    [["أغلفة مساحات العمل وحقل البحث", "افتح «مساحات العمل» في الشريط العلوي. إذا كانت لديك مساحة للمشروع، ابحث عنها باسمها أو تعرّف عليها من غلافها، ثم اضغط بطاقتها وانتقل للخطوة الثالثة. تبقى التبويبات الأخرى كما هي."],
     ["قوالب مساحات العمل وخيار المساحة الفارغة", "اضغط «استكشف القوالب»، واختر قالبًا ثم اضغط «تخصيص المساحة». يمكنك أيضًا البدء من «مساحة فارغة». اكتب اسم المساحة وراجع المجلدات المقترحة إن وُجدت ثم اضغط «إنشاء المساحة»."],
     ["بطاقات المجلدات والروابط والملاحظات مع البحث والفلاتر", "افتح مساحة المشروع دون الدخول إلى أي مجلد. اختر «إضافة جديد» ثم «إضافة اختصار». ابحث بالاسم أو المسار أو صفِّ النتائج حسب النوع والمصدر. حدّد بطاقة أو أكثر واضغط «إضافة اختصار» أو «إضافة الاختصارات»."],
     ["الإجراءات في قائمة بطاقة داخل مساحة العمل", "افتح قائمة بطاقة الاختصار واختر «إزالة الاختصار». ارجع إلى مكان العنصر الأصلي وتأكد من إمكان فتحه."],
     ["اسم المساحة في قائمة «الحفظ في»", "افتح مساحة فارغة واختر «إضافة رابط» أو «ملاحظة لاصقة». للعنصر العادي، اترك «الحفظ في» على اسم المساحة واحفظ. ستظهر البطاقة مباشرة. اختر اختصار مجلد فقط إذا أردت الحفظ في المجلد الأصلي."]],
    [["علامات Chrome", "إنشاء مساحة فارغة لا يضيف بطاقة مجلد إلى الرئيسية. تجد مجلدات التخزين الجديدة عادةً في «علامات أخرى» ثم MarkSpace · Spaces. تخفي المساحات مجلدات التخزين المعروفة وتعرض مجلداتك العادية حتى لو تشابهت الأسماء. تبقى العلامات العادية في Chrome بعد إزالة الإضافة. صدّر نسخة احتياطية كاملة قبل الإزالة للاحتفاظ بإعدادات المساحات ونصوص الملاحظات."],
     ["مضاف بالفعل", "للعنصر اختصار موجود في هذه المساحة."],
     ["النوافذ القصيرة", "مرّر حقل البحث والفلاتر والبطاقات معًا. يظل زر الإضافة في متناولك."],
     ["إجراءات البطاقة", "تساعدك الأيقونات الملوّنة على تمييز الإجراءات. راجع اسم الإجراء قبل اختياره. تغيير اسم المجلد المرتبط يغيّر اسمه الأصلي أيضًا."]],
    "إذا كنت في المساحة الرئيسية أو داخل مجلد، انتقل إلى مساحة مشروعك وارجع إلى مستواها الأول لتجد «إضافة اختصار».",
    "إذا تغيّرت المساحة في تبويب آخر قبل الحفظ، ينتقل التركيز إلى رسالة الخطأ. اضغط Escape وراجع أحدث البطاقات، ثم افتح «إضافة اختصار» من جديد واختر العناصر الناقصة فقط."
])
