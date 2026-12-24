"""Widget library, focus and calendar workflows."""
topics = []

def add(key, en, ar):
    topics.append(dict(id=key, en=en, ar=ar))

add('widgets', [
    'Build your widget layout', "Start with two questions. What do I want to finish today? How long have I spent on the task in front of me?", 'Workspace → Add widgets → Widget library',
    [['Choose a widget', "Add Today’s priorities and Focus now. If a preview says Added, look for that widget in your workspace."],
     ['Arrange the grid', "Drag the dotted handles to place the widgets side by side. If they won’t fit, resize one first."],
     ['Pick your priorities', "Choose up to three tasks from your notes and save them in Today’s priorities. One task is enough to try it out."],
     ['Track a task', "Start the task timer in your note. Focus now shows the elapsed time. If several timers are running, choose which one to watch."]],
    [['Planning', 'Calendar, Week and prayer, and the Gregorian and Hijri month views give different levels of detail.'],
     ['Focus', 'Focus now tracks a task. Pomodoro counts down alternating focus sessions and breaks.'],
     ['Shortcuts', 'Search finds saved items. Work sessions reopens a saved group of tabs. Daily encouragement displays a message.'],
     ['Prayer times', 'Set your location to see the next prayer and countdown.']],
    'Try pairing Today’s priorities with Focus now. You can hide a widget and add it back from the library later.',
    'If there is no room, resize or hide a widget to make space. If the priorities list is empty, add checklist items to a note first.'], [
    'رتّب الويدجتس', "ابدأ بأداتين تجيبان عن سؤالين كل صباح. ماذا سأنجز اليوم؟ وكم من الوقت قضيت في المهمة الحالية؟", 'مساحة العمل ← إضافة ويدجت ← مكتبة الويدجتس',
    [['اختر الأداة', "أضف «أولويات اليوم» و«التركيز الآن». إذا وجدت كلمة «مضافة»، فالأداة موجودة بالفعل في مساحة العمل."],
     ['رتّب الشبكة', "اسحب كل أداة من المقبض المنقّط لتضعهما جنبًا إلى جنب. إذا ضاقت المساحة، صغّر إحداهما أولًا."],
     ['حدّد أولوياتك', "اختر من ملاحظاتك حتى ثلاث مهام واحفظها في «أولويات اليوم». ابدأ بمهمة واحدة إذا كنت تجرّب الأداة."],
     ['تابع الوقت', "شغّل مؤقّت المهمة من الملاحظة. سيظهر الوقت المنقضي في «التركيز الآن». إذا كان لديك أكثر من مؤقّت، اختر الذي تريد متابعته."]],
    [['التخطيط', 'اختر التقويم أو الأسبوع والصلاة أو عرض الشهر الميلادي أو الهجري بحسب التفاصيل التي تحتاجها.'],
     ['التركيز', 'يتابع «التركيز الآن» وقت المهمة. يعدّ بومودورو الوقت المتبقي لجلسات التركيز والاستراحات.'],
     ['الاختصارات', 'البحث للعثور على عناصر محفوظة، وجلسات العمل لفتح تبويبات مجموعة، ورسالة اليوم للتشجيع.'],
     ['مواقيت الصلاة', 'حدّد موقعك لعرض الصلاة القادمة والوقت المتبقي.']],
    'جرّب وضع «أولويات اليوم» بجوار «التركيز الآن». يمكنك إخفاء أداة وإضافتها لاحقًا من المكتبة.',
    'إذا لم تتوفر مساحة فصغّر أداة أو أخفها. إذا كانت قائمة الأولويات فارغة فأضف مهام إلى ملاحظة أولًا.'])

add('pomodoro', [
    'Focus with Pomodoro', "Pick one task, like drafting an introduction. Work for 25 minutes and rest for 5. After four focus sessions, you get a 15-minute break.", 'Widget library → Pomodoro → Settings',
    [['Choose a timer style', "Try the ring to judge time at a glance or the flip clock if you prefer large digits. Changing the display keeps your schedule intact."],
     ['Set the rhythm', "Try the default schedule first. If you want 40 minutes for writing, open Time, select Custom, enter 40 and save."],
     ['Set alerts', "Preview two distinct sounds so you can tell when to rest and when to return without looking at the screen. Browser notifications work independently."],
     ['Start a session', "Start focus from the widget. Pause if you’re interrupted and resume when ready. When time runs out, take the break before returning to your draft."]],
    [['Focus', '1–120 minutes. Try 45 minutes for a long writing task.'], ['Breaks', 'Short breaks can last 1–30 minutes and long breaks 5–60 minutes.'],
     ['Cycle', 'Choose 2–10 focus sessions before a long break. The default is four.']],
    'Timing changes apply to the next focus session. The current session and its break keep their original lengths.',
    'If alerts are silent, check mute, preview volume and system sound. For missing notifications, check the browser and operating system permissions.'], [
    'ركّز مع بومودورو', "اختر مهمة واحدة، مثل كتابة المقدمة. خصّص لها 25 دقيقة، ثم استرح 5 دقائق. بعد أربع جلسات تركيز تصبح الاستراحة 15 دقيقة.", 'مكتبة الويدجتس ← بومودورو ← الإعدادات',
    [['اختر شكل المؤقّت', "اختر الحلقة إذا أردت تقدير الوقت بنظرة سريعة، أو الساعة المتقلبة إذا كنت تفضّل الأرقام. تغيير الشكل يحافظ على مدة الجلسة."],
     ['اضبط الوقت', "جرّب المدد الافتراضية أولًا. إذا احتجت إلى 40 دقيقة للكتابة، افتح «الوقت» واختر «مخصص» واكتب 40 ثم احفظ."],
     ['اضبط التنبيهات', "جرّب صوتين مختلفين لتعرف متى تستريح ومتى تعود للعمل دون النظر إلى الشاشة. يمكنك تشغيل إشعارات المتصفح بشكل مستقل."],
     ['ابدأ جلسة', "ابدأ التركيز من الويدجت. إذا قوطعت، أوقف العد مؤقتًا ثم استأنفه. عند انتهاء الجلسة خذ الاستراحة قبل متابعة الكتابة."]],
    [['التركيز', 'من دقيقة إلى 120 دقيقة. جرّب 45 دقيقة لمهمة كتابة طويلة.'], ['الاستراحات', 'القصيرة من دقيقة إلى 30 دقيقة والطويلة من 5 إلى 60 دقيقة.'],
     ['الدورة', 'من جلستين إلى 10 جلسات قبل الاستراحة الطويلة. العدد الافتراضي أربع جلسات.']],
    'يبدأ تطبيق المدد الجديدة من جلسة التركيز التالية. تظل مدة الجلسة الحالية واستراحتها كما كانت.',
    'إذا لم تسمع التنبيه فراجع الكتم ومستوى الصوت وجرّب المعاينة. إذا غاب الإشعار فراجع أذونات المتصفح ونظام التشغيل.'])

add('calendar', [
    'Plan your calendar', "Have a review next Thursday? Add it to the calendar, then see how the week view marks a day with an event.", 'Calendar → Open agenda',
    [['Choose a day', "Select Thursday on the calendar. Check the date at the top of Agenda, especially if you mean next week."],
     ['Add an event', "Enter Project review, set the time to 10 am and choose Add event. Look for it in that day’s agenda."],
     ['Review the month', "Use the month arrows to look further ahead. Select Today to return, then reopen the review date to check the time."]],
    [['Calendar', 'The weekly view shows upcoming events. A marker identifies days with events.'], ['Week and prayer', 'See the week together with the next prayer countdown.'],
     ['Gregorian and Hijri calendars', 'Choose either month view in the library. Open a date to inspect its agenda.']],
    'On a compact widget the weekday label may be shortened. Check the day number before adding an event.',
    'If an event seems missing, reopen its date in Agenda. The compact widget only has room for a summary.'], [
    'خطّط في التقويم', "لديك مراجعة الخميس القادم؟ أضف الموعد ثم ارجع إلى عرض الأسبوع لترى كيف تميّز الأيام التي بها أحداث.", 'التقويم ← فتح الأجندة',
    [['اختر اليوم', "اختر الخميس المطلوب من التقويم. راجع التاريخ أعلى الأجندة، خصوصًا إذا كان الموعد في الأسبوع المقبل."],
     ['أضف موعدًا', "اكتب «مراجعة المشروع» وحدّد الساعة العاشرة ثم اضغط «إضافة موعد». يظهر الموعد ضمن أحداث ذلك اليوم."],
     ['راجع الشهر', "تنقّل بين الشهور للبحث عن موعد بعيد. اضغط «اليوم» للعودة، ثم افتح تاريخ المراجعة للتأكد من الوقت."]],
    [['التقويم', 'يعرض الأسبوع والأحداث القادمة. تميّز العلامة الأيام التي بها أحداث.'], ['الأسبوع والصلاة', 'راجع أيام الأسبوع والوقت المتبقي للصلاة القادمة معًا.'],
     ['التقويمان الميلادي والهجري', 'اختر عرض الشهر المناسب من المكتبة، ثم افتح يومًا لمراجعة مواعيده.']],
    'قد يُختصر اسم اليوم عند تصغير الويدجت. راجع رقم اليوم قبل إضافة الحدث.',
    'إذا لم تجد موعدًا فافتح تاريخه في الأجندة. تعرض الأداة المصغّرة ملخّصًا فقط.'])

add('prayer', [
    'Set up prayer times', "After a trip, your clock can be right while prayer times still reflect your previous city. Check the location and calculation method first.", 'Settings → Prayer times',
    [['Set your location', "Choose your city manually or allow location detection. Check that the time zone matches the city."],
     ['Check the calculation', "Save the calculation method used in your area. Compare the next prayer time with the local timetable you follow."],
     ['Show the countdown', "Add Week and prayer to see the countdown beside your events. Open it to view the full daily schedule."],
     ['Review reminders', "Preview the Adhan and choose which prayers should play it. For a separate night reminder, open Qiyam al-Layl."]],
    [['Qiyam al-Layl', 'Check when the last third of the night begins. Set a reminder and open the supplications to read or copy one.'],
     ['Adhan', 'Preview the recording, select the prayers that should play it and adjust individual prayer times in minutes if needed.'],
     ['Location', 'Recheck the city and time zone after travel.'], ['Audio', 'Use the speaker control to mute or restore the prayer sound independently of Pomodoro.']],
    'Use Week and prayer to keep the next prayer visible alongside your calendar.',
    'If times differ, verify location, time zone and calculation method before adjusting any alert.'], [
    'اضبط مواقيت الصلاة', "بعد السفر قد يختلف وقت الصلاة حتى لو كانت ساعة الجهاز صحيحة. راجع المدينة وطريقة الحساب قبل ضبط التنبيهات.", 'الإعدادات ← مواقيت الصلاة',
    [['حدّد الموقع', "اختر مدينتك يدويًا أو اسمح باكتشاف موقعك. تأكد أن المنطقة الزمنية تخص المدينة المختارة."],
     ['راجع الحساب', "اختر طريقة الحساب المعتمدة في منطقتك واحفظ. قارن توقيت الصلاة القادمة بالجدول المحلي الذي تتبعه."],
     ['اعرض الوقت المتبقي', "أضف «الأسبوع والصلاة» إذا أردت رؤية العد التنازلي بجانب مواعيدك. افتحه لعرض جدول اليوم كاملًا."],
     ['راجع التنبيهات', "جرّب صوت الأذان وحدّد الصلوات التي تريد التنبيه لها. لتذكير منفصل في الليل، افتح «قيام الليل»."]],
    [['قيام الليل', 'راجع بداية الثلث الأخير من الليل واضبط التذكير. افتح الأدعية لقراءة دعاء أو نسخه.'],
     ['الأذان', 'جرّب التسجيل وحدّد الصلوات التي تريد سماع الأذان لها. يمكنك ضبط توقيت كل صلاة بالدقائق عند الحاجة.'],
     ['الموقع', 'راجع المدينة والمنطقة الزمنية بعد السفر.'], ['الصوت', 'استخدم زر السماعة لكتم الأذان أو إعادة تشغيل صوته بشكل مستقل عن بومودورو.']],
    'استخدم «الأسبوع والصلاة» لعرض الصلاة القادمة بجانب التقويم.',
    'إذا اختلفت المواقيت فراجع المدينة والمنطقة الزمنية وطريقة الحساب قبل تعديل أي تنبيه.'])
