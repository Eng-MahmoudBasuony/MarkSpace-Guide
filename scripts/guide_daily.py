"""Everyday MarkSpace workflows, in matching English and Arabic editions."""

topics = []

def add(slug, en, ar):
    topics.append(dict(id=slug, en=en, ar=ar))

add("start", [
    "Set up your first new tab", "Start with a folder you already use. Put one daily link within reach and save a project to reopen tomorrow.", "Chrome Web Store → MarkSpace → Add to Chrome",
    [["Install MarkSpace", "Confirm the installation and open a new tab. You can work locally without signing in."],
     ["Find an existing folder", "Open Collections & bookmarks and choose a folder. Its contents come from the bookmarks in this browser profile."],
     ["Pin a daily link", "In Quick Access, choose Add new and select a saved link such as your project board. Open Home to try the shortcut."],
     ["Save a project", "Open Work sessions → Save current tabs. Select the pages you need, give the session a name and save it. Your tabs stay open."]],
    [["Workspace", "Use cards, shortcuts and widgets for everyday work."], ["Bookmark manager", "Browse the folder tree when you need to organize several links."], ["Settings", "Choose your language, appearance and bookmark preferences."]],
    "Try a small project first. Pin the board you open daily and save the supporting research as a work session.",
    "If the expected bookmarks are missing, check the browser profile and the selected home folder before importing another copy."
], [
    "جهّز أول تبويب جديد", "ابدأ بمجلد تستخدمه بالفعل، وثبّت رابطًا تحتاجه يوميًا، واحفظ صفحات مشروع لتعود إليها غدًا.", "متجر Chrome الإلكتروني ← MarkSpace ← إضافة إلى Chrome",
    [["ثبّت الإضافة", "أكّد التثبيت وافتح تبويبًا جديدًا. يمكنك العمل محليًا دون تسجيل الدخول."],
     ["افتح مجلدًا تعرفه", "اختر مجلدًا من «المجموعات والعلامات». ستجد بداخله العلامات المحفوظة في ملف المتصفح الحالي."],
     ["ثبّت رابطًا يوميًا", "اختر «إضافة جديد» في الوصول السريع، ثم اختر رابطًا محفوظًا مثل لوحة المشروع. عد إلى الرئيسية وجرّب الاختصار."],
     ["احفظ مشروعًا", "افتح «جلسات العمل» ثم «حفظ التبويبات الحالية». حدّد الصفحات المطلوبة وسمِّ الجلسة واحفظها. تظل التبويبات مفتوحة."]],
    [["مساحة العمل", "استخدم البطاقات والاختصارات والويدجت في عملك اليومي."], ["مدير العلامات", "تصفّح شجرة المجلدات لتنظيم عدة روابط."], ["الإعدادات", "اختر اللغة والمظهر وتفضيلات العلامات."]],
    "جرّب مشروعًا صغيرًا أولًا. ثبّت اللوحة التي تفتحها يوميًا واحفظ صفحات البحث المرتبطة بها في جلسة عمل.",
    "إذا غابت علامات تتوقع رؤيتها، راجع ملف المتصفح والمجلد الرئيسي قبل استيراد نسخة أخرى."
])
add("workspace", [
    "Navigate your workspace", "Set where your day starts and where new bookmarks go.", "Workspace → Home · Settings → Bookmarks",
    [["Pick a starting point", "In bookmark settings, choose the home folder you want to see when you return to Home."],
     ["Choose a filing destination", "Set a default folder for new bookmarks. You can use an Inbox for unsorted links while keeping projects on Home."],
     ["Follow the path", "Open a folder, then choose a parent in the path to step back. Choose Home to return to your starting point."]],
    [["Current tab", "Open a bookmark in place of the workspace."], ["New tab", "Keep the workspace available while reading a link."], ["Cards or list", "Use cards to recognize covers or a list to scan more names."]],
    "Use separate home and save folders if you collect many links for later review.",
    "If a new link seems to disappear, search for its title and check the folder path under the result."
], [
    "تنقّل في مساحة العمل", "حدّد نقطة البداية والمجلد الذي يستقبل العلامات الجديدة.", "مساحة العمل ← الرئيسية · الإعدادات ← العلامات",
    [["اختر نقطة البداية", "حدّد في إعدادات العلامات المجلد الذي تريد عرضه عند العودة إلى الرئيسية."],
     ["حدّد مكان الحفظ", "اختر المجلد الافتراضي للعلامات الجديدة. يمكنك جمع الروابط غير المصنّفة في مجلد مستقل وإبقاء المشاريع على الرئيسية."],
     ["اتبع المسار", "افتح مجلدًا، ثم اختر أحد المجلدات السابقة في المسار للرجوع إليه. اضغط «الرئيسية» للعودة إلى نقطة البداية."]],
    [["التبويب الحالي", "يفتح الرابط مكان مساحة العمل."], ["تبويب جديد", "تبقى مساحة العمل مفتوحة أثناء قراءة الرابط."], ["بطاقات أو قائمة", "تساعدك الأغلفة على تمييز البطاقات، وتعرض القائمة أسماء أكثر."]],
    "افصل مجلد الحفظ عن مجلد البداية إذا كنت تجمع روابط كثيرة لمراجعتها لاحقًا.",
    "إذا لم تجد رابطًا أضفته، ابحث بعنوانه وراجع مسار المجلد أسفل النتيجة."
])
add("collections", [
    "Organize bookmarks and collections", "Group related pages and move a whole folder without rebuilding its contents.", "Workspace → Collections & bookmarks → Add new",
    [["Create a folder", "Choose Folder, enter a project name and save. Open the folder before adding the first link."],
     ["Save a page", "Choose Add new → Link. Check the page address, enter a recognizable name and confirm its destination."],
     ["Move a card", "Drag its dotted handle toward a folder. Wait for the destination border before dropping, then check the proposed move and confirm."],
     ["Verify the result", "Open the destination and check the moved item. In Bookmark manager you can also inspect the browser’s folder tree."]],
    [["Reorder", "Drop between cards to change their order."], ["Move up", "Use Home or a parent folder as the destination to move out of a nested folder."], ["Edit", "Open the card menu to correct a link or change its location."]],
    "A move changes the browser bookmark itself. If you only need another way to reach it, pin it in Quick Access.",
    "If the cards start rearranging, keep holding the handle and move closer to the destination until its border appears."
], [
    "نظّم المجموعات والعلامات", "اجمع الصفحات المرتبطة وانقل مجلدًا كاملًا بمحتوياته.", "مساحة العمل ← المجموعات والعلامات ← إضافة جديد",
    [["أنشئ مجلدًا", "اختر «مجلد»، وأدخل اسم المشروع واحفظه. افتح المجلد قبل إضافة أول رابط."],
     ["احفظ صفحة", "اختر «إضافة جديد» ثم «رابط». راجع العنوان وأدخل اسمًا يسهل تمييزه وتأكد من وجهة الحفظ."],
     ["انقل بطاقة", "اسحب من مقبض النقاط باتجاه المجلد المطلوب. انتظر ظهور الإطار حول الوجهة، ثم أفلت البطاقة وراجع النقل وأكّده."],
     ["تأكد من النتيجة", "افتح الوجهة وتحقق من وجود العنصر. يمكنك أيضًا مراجعة شجرة مجلدات المتصفح في «مدير العلامات»."]],
    [["إعادة الترتيب", "أفلت البطاقة بين بطاقتين لتغيير موضعها."], ["النقل لأعلى", "استخدم الرئيسية أو المجلد الأب لإخراج عنصر من مجلد فرعي."], ["التعديل", "افتح قائمة البطاقة لتصحيح الرابط أو تغيير موقعه."]],
    "النقل يغيّر مكان العلامة في المتصفح نفسه. إذا أردت الوصول إليها من مكان إضافي، ثبّتها في الوصول السريع.",
    "إذا بدأت البطاقات تتبدّل، استمر في السحب واقترب من المجلد المطلوب حتى يظهر إطاره."
])
add("folders", [
    "Give each folder a distinct look", "Use a recognizable icon or cover to tell projects apart at a glance.", "Folder menu → Customize appearance",
    [["Set the identity", "Open the folder’s menu and choose its appearance controls. Pick an icon and a color you can recognize on a small card."],
     ["Choose a style", "In Style, compare the four designs in the live preview. The selection applies to this folder."],
     ["Check readability", "For an image cover, adjust its position, blur and overlay as available. Check the title against bright and dark areas before saving."]],
    [["Glass folder", "A raised tab gives the card a folder silhouette."], ["Cover", "An image or color fills the card."], ["Content preview", "See a glimpse of saved links on the cover."], ["Simple", "Keep a quiet card without a custom background."]],
    "Give folders from the same project a common color and use icons to distinguish their roles.",
    "If the preview differs from what you expected, check the selected style. Restore the default appearance to start again."
], [
    "ميّز كل مجلد بمظهره", "استخدم أيقونة أو غلافًا لتتعرف على مشاريعك من نظرة واحدة.", "قائمة المجلد ← تخصيص المظهر",
    [["اضبط الهوية", "افتح تخصيص المظهر من قائمة المجلد. اختر أيقونة ولونًا يسهل تمييزهما على بطاقة صغيرة."],
     ["اختر النمط", "قارن التصاميم الأربعة في المعاينة المباشرة داخل «النمط». يسري الاختيار على هذا المجلد وحده."],
     ["راجع وضوح العنوان", "إذا استخدمت صورة، اضبط موضعها والتمويه والتعتيم حسب الخيارات المتاحة. راجع العنوان مع المناطق الفاتحة والداكنة ثم احفظ المظهر."]],
    [["فولدر زجاجي", "لسان علوي يعطي البطاقة شكل المجلد."], ["غلاف", "لون أو صورة تملأ البطاقة."], ["معاينة المحتوى", "لمحة من الروابط المحفوظة على الغلاف."], ["بسيط", "بطاقة هادئة دون خلفية مخصصة."]],
    "اختر لونًا موحدًا لمجلدات المشروع وميّز وظيفة كل مجلد بأيقونة مختلفة.",
    "إذا بدت المعاينة مختلفة عما توقعت، راجع النمط المحدد أو اختر «استعادة الشكل الافتراضي» للبدء من جديد."
])
add("quick", [
    "Keep daily links in Quick Access", "Build separate shortcut groups for work, study or personal projects while keeping bookmarks in their existing folders.", "Workspace → Quick Access → Add new",
    [["Choose a group", "Switch to the group you want to fill. Use the plus beside the group selector to create another group."],
     ["Find a shortcut", "Choose Add new and search for a bookmark or folder. Check the path if two items share a name."],
     ["Pin and arrange", "Select the item to pin it, then drag shortcuts into the order you use them. Try opening a pinned folder."]],
    [["Create and pin", "Save a new link and add its shortcut in one step."], ["Hide from Collections", "Show a pinned item in Quick Access while hiding its card in Collections."], ["Group display", "Use a selector to save space or keep each group on a separate row."], ["Manage groups", "Rename or remove a group. Removing a group leaves its original browser bookmarks intact."]],
    "Use a group for the pages you visit every day and a work session for tabs you need together occasionally.",
    "A dimmed item marked Pinned is already in the selected group. Check the active group before creating a second bookmark."
], [
    "ثبّت روابطك اليومية في الوصول السريع", "أنشئ مجموعات مستقلة للعمل والدراسة والمشاريع الشخصية مع بقاء العلامات في مجلداتها.", "مساحة العمل ← الوصول السريع ← إضافة جديد",
    [["اختر المجموعة", "انتقل إلى المجموعة المطلوبة، أو اضغط علامة الجمع بجوار محدّد المجموعات لإنشاء مجموعة أخرى."],
     ["ابحث عن اختصار", "اختر «إضافة جديد» وابحث عن علامة أو مجلد. إذا تكرر الاسم، راجع المسار قبل الاختيار."],
     ["ثبّت ورتّب", "اختر العنصر لتثبيته ثم اسحب الاختصارات حسب ترتيب استخدامك لها. جرّب فتح أحد المجلدات المثبّتة."]],
    [["إنشاء رابط وتثبيته", "احفظ الرابط الجديد وأضف اختصاره في خطوة واحدة."], ["إخفاء من المجموعات", "أبقِ الاختصار في الوصول السريع وأخفِ بطاقته في المجموعات."], ["عرض المجموعات", "وفّر المساحة بمحدّد المجموعة أو اعرض كل مجموعة في صف مستقل."], ["إدارة المجموعات", "غيّر اسم المجموعة أو احذفها. تبقى العلامات الأصلية محفوظة في المتصفح عند حذف المجموعة."]],
    "خصّص مجموعة للصفحات اليومية، واحفظ التبويبات التي تحتاجها معًا من وقت لآخر في جلسة عمل.",
    "العنصر الباهت المكتوب بجواره «مثبّت» موجود بالفعل في المجموعة الحالية. راجع المجموعة المختارة قبل إنشاء علامة أخرى."
])
add("search", [
    "Find a bookmark or search the web", "Jump to a saved page by name or address, or send a new question to your chosen search engine.", "Workspace → Search · Ctrl + K on Windows · ⌘ + K on Mac",
    [["Open quick search", "With the workspace active, use the shortcut or open saved bookmark search. Enter part of a title, folder name or website."],
     ["Check the path", "Read the folder path below each result to distinguish similarly named pages. Scroll through results or use the up and down arrows."],
     ["Open a result", "Press Enter to open the highlighted link or folder. Press Esc to return without opening anything."]],
    [["Saved bookmarks", "Find links and folders already saved in your browser."], ["Web search", "Open the search widget’s selector and choose Google, Bing or DuckDuckGo. Type a query and press Enter to see results in a new tab."]],
    "Try the domain when you remember where you read something but cannot recall the page title.",
    "Quick search shows up to 60 results. Add a distinctive word to narrow the list. If you see web results, switch back to saved bookmarks."
], [
    "ابحث في العلامات أو على الويب", "اعثر على صفحة محفوظة بالاسم أو العنوان، أو أرسل سؤالًا جديدًا إلى محرك البحث الذي تختاره.", "مساحة العمل ← بحث · Ctrl + K على ويندوز · ⌘ + K على ماك",
    [["افتح البحث السريع", "من مساحة العمل استخدم الاختصار أو افتح البحث في العلامات المحفوظة. اكتب جزءًا من العنوان أو اسم المجلد أو الموقع."],
     ["راجع المسار", "اقرأ مسار المجلد أسفل كل نتيجة لتمييز الأسماء المتشابهة. مرّر داخل النتائج أو استخدم السهمين لأعلى ولأسفل."],
     ["افتح النتيجة", "اضغط Enter لفتح الرابط أو المجلد المحدّد، أو Esc للعودة دون فتح أي نتيجة."]],
    [["العلامات المحفوظة", "اعثر على روابط ومجلدات محفوظة بالفعل في المتصفح."], ["البحث على الويب", "افتح قائمة ويدجت البحث واختر Google أو Bing أو DuckDuckGo. اكتب سؤالك واضغط Enter لعرض النتائج في تبويب جديد."]],
    "جرّب اسم النطاق عندما تتذكّر الموقع الذي قرأت فيه شيئًا وتنسى عنوان الصفحة.",
    "يعرض البحث السريع حتى 60 نتيجة. أضف كلمة مميزة لتضييق القائمة. إذا ظهرت نتائج الويب فارجع إلى العلامات المحفوظة."
])
add("sessions", [
    "Save and reopen work sessions", "Collect the tabs for a project and reopen only the pages needed for your next task.", "App bar → Work sessions → Save current tabs",
    [["Select project tabs", "Review the available pages. Keep the project board and reference pages, and clear unrelated tabs."],
     ["Name the session", "Give it a name you will recognize tomorrow, such as Launch review. Choose Save session. The original tabs stay open."],
     ["Resume work", "Find the session and choose Review and open. Select the pages for this task and check the opening options before continuing."]],
    [["Skip open sites", "Avoid opening another copy of a page already in use."], ["New window", "Keep the selected pages together away from your current tabs."], ["Edit session", "Update the saved selection as the project changes."], ["Delete session", "Remove an obsolete session from your saved list."]],
    "Save work in web apps before closing their tabs. A session reopens addresses and cannot recover unsaved form entries.",
    "If a page is missing, check for duplicate addresses or unsupported browser pages. When reopening, check whether the site is already open."
], [
    "احفظ جلسات العمل واستأنفها", "اجمع تبويبات المشروع وافتح منها فقط الصفحات اللازمة للمهمة التالية.", "الشريط العلوي ← جلسات العمل ← حفظ التبويبات الحالية",
    [["حدّد تبويبات المشروع", "راجع الصفحات المتاحة. احتفظ بلوحة المشروع والمراجع وأزل التحديد عن التبويبات الأخرى."],
     ["سمِّ الجلسة", "اكتب اسمًا تتعرّف عليه غدًا مثل «مراجعة الإطلاق»، ثم اختر «حفظ الجلسة». تظل التبويبات الأصلية مفتوحة."],
     ["استأنف العمل", "اختر «مراجعة وفتح» في الجلسة المحفوظة. حدّد صفحات المهمة الحالية وراجع خيارات الفتح قبل المتابعة."]],
    [["تخطّي المواقع المفتوحة", "تجنّب فتح نسخة إضافية من صفحة تعمل عليها بالفعل."], ["نافذة جديدة", "اجمع الصفحات المختارة في نافذة مستقلة عن تبويباتك الحالية."], ["تعديل الجلسة", "حدّث الصفحات المحفوظة مع تطور المشروع."], ["حذف الجلسة", "أزل جلسة انتهى العمل عليها من القائمة المحفوظة."]],
    "احفظ تعديلاتك في تطبيقات الويب قبل إغلاقها. تعيد الجلسة فتح العناوين ولا تستعيد النصوص غير المحفوظة في النماذج.",
    "إذا غابت صفحة، راجع العناوين المكررة وصفحات المتصفح غير المدعومة. عند الاستئناف تأكد أيضًا مما إذا كانت الصفحة مفتوحة بالفعل."
])
add("notes", [
    "Turn sticky notes into tasks", "Capture an idea beside a project, turn it into a checklist and keep the next task visible while you work.", "Workspace → Add new → Note",
    [["Write a note", "Open the project folder, add a note and write the outcome you want, such as Prepare the launch demo."],
     ["Build a checklist", "Add a separate task for each step. Reorder the tasks, then mark one complete to see progress on the note."],
     ["Choose today’s work", "Add Today’s priorities from the widget library and choose up to three tasks from your checklists."],
     ["Time a task", "Set a duration and reminder on a task. Start its timer and use Focus now to follow it. Pause and resume when interrupted."]],
    [["Appearance and size", "Use color to distinguish projects and choose a size that leaves enough space for the checklist."], ["Pin or collapse", "Keep an important note prominent or fold a long one to save space."], ["Move", "Use the note menu to move it to another folder as the project changes."]],
    "Use Focus now for a specific timed task. Choose Pomodoro when you want a cycle of work and breaks.",
    "If a note is missing from the task picker, check that it contains checklist tasks. If Focus now is empty, start a task timer first."
], [
    "حوّل الملاحظات إلى مهام", "سجّل فكرة بجوار المشروع، وحوّلها إلى قائمة، وأبقِ مهمتك التالية أمامك أثناء العمل.", "مساحة العمل ← إضافة جديد ← ملاحظة",
    [["اكتب ملاحظة", "افتح مجلد المشروع وأضف ملاحظة بالنتيجة التي تريدها مثل «تجهيز العرض التوضيحي»."],
     ["أنشئ قائمة مهام", "أضف مهمة مستقلة لكل خطوة ورتّب المهام، ثم ضع علامة الإنجاز على إحداها لترى التقدّم على الملاحظة."],
     ["حدّد عمل اليوم", "أضف «أولويات اليوم» من مكتبة الويدجتس واختر حتى ثلاث مهام من قوائمك."],
     ["وقّت مهمة", "حدّد مدة وتذكيرًا للمهمة. شغّل المؤقّت وتابعه في «التركيز الآن». يمكنك إيقافه مؤقتًا واستئنافه عند الحاجة."]],
    [["المظهر والحجم", "ميّز المشاريع بالألوان واختر حجمًا يتّسع لقائمة المهام."], ["التثبيت والطيّ", "ثبّت الملاحظة المهمة أو اطوِ الملاحظة الطويلة لتوفير المساحة."], ["النقل", "استخدم قائمة الملاحظة لنقلها إلى مجلد آخر مع تطوّر المشروع."]],
    "استخدم «التركيز الآن» لمهمة محددة بوقت، واختر «بومودورو» للتناوب بين العمل والاستراحة.",
    "إذا لم تظهر الملاحظة عند اختيار المهام، فتأكد من احتوائها على قائمة مهام. وإذا كان «التركيز الآن» فارغًا، شغّل مؤقّت مهمة أولًا."
])
