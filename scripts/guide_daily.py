"""Everyday MarkSpace workflows, in matching English and Arabic editions."""

topics = []

def add(slug, en, ar):
    topics.append(dict(id=slug, en=en, ar=ar))

add("start", [
    "Set up your first new tab", "Keep your project board one click away every morning. Save the research tabs as a group so you can reopen them when it’s time to review.", "Chrome Web Store → MarkSpace → Add to Chrome",
    [["Install MarkSpace", "Install MarkSpace and open a new tab. When you see the workspace, you can start without signing in."],
     ["Find an existing folder", "Look under Collections & bookmarks for a folder you recognize from this browser. Starting fresh? Use Add new to create a folder called My project."],
     ["Pin a daily link", "Choose Add new in Quick Access. Find your board or create a link to it, then pin it. Open a new tab to try your shortcut."],
     ["Save a project", "Open your research pages. In Work sessions, choose Save current tabs, select just those pages and save them as Project review. They’ll stay open while you work."]],
    [["Workspace", "Use cards, shortcuts and widgets for everyday work."], ["Bookmark manager", "Browse the folder tree when you need to organize several links."], ["Settings", "Choose your language, appearance and bookmark preferences."]],
    "Try a small project first. Pin the board you open daily and save the supporting research as a work session.",
    "If the expected bookmarks are missing, check the browser profile and the selected home folder before importing another copy."
], [
    "جهّز أول تبويب جديد", "تفتح لوحة المشروع كل صباح، لكنك تحتاج صفحات البحث وقت المراجعة فقط. ثبّت اللوحة وحدها، واحفظ باقي الصفحات معًا لتفتحها وقت الحاجة.", "متجر Chrome الإلكتروني ← MarkSpace ← إضافة إلى Chrome",
    [["ثبّت الإضافة", "بعد التثبيت افتح تبويبًا جديدًا. عندما تظهر مساحة العمل يمكنك البدء فورًا دون حساب."],
     ["افتح مجلدًا تعرفه", "افتح «المجموعات والعلامات». إذا سبق أن حفظت روابط في هذا المتصفح، جرّب فتح مجلد تعرفه. إذا كانت هذه أول مرة، أنشئ مجلدًا باسم «مشروعي»."],
     ["ثبّت رابطًا يوميًا", "اختر «إضافة جديد» في الوصول السريع. ابحث عن لوحة المشروع أو أنشئ رابطها، ثم ثبّته. افتح تبويبًا جديدًا وستجد الاختصار أمامك."],
     ["احفظ مشروعًا", "افتح صفحات البحث، ثم اختر «جلسات العمل» و«حفظ التبويبات الحالية». حدّد صفحات البحث فقط وسمِّ الجلسة «مراجعة المشروع». ستبقى الصفحات مفتوحة بعد الحفظ."]],
    [["مساحة العمل", "استخدم البطاقات والاختصارات والويدجت في عملك اليومي."], ["مدير العلامات", "تصفّح شجرة المجلدات لتنظيم عدة روابط."], ["الإعدادات", "اختر اللغة والمظهر وتفضيلات العلامات."]],
    "جرّب مشروعًا صغيرًا أولًا. ثبّت اللوحة التي تفتحها يوميًا واحفظ صفحات البحث المرتبطة بها في جلسة عمل.",
    "إذا غابت علامات تتوقع رؤيتها، راجع ملف المتصفح والمجلد الرئيسي قبل استيراد نسخة أخرى."
])
add("workspace", [
    "Navigate your workspace", "Want to start in Work but save new articles to Read later? You can choose a different folder for each.", "Workspace → Home · Settings → Bookmarks",
    [["Pick a starting point", "In bookmark settings, set Work as your home folder. Choose Home in the workspace to see where it takes you."],
     ["Choose a filing destination", "Set Read later as your default destination. When you add a link, check the suggested folder before saving."],
     ["Follow the path", "Open a subfolder in Work. Choose its parent in the folder path to go up one level, or Home to return to your starting point."]],
    [["Current tab", "Open a bookmark in place of the workspace."], ["New tab", "Keep the workspace available while reading a link."], ["Cards or list", "Use cards to recognize covers or a list to scan more names."]],
    "Use separate home and save folders if you collect many links for later review.",
    "If a new link seems to disappear, search for its title and check the folder path under the result."
], [
    "تنقّل في مساحة العمل", "قد ترغب في بدء يومك داخل «العمل» وحفظ المقالات الجديدة في «للقراءة لاحقًا». يمكنك اختيار مجلد مختلف لكل غرض.", "مساحة العمل ← الرئيسية · الإعدادات ← العلامات",
    [["اختر نقطة البداية", "في إعدادات العلامات، اختر «العمل» مجلدًا رئيسيًا. اضغط «الرئيسية» في مساحة العمل لتتأكد من المكان الذي ستعود إليه."],
     ["حدّد مكان الحفظ", "اختر «للقراءة لاحقًا» وجهة افتراضية للعلامات الجديدة. عند إضافة رابط، راجع الوجهة قبل الحفظ."],
     ["اتبع المسار", "افتح مجلدًا فرعيًا داخل «العمل». اضغط اسم المجلد الأب في المسار للرجوع مستوى واحدًا، أو «الرئيسية» للعودة إلى نقطة البداية."]],
    [["التبويب الحالي", "يفتح الرابط مكان مساحة العمل."], ["تبويب جديد", "تبقى مساحة العمل مفتوحة أثناء قراءة الرابط."], ["بطاقات أو قائمة", "تساعدك الأغلفة على تمييز البطاقات، وتعرض القائمة أسماء أكثر."]],
    "افصل مجلد الحفظ عن مجلد البداية إذا كنت تجمع روابط كثيرة لمراجعتها لاحقًا.",
    "إذا لم تجد رابطًا أضفته، ابحث بعنوانه وراجع مسار المجلد أسفل النتيجة."
])
add("collections", [
    "Organize bookmarks and collections", "Suppose your project references are scattered across folders. Try moving one link first so you can see how a move differs from a reorder.", "Workspace → Collections & bookmarks → Add new",
    [["Create a folder", "Choose Add new, then Folder. Name it Project references. Keep it in view so you have a target for the move."],
     ["Save a page", "Pick a link in the current folder. To practice with a new one, choose Add new, then Link, and save it alongside the folder."],
     ["Move a card", "Drag the dotted handle toward Project references. Release when the folder border lights up, then check the destination before confirming. Dropping between cards only reorders them."],
     ["Verify the result", "Open Project references. You should see the link there once. You can also check its new location in the Bookmark manager tree."]],
    [["Reorder", "Drop between cards to change their order."], ["Move up", "Use Home or a parent folder as the destination to move out of a nested folder."], ["Edit", "Open the card menu to correct a link or change its location."]],
    "A move changes the browser bookmark itself. If you only need another way to reach it, pin it in Quick Access.",
    "If the cards start rearranging, keep holding the handle and move closer to the destination until its border appears."
], [
    "نظّم المجموعات والعلامات", "لنفترض أن مراجع مشروعك موزعة بين عدة مجلدات. ابدأ برابط واحد لتتعرّف على الفرق بين نقله وتغيير ترتيبه.", "مساحة العمل ← المجموعات والعلامات ← إضافة جديد",
    [["أنشئ مجلدًا", "من «إضافة جديد» اختر «مجلد» وسمّه «مراجع المشروع». اتركه ظاهرًا أمامك لتسحب الرابط إليه."],
     ["احفظ صفحة", "اختر رابطًا تريد نقله من المجلد الحالي. للتجربة برابط جديد، اختر «إضافة جديد» ثم «رابط» واحفظه بجوار المجلد."],
     ["انقل بطاقة", "اسحب الرابط من المقبض المنقّط نحو «مراجع المشروع». انتظر حتى يضيء إطار المجلد ثم أفلت الرابط وراجع الوجهة قبل التأكيد. الإفلات بين بطاقتين يغيّر الترتيب فقط."],
     ["تأكد من النتيجة", "افتح «مراجع المشروع». يفترض أن تجد الرابط داخله مرة واحدة. يمكنك مراجعة موقعه أيضًا من شجرة المجلدات في مدير العلامات."]],
    [["إعادة الترتيب", "أفلت البطاقة بين بطاقتين لتغيير موضعها."], ["النقل لأعلى", "استخدم الرئيسية أو المجلد الأب لإخراج عنصر من مجلد فرعي."], ["التعديل", "افتح قائمة البطاقة لتصحيح الرابط أو تغيير موقعه."]],
    "النقل يغيّر مكان العلامة في المتصفح نفسه. إذا أردت الوصول إليها من مكان إضافي، ثبّتها في الوصول السريع.",
    "إذا بدأت البطاقات تتبدّل، استمر في السحب واقترب من المجلد المطلوب حتى يظهر إطاره."
])
add("folders", [
    "Give each folder a distinct look", "Two folders called Design? Give one a cover photo and the other a distinctive icon so you can tell them apart at a glance.", "Folder menu → Customize appearance",
    [["Set the identity", "Open the folder menu and choose Customize appearance. Change the icon or color and watch the preview."],
     ["Choose a style", "Under Style, try Cover to show the photo. Switch to Content preview if the links inside are easier to recognize. Only this folder changes."],
     ["Check readability", "If the title blends into a bright patch, reposition the image or darken it slightly. Save once you can read the name comfortably."]],
    [["Glass folder", "A raised tab gives the card a folder silhouette."], ["Cover", "An image or color fills the card."], ["Content preview", "See a glimpse of saved links on the cover."], ["Simple", "Keep a quiet card without a custom background."]],
    "Give folders from the same project a common color and use icons to distinguish their roles.",
    "If the preview differs from what you expected, check the selected style. Restore the default appearance to start again."
], [
    "ميّز كل مجلد بمظهره", "إذا كان لديك مجلدان باسم «التصميم»، جرّب تمييز أحدهما بغلاف والآخر بأيقونة. ستعرف أيهما تفتح حتى لو كانت البطاقات صغيرة.", "قائمة المجلد ← تخصيص المظهر",
    [["اضبط الهوية", "افتح قائمة المجلد واختر «تخصيص المظهر». غيّر الأيقونة أو اللون وراقب البطاقة في المعاينة."],
     ["اختر النمط", "من «النمط» جرّب «غلاف» لإظهار الصورة، ثم «معاينة المحتوى» إذا كان تذكّر الروابط أسهل من تذكّر الصورة. يتغير هذا المجلد وحده."],
     ["راجع وضوح العنوان", "إذا اختفى العنوان فوق جزء فاتح من الصورة، حرّك الصورة أو زد التعتيم قليلًا. احفظ عندما تستطيع قراءة الاسم بوضوح."]],
    [["فولدر زجاجي", "لسان علوي يعطي البطاقة شكل المجلد."], ["غلاف", "لون أو صورة تملأ البطاقة."], ["معاينة المحتوى", "لمحة من الروابط المحفوظة على الغلاف."], ["بسيط", "بطاقة هادئة دون خلفية مخصصة."]],
    "اختر لونًا موحدًا لمجلدات المشروع وميّز وظيفة كل مجلد بأيقونة مختلفة.",
    "إذا بدت المعاينة مختلفة عما توقعت، راجع النمط المحدد أو اختر «استعادة الشكل الافتراضي» للبدء من جديد."
])
add("quick", [
    "Keep daily links in Quick Access", "If Invoices is buried three folders deep, pin it to Quick Access. You can open it directly and keep it filed where it belongs.", "Workspace → Quick Access → Add new",
    [["Choose a group", "Choose the group where you want the shortcut. To create one for work, select the plus beside the group name."],
     ["Find a shortcut", "Choose Add new and type Invoices. If several folders match, use the path beneath each result to find the right one."],
     ["Pin and arrange", "Pin the folder and open it from the shortcut. If you use it first every morning, drag it to the front of the group."]],
    [["Create and pin", "Save a new link and add its shortcut in one step."], ["Hide from Collections", "Show a pinned item in Quick Access while hiding its card in Collections."], ["Group display", "Use a selector to save space or keep each group on a separate row."], ["Manage groups", "Rename or remove a group. Removing a group leaves its original browser bookmarks intact."]],
    "Use a group for the pages you visit every day and a work session for tabs you need together occasionally.",
    "A dimmed item marked Pinned is already in the selected group. Check the active group before creating a second bookmark."
], [
    "ثبّت روابطك اليومية في الوصول السريع", "تحتاج مجلد «الفواتير» كل يوم، لكنه داخل ثلاثة مجلدات أخرى؟ ثبّته في الوصول السريع وافتحه مباشرة من مكانه الأصلي.", "مساحة العمل ← الوصول السريع ← إضافة جديد",
    [["اختر المجموعة", "اختر مجموعة «العمل» مثلًا. لإنشاء مجموعة اضغط علامة الجمع بجوار اسم المجموعة الحالية."],
     ["ابحث عن اختصار", "اضغط «إضافة جديد» واكتب «الفواتير». إذا ظهر أكثر من مجلد بالاسم نفسه، اقرأ المسار تحت كل نتيجة."],
     ["ثبّت ورتّب", "ثبّت المجلد ثم افتحه من الاختصار. اسحب الاختصار إلى أول المجموعة إذا كان أول ما تستخدمه كل صباح."]],
    [["إنشاء رابط وتثبيته", "احفظ الرابط الجديد وأضف اختصاره في خطوة واحدة."], ["إخفاء من المجموعات", "أبقِ الاختصار في الوصول السريع وأخفِ بطاقته في المجموعات."], ["عرض المجموعات", "وفّر المساحة بمحدّد المجموعة أو اعرض كل مجموعة في صف مستقل."], ["إدارة المجموعات", "غيّر اسم المجموعة أو احذفها. تبقى العلامات الأصلية محفوظة في المتصفح عند حذف المجموعة."]],
    "خصّص مجموعة للصفحات اليومية، واحفظ التبويبات التي تحتاجها معًا من وقت لآخر في جلسة عمل.",
    "العنصر الباهت المكتوب بجواره «مثبّت» موجود بالفعل في المجموعة الحالية. راجع المجموعة المختارة قبل إنشاء علامة أخرى."
])
add("search", [
    "Find a bookmark or search the web", "Remember reading something on GitHub but forgot the title? Search for the site, then use the folder names to spot the right page.", "Workspace → Search · Ctrl + K on Windows · ⌘ + K on Mac",
    [["Open quick search", "Choose saved bookmarks in Search and type github.com. The shortcut above opens the same search."],
     ["Check the path", "Move through matches with the up and down arrows. If titles look alike, look for your project in the folder path."],
     ["Open a result", "Press Enter to open the highlighted item or Esc to go back. If you never bookmarked the article, try a web search instead."]],
    [["Saved bookmarks", "Find links and folders already saved in your browser."], ["Web search", "Open the search widget’s selector and choose Google, Bing or DuckDuckGo. Type a query and press Enter to see results in a new tab."]],
    "Try the domain when you remember where you read something but cannot recall the page title.",
    "Quick search shows up to 60 results. Add a distinctive word to narrow the list. If you see web results, switch back to saved bookmarks."
], [
    "ابحث في العلامات أو على الويب", "تتذكر أن المقال على GitHub ونسيت عنوانه؟ ابحث باسم الموقع ثم استخدم اسم المجلد لتضييق الاختيار.", "مساحة العمل ← بحث · Ctrl + K على ويندوز · ⌘ + K على ماك",
    [["افتح البحث السريع", "اختر البحث في العلامات المحفوظة واكتب github.com. يمكنك أيضًا فتح البحث بالاختصار الموضّح أعلاه."],
     ["راجع المسار", "تحرّك بين النتائج بالسهمين لأعلى ولأسفل. إذا تشابهت العناوين، ابحث في المسار عن اسم المشروع."],
     ["افتح النتيجة", "اضغط Enter لفتح النتيجة المحددة أو Esc للعودة. إذا لم تحفظ المقال من قبل، جرّب البحث على الويب."]],
    [["العلامات المحفوظة", "اعثر على روابط ومجلدات محفوظة بالفعل في المتصفح."], ["البحث على الويب", "افتح قائمة ويدجت البحث واختر Google أو Bing أو DuckDuckGo. اكتب سؤالك واضغط Enter لعرض النتائج في تبويب جديد."]],
    "جرّب اسم النطاق عندما تتذكّر الموقع الذي قرأت فيه شيئًا وتنسى عنوان الصفحة.",
    "يعرض البحث السريع حتى 60 نتيجة. أضف كلمة مميزة لتضييق القائمة. إذا ظهرت نتائج الويب فارجع إلى العلامات المحفوظة."
])
add("sessions", [
    "Save and reopen work sessions", "Ready to stop for the day with five useful tabs open? Save them together and reopen just the ones you need tomorrow.", "App bar → Work sessions → Save current tabs",
    [["Select project tabs", "In Work sessions, choose Save current tabs. Select the project pages and leave out your inbox and personal tabs."],
     ["Name the session", "Give the session a name that tells you what to do next, such as Review the slides. Saving leaves the tabs open."],
     ["Resume work", "Choose Review and open for that session. Select two pages and try opening them in a new window. The other pages stay in the saved session."]],
    [["Skip open sites", "Avoid opening another copy of a page already in use."], ["New window", "Keep the selected pages together away from your current tabs."], ["Edit session", "Update the saved selection as the project changes."], ["Delete session", "Remove an obsolete session from your saved list."]],
    "Save work in web apps before closing their tabs. A session reopens addresses and cannot recover unsaved form entries.",
    "If a page is missing, check for duplicate addresses or unsupported browser pages. When reopening, check whether the site is already open."
], [
    "احفظ جلسات العمل واستأنفها", "انتهى يومك وبقيت خمس صفحات تحتاجها غدًا؟ اجمعها في جلسة، وغدًا افتح منها ما تحتاجه فقط.", "الشريط العلوي ← جلسات العمل ← حفظ التبويبات الحالية",
    [["حدّد تبويبات المشروع", "من «جلسات العمل» اختر «حفظ التبويبات الحالية». حدّد صفحات المشروع واترك البريد وأي صفحات شخصية خارج الجلسة."],
     ["سمِّ الجلسة", "سمِّ الجلسة بما ستفعله غدًا، مثل «مراجعة العرض»، ثم احفظ. الحفظ يترك التبويبات مفتوحة."],
     ["استأنف العمل", "افتح الجلسة واختر المراجعة والفتح. حدّد صفحتين فقط وجرّب فتحهما في نافذة جديدة. ستظل بقية الصفحات محفوظة للجلسة التالية."]],
    [["تخطّي المواقع المفتوحة", "تجنّب فتح نسخة إضافية من صفحة تعمل عليها بالفعل."], ["نافذة جديدة", "اجمع الصفحات المختارة في نافذة مستقلة عن تبويباتك الحالية."], ["تعديل الجلسة", "حدّث الصفحات المحفوظة مع تطور المشروع."], ["حذف الجلسة", "أزل جلسة انتهى العمل عليها من القائمة المحفوظة."]],
    "احفظ تعديلاتك في تطبيقات الويب قبل إغلاقها. تعيد الجلسة فتح العناوين ولا تستعيد النصوص غير المحفوظة في النماذج.",
    "إذا غابت صفحة، راجع العناوين المكررة وصفحات المتصفح غير المدعومة. عند الاستئناف تأكد أيضًا مما إذا كانت الصفحة مفتوحة بالفعل."
])
add("notes", [
    "Turn sticky notes into tasks", "“Prepare the presentation” is hard to check off. Break it into small tasks in a note, then pick the ones you’ll do today.", "Workspace → Add new → Note",
    [["Write a note", "Add a note called Prepare the presentation inside your project folder so it sits beside your references."],
     ["Build a checklist", "Add Write the introduction and Choose images as separate checklist items. When you finish the introduction, tick it and watch the progress indicator change."],
     ["Choose today’s work", "Add Today’s priorities from the Widget library and select Choose images. You can show up to three tasks."],
     ["Time a task", "Set a duration and reminder for the task, then start its timer. Check Focus now to see how much time you’ve spent and pause when you need a break."]],
    [["Appearance and size", "Use color to distinguish projects and choose a size that leaves enough space for the checklist."], ["Pin or collapse", "Keep an important note prominent or fold a long one to save space."], ["Move", "Use the note menu to move it to another folder as the project changes."]],
    "Use Focus now for a specific timed task. Choose Pomodoro when you want a cycle of work and breaks.",
    "If a note is missing from the task picker, check that it contains checklist tasks. If Focus now is empty, start a task timer first."
], [
    "حوّل الملاحظات إلى مهام", "«تجهيز العرض» مهمة كبيرة. حوّلها إلى خطوات صغيرة في ملاحظة، ثم اختر ما تنوي إنجازه اليوم.", "مساحة العمل ← إضافة جديد ← ملاحظة",
    [["اكتب ملاحظة", "افتح مجلد المشروع وأضف ملاحظة بعنوان «تجهيز العرض» حتى تجدها بجوار مراجعك."],
     ["أنشئ قائمة مهام", "أضف «كتابة المقدمة» و«اختيار الصور» كمهمتين منفصلتين. عند إنهاء المقدمة، ضع علامة بجوارها ولاحظ تغيّر مؤشر التقدم."],
     ["حدّد عمل اليوم", "أضف «أولويات اليوم» من مكتبة الويدجتس واختر «اختيار الصور». يمكنك عرض ثلاث مهام على الأكثر."],
     ["وقّت مهمة", "حدّد مدة وتذكيرًا للمهمة ثم ابدأ المؤقّت. تابع الوقت في «التركيز الآن» وأوقفه مؤقتًا إذا احتجت إلى استراحة."]],
    [["المظهر والحجم", "ميّز المشاريع بالألوان واختر حجمًا يتّسع لقائمة المهام."], ["التثبيت والطيّ", "ثبّت الملاحظة المهمة أو اطوِ الملاحظة الطويلة لتوفير المساحة."], ["النقل", "استخدم قائمة الملاحظة لنقلها إلى مجلد آخر مع تطوّر المشروع."]],
    "استخدم «التركيز الآن» لمهمة محددة بوقت، واختر «بومودورو» للتناوب بين العمل والاستراحة.",
    "إذا لم تظهر الملاحظة عند اختيار المهام، فتأكد من احتوائها على قائمة مهام. وإذا كان «التركيز الآن» فارغًا، شغّل مؤقّت مهمة أولًا."
])
