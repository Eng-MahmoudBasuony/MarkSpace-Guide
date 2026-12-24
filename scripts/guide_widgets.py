"""Widget library, focus and calendar workflows."""
topics = []

def add(key, en, ar):
    topics.append(dict(id=key, en=en, ar=ar))

add('widgets', [
    'Build your widget layout', "Add Today’s priorities to see your tasks and Focus now to track time on the current task.", 'Workspace → Add widgets → Widget library',
    [['Choose a widget', "Open the widget library. Click Add under Today’s priorities and Focus now. Added means the widget is already on the page."],
     ['Arrange the grid', "Drag each widget by the dots at the top. If the two don’t fit side by side, resize one."],
     ['Pick your priorities', "Open Today’s priorities, choose one to three checklist items and save."],
     ['Track a task', "Start a timer in your note. Focus now shows elapsed time. If several timers are running, select the one to display."]],
    [['Planning', 'Calendar, Week and prayer, and the Gregorian and Hijri month views give different levels of detail.'],
     ['Focus', 'Focus now tracks a task. Pomodoro counts down alternating focus sessions and breaks.'],
     ['Shortcuts', 'Search finds saved items. Work sessions reopens a saved group of tabs. Daily encouragement displays a message.'],
     ['Prayer times', 'Set your location to see the next prayer and countdown.']],
    'Try pairing Today’s priorities with Focus now. You can hide a widget and add it back from the library later.',
    'If there is no room, resize or hide a widget to make space. If the priorities list is empty, add checklist items to a note first.'], [
    'رتّب الويدجتس', "أضف «أولويات اليوم» لعرض مهامك، و«التركيز الآن» لمتابعة وقت المهمة الحالية.", 'مساحة العمل ← إضافة ويدجت ← مكتبة الويدجتس',
    [['اختر الأداة', "افتح مكتبة الويدجتس واضغط «إضافة» تحت «أولويات اليوم» و«التركيز الآن». كلمة «مضافة» تعني أن الأداة موجودة بالفعل."],
     ['رتّب الشبكة', "اسحب كل أداة من النقاط أعلى البطاقة. إذا لم تتّسعا جنبًا إلى جنب، صغّر إحداهما."],
     ['حدّد أولوياتك', "افتح «أولويات اليوم» واختر من مهمة إلى ثلاث مهام من قوائمك، ثم احفظ."],
     ['تابع الوقت', "شغّل مؤقّت المهمة من الملاحظة. يظهر الوقت في «التركيز الآن». إذا شغّلت أكثر من مؤقّت، اختر المهمة التي تريد متابعتها."]],
    [['التخطيط', 'اختر التقويم أو الأسبوع والصلاة أو عرض الشهر الميلادي أو الهجري بحسب التفاصيل التي تحتاجها.'],
     ['التركيز', 'يتابع «التركيز الآن» وقت المهمة. يعدّ بومودورو الوقت المتبقي لجلسات التركيز والاستراحات.'],
     ['الاختصارات', 'البحث للعثور على عناصر محفوظة، وجلسات العمل لفتح تبويبات مجموعة، ورسالة اليوم للتشجيع.'],
     ['مواقيت الصلاة', 'حدّد موقعك لعرض الصلاة القادمة والوقت المتبقي.']],
    'جرّب وضع «أولويات اليوم» بجوار «التركيز الآن». يمكنك إخفاء أداة وإضافتها لاحقًا من المكتبة.',
    'إذا لم تتوفر مساحة فصغّر أداة أو أخفها. إذا كانت قائمة الأولويات فارغة فأضف مهام إلى ملاحظة أولًا.'])

add('pomodoro', [
    'Focus with Pomodoro', "Pick one task, like drafting an introduction. Work for 25 minutes and rest for 5. After four focus sessions, you get a 15-minute break.", 'Widget library → Pomodoro → Settings',
    [['Choose a timer style', "Open Pomodoro settings. Choose the progress bar, ring or flip clock. The timer duration stays the same."],
     ['Set the rhythm', "Open Time. Keep the 25-minute focus period or choose Custom and enter the minutes. Set the break lengths and session count, then save."],
     ['Set alerts', "Choose a sound for each phase and preview it. You can enable browser notifications separately."],
     ['Start a session', "Start focus on the widget. Pause and resume as needed. When the countdown ends, start your break."]],
    [['Focus', '1–120 minutes. Try 45 minutes for a long writing task.'], ['Breaks', 'Short breaks can last 1–30 minutes and long breaks 5–60 minutes.'],
     ['Cycle', 'Choose 2–10 focus sessions before a long break. The default is four.']],
    'Timing changes apply to the next focus session. The current session and its break keep their original lengths.',
    'If alerts are silent, check mute, preview volume and system sound. For missing notifications, check the browser and operating system permissions.'], [
    'ركّز مع بومودورو', "اختر مهمة واحدة، مثل كتابة المقدمة. خصّص لها 25 دقيقة، ثم استرح 5 دقائق. بعد أربع جلسات تركيز تصبح الاستراحة 15 دقيقة.", 'مكتبة الويدجتس ← بومودورو ← الإعدادات',
    [['اختر شكل المؤقّت', "افتح إعدادات بومودورو واختر شريط التقدم أو الحلقة أو الساعة المتقلبة. تغيير الشكل لا يغيّر مدة الجلسة."],
     ['اضبط الوقت', "افتح تبويب الوقت. اترك مدة التركيز 25 دقيقة أو اختر «مخصص» وأدخل عدد الدقائق. اضبط الاستراحات وعدد الجلسات ثم احفظ."],
     ['اضبط التنبيهات', "اختر صوتًا لنهاية التركيز وآخر لنهاية الاستراحة. جرّب كل صوت بزر المعاينة. يمكنك تشغيل إشعارات المتصفح بشكل مستقل."],
     ['ابدأ جلسة', "اضغط «ابدأ التركيز» على الويدجت. يمكنك إيقاف العد مؤقتًا واستئنافه. عندما ينتهي الوقت، ابدأ الاستراحة."]],
    [['التركيز', 'من دقيقة إلى 120 دقيقة. جرّب 45 دقيقة لمهمة كتابة طويلة.'], ['الاستراحات', 'القصيرة من دقيقة إلى 30 دقيقة والطويلة من 5 إلى 60 دقيقة.'],
     ['الدورة', 'من جلستين إلى 10 جلسات قبل الاستراحة الطويلة. العدد الافتراضي أربع جلسات.']],
    'يبدأ تطبيق المدد الجديدة من جلسة التركيز التالية. تظل مدة الجلسة الحالية واستراحتها كما كانت.',
    'إذا لم تسمع التنبيه فراجع الكتم ومستوى الصوت وجرّب المعاينة. إذا غاب الإشعار فراجع أذونات المتصفح ونظام التشغيل.'])

add('calendar', [
    'Plan your calendar', "Add an event and check that it appears on the right day at the right time.", 'Calendar → Open agenda',
    [['Choose a day', "Click the day in the calendar. Check the date at the top of the agenda."],
     ['Add an event', "Enter the event name and time. Click Add event and check that it appears under the selected date."],
     ['Review the month', "Use the arrows to change months. Click Today to return to the current date."]],
    [['Calendar', 'The weekly view shows upcoming events. A marker identifies days with events.'], ['Week and prayer', 'See the week together with the next prayer countdown.'],
     ['Gregorian and Hijri calendars', 'Choose either month view in the library. Open a date to inspect its agenda.']],
    'On a compact widget the weekday label may be shortened. Check the day number before adding an event.',
    'If an event seems missing, reopen its date in Agenda. The compact widget only has room for a summary.'], [
    'خطّط في التقويم', "أضف موعدًا إلى التقويم وتأكد أنه يظهر في اليوم والساعة اللذين اخترتهما.", 'التقويم ← فتح الأجندة',
    [['اختر اليوم', "اضغط يوم الموعد في التقويم. تأكد من التاريخ أعلى الأجندة."],
     ['أضف موعدًا', "اكتب اسم الموعد وحدّد الساعة ثم اضغط «إضافة موعد». سيظهر الموعد ضمن أحداث اليوم المحدد."],
     ['راجع الشهر', "استخدم السهمين للتنقل بين الشهور. اضغط «اليوم» للعودة إلى تاريخ اليوم."]],
    [['التقويم', 'يعرض الأسبوع والأحداث القادمة. تميّز العلامة الأيام التي بها أحداث.'], ['الأسبوع والصلاة', 'راجع أيام الأسبوع والوقت المتبقي للصلاة القادمة معًا.'],
     ['التقويمان الميلادي والهجري', 'اختر عرض الشهر المناسب من المكتبة، ثم افتح يومًا لمراجعة مواعيده.']],
    'قد يُختصر اسم اليوم عند تصغير الويدجت. راجع رقم اليوم قبل إضافة الحدث.',
    'إذا لم تجد موعدًا فافتح تاريخه في الأجندة. تعرض الأداة المصغّرة ملخّصًا فقط.'])

add('prayer', [
    'Set up prayer times', "Set your city and calculation method to see the next prayer time and choose alerts.", 'Settings → Prayer times',
    [['Set your location', "In Prayer times, select your city or allow location detection. Check the time zone."],
     ['Check the calculation', "Select and save your local calculation method. Compare the next prayer time with your local timetable."],
     ['Show the countdown', "Add Week and prayer from the widget library. It shows the next prayer countdown. Open it for the day’s prayer times."],
     ['Review reminders', "Preview the Adhan and select the prayers that should play it. Open Qiyam al-Layl for a separate night reminder."]],
    [['Qiyam al-Layl', 'Check when the last third of the night begins. Set a reminder and open the supplications to read or copy one.'],
     ['Adhan', 'Preview the recording, select the prayers that should play it and adjust individual prayer times in minutes if needed.'],
     ['Location', 'Recheck the city and time zone after travel.'], ['Audio', 'Use the speaker control to mute or restore the prayer sound independently of Pomodoro.']],
    '',
    'If times differ, verify location, time zone and calculation method before adjusting any alert.'], [
    'اضبط مواقيت الصلاة', "حدّد مدينتك وطريقة الحساب لعرض وقت الصلاة القادمة وضبط التنبيهات.", 'الإعدادات ← مواقيت الصلاة',
    [['حدّد الموقع', "من «مواقيت الصلاة»، اختر مدينتك أو اسمح بتحديد موقعك. تأكد أن المنطقة الزمنية تخص مدينتك."],
     ['راجع الحساب', "اختر طريقة الحساب المعتمدة في منطقتك واحفظها. قارن وقت الصلاة القادمة بجدول منطقتك."],
     ['اعرض الوقت المتبقي', "أضف «الأسبوع والصلاة» من مكتبة الويدجتس. تعرض الأداة الوقت المتبقي للصلاة القادمة. افتحها لرؤية مواقيت اليوم."],
     ['راجع التنبيهات', "عاين صوت الأذان وحدّد الصلوات التي تريد سماعه عندها. لضبط تذكير مستقل، افتح «قيام الليل»."]],
    [['قيام الليل', 'راجع بداية الثلث الأخير من الليل واضبط التذكير. افتح الأدعية لقراءة دعاء أو نسخه.'],
     ['الأذان', 'جرّب التسجيل وحدّد الصلوات التي تريد سماع الأذان لها. يمكنك ضبط توقيت كل صلاة بالدقائق عند الحاجة.'],
     ['الموقع', 'راجع المدينة والمنطقة الزمنية بعد السفر.'], ['الصوت', 'استخدم زر السماعة لكتم الأذان أو إعادة تشغيل صوته بشكل مستقل عن بومودورو.']],
    '',
    'إذا اختلفت المواقيت فراجع المدينة والمنطقة الزمنية وطريقة الحساب قبل تعديل أي تنبيه.'])
