"""Widget library, focus and calendar workflows."""
topics = []

def add(key, en, ar):
    topics.append(dict(id=key, en=en, ar=ar))

add('widgets', [
    'Build your widget layout', 'Keep today’s tasks, your next event and a timer above your links. Add just the tools you use.', 'Workspace → Add widgets → Widget library',
    [['Choose a widget', 'Select Add under its preview. Added means the widget is already on the grid.'],
     ['Arrange the grid', 'Use the dotted handle to move the widget to an available cell. Use the resize control to adjust its footprint.'],
     ['Pick your priorities', 'In Today’s priorities, choose up to three tasks from your notes, then save. Tick a task as you finish it.'],
     ['Track a task', 'Start its timer in a note. Focus now shows elapsed time. Use Choose timer to switch between tasks.']],
    [['Planning', 'Calendar, Week and prayer, and the Gregorian and Hijri month views give different levels of detail.'],
     ['Focus', 'Focus now tracks a task. Pomodoro counts down alternating focus sessions and breaks.'],
     ['Shortcuts', 'Search finds saved items. Work sessions reopens a saved group of tabs. Daily encouragement displays a message.'],
     ['Prayer times', 'Set your location to see the next prayer and countdown.']],
    'Try pairing Today’s priorities with Focus now. You can hide a widget and add it back from the library later.',
    'If there is no room, resize or hide a widget to make space. If the priorities list is empty, add checklist items to a note first.'], [
    'رتّب الويدجتس', 'ضع مهام اليوم وموعدك القادم والمؤقّت فوق روابطك. اختر الأدوات التي تحتاجها يوميًا.', 'مساحة العمل ← إضافة ويدجت ← مكتبة الويدجتس',
    [['اختر الأداة', 'اضغط «إضافة» أسفل المعاينة. تعني «مضافة» أن الأداة موجودة بالفعل في الشبكة.'],
     ['رتّب الشبكة', 'اسحب من المقبض المنقّط إلى خانة متاحة. استخدم أداة تغيير الحجم لضبط المساحة.'],
     ['حدّد أولوياتك', 'من «أولويات اليوم» اختر حتى ثلاث مهام من ملاحظاتك واحفظها. ضع علامة على المهمة عند إنجازها.'],
     ['تابع الوقت', 'ابدأ مؤقّت المهمة من الملاحظة. يعرض «التركيز الآن» الوقت المنقضي، ويمكنك اختيار مؤقّت مهمة أخرى.']],
    [['التخطيط', 'اختر التقويم أو الأسبوع والصلاة أو عرض الشهر الميلادي أو الهجري بحسب التفاصيل التي تحتاجها.'],
     ['التركيز', 'يتابع «التركيز الآن» وقت المهمة. يعدّ بومودورو الوقت المتبقي لجلسات التركيز والاستراحات.'],
     ['الاختصارات', 'البحث للعثور على عناصر محفوظة، وجلسات العمل لفتح تبويبات مجموعة، ورسالة اليوم للتشجيع.'],
     ['مواقيت الصلاة', 'حدّد موقعك لعرض الصلاة القادمة والوقت المتبقي.']],
    'جرّب وضع «أولويات اليوم» بجوار «التركيز الآن». يمكنك إخفاء أداة وإضافتها لاحقًا من المكتبة.',
    'إذا لم تتوفر مساحة فصغّر أداة أو أخفها. إذا كانت قائمة الأولويات فارغة فأضف مهام إلى ملاحظة أولًا.'])

add('pomodoro', [
    'Focus with Pomodoro', 'Work on one task for 25 minutes, then rest for 5. After four focus sessions, take a longer 15-minute break.', 'Widget library → Pomodoro → Settings',
    [['Choose a timer style', 'Compare Progress bar, Ring and Flip clock. The display changes while the schedule stays the same.'],
     ['Set the rhythm', 'In Time, choose 25, 45 or 60 minutes, or select Custom and enter your own duration. Adjust both breaks and the number of sessions, then save.'],
     ['Set alerts', 'Preview the sounds for the end of focus and the end of a break. Set the volume. Browser notifications have a separate switch.'],
     ['Start a session', 'Return to the widget and start focus. Pause if interrupted and resume when ready. Follow the break prompt when the countdown ends.']],
    [['Focus', '1–120 minutes. Try 45 minutes for a long writing task.'], ['Breaks', 'Short breaks can last 1–30 minutes and long breaks 5–60 minutes.'],
     ['Cycle', 'Choose 2–10 focus sessions before a long break. The default is four.']],
    'Timing changes apply to the next focus session. The current session and its break keep their original lengths.',
    'If alerts are silent, check mute, preview volume and system sound. For missing notifications, check the browser and operating system permissions.'], [
    'ركّز مع بومودورو', 'ركّز على مهمة واحدة لمدة 25 دقيقة ثم استرح 5 دقائق. بعد أربع جلسات تركيز خذ استراحة أطول مدتها 15 دقيقة.', 'مكتبة الويدجتس ← بومودورو ← الإعدادات',
    [['اختر شكل المؤقّت', 'قارن بين شريط التقدم والحلقة والساعة المتقلبة. يتغير العرض وتظل المدد كما هي.'],
     ['اضبط الوقت', 'من «الوقت» اختر 25 أو 45 أو 60 دقيقة، أو اختر «مخصص» واكتب المدة. اضبط الاستراحتين وعدد الجلسات ثم احفظ.'],
     ['اضبط التنبيهات', 'جرّب صوت نهاية التركيز وصوت نهاية الاستراحة واضبط مستوى الصوت. لإشعارات المتصفح مفتاح مستقل.'],
     ['ابدأ جلسة', 'ارجع للويدجت وابدأ التركيز. أوقف العد مؤقتًا عند المقاطعة واستأنفه عندما تكون مستعدًا. اتبع تعليمات الاستراحة عند انتهاء الوقت.']],
    [['التركيز', 'من دقيقة إلى 120 دقيقة. جرّب 45 دقيقة لمهمة كتابة طويلة.'], ['الاستراحات', 'القصيرة من دقيقة إلى 30 دقيقة والطويلة من 5 إلى 60 دقيقة.'],
     ['الدورة', 'من جلستين إلى 10 جلسات قبل الاستراحة الطويلة. العدد الافتراضي أربع جلسات.']],
    'يبدأ تطبيق المدد الجديدة من جلسة التركيز التالية. تظل مدة الجلسة الحالية واستراحتها كما كانت.',
    'إذا لم تسمع التنبيه فراجع الكتم ومستوى الصوت وجرّب المعاينة. إذا غاب الإشعار فراجع أذونات المتصفح ونظام التشغيل.'])

add('calendar', [
    'Plan your calendar', 'See the week at a glance or open a day to add an event. Use the monthly views for dates further ahead.', 'Calendar → Open agenda',
    [['Choose a day', 'Select a date in the week or month. Check the date in Agenda before entering a title.'],
     ['Add an event', 'Enter an event title and time, then select Add event. Look for the new entry on that date.'],
     ['Review the month', 'Use the previous and next controls. Select Today to return to the current date.']],
    [['Calendar', 'The weekly view shows upcoming events. A marker identifies days with events.'], ['Week and prayer', 'See the week together with the next prayer countdown.'],
     ['Gregorian and Hijri calendars', 'Choose either month view in the library. Open a date to inspect its agenda.']],
    'On a compact widget the weekday label may be shortened. Check the day number before adding an event.',
    'If an event seems missing, reopen its date in Agenda. The compact widget only has room for a summary.'], [
    'خطّط في التقويم', 'راجع الأسبوع أو افتح يومًا لإضافة موعد. استخدم التقويم الشهري للتخطيط للأيام البعيدة.', 'التقويم ← فتح الأجندة',
    [['اختر اليوم', 'اختر تاريخًا من الأسبوع أو الشهر. راجع التاريخ في الأجندة قبل كتابة العنوان.'],
     ['أضف موعدًا', 'اكتب عنوان الحدث وحدّد الوقت ثم اضغط «إضافة موعد». تأكد من ظهور الموعد في اليوم المطلوب.'],
     ['راجع الشهر', 'تنقّل بين الشهر السابق والتالي. اضغط «اليوم» للعودة إلى التاريخ الحالي.']],
    [['التقويم', 'يعرض الأسبوع والأحداث القادمة. تميّز العلامة الأيام التي بها أحداث.'], ['الأسبوع والصلاة', 'راجع أيام الأسبوع والوقت المتبقي للصلاة القادمة معًا.'],
     ['التقويمان الميلادي والهجري', 'اختر عرض الشهر المناسب من المكتبة، ثم افتح يومًا لمراجعة مواعيده.']],
    'قد يُختصر اسم اليوم عند تصغير الويدجت. راجع رقم اليوم قبل إضافة الحدث.',
    'إذا لم تجد موعدًا فافتح تاريخه في الأجندة. تعرض الأداة المصغّرة ملخّصًا فقط.'])

add('prayer', [
    'Set up prayer times', 'Use your city, time zone and calculation method to display the daily schedule and next prayer.', 'Settings → Prayer times',
    [['Set your location', 'Choose a city or use location detection if you want to grant access. Verify the time zone.'],
     ['Check the calculation', 'Choose the method used in your area. Save and compare today’s times with your local timetable.'],
     ['Show the countdown', 'Add Prayer times or Week and prayer. Open the countdown to see the detailed schedule.'],
     ['Review reminders', 'Check the sound control and Adhan voice. Open Qiyam al-Layl for the night schedule and reminder options.']],
    [['Qiyam al-Layl', 'Check when the last third of the night begins. Set a reminder and open the supplications to read or copy one.'],
     ['Adhan', 'Preview the recording, select the prayers that should play it and adjust individual prayer times in minutes if needed.'],
     ['Location', 'Recheck the city and time zone after travel.'], ['Audio', 'Use the speaker control to mute or restore the prayer sound independently of Pomodoro.']],
    'Use Week and prayer to keep the next prayer visible alongside your calendar.',
    'If times differ, verify location, time zone and calculation method before adjusting any alert.'], [
    'اضبط مواقيت الصلاة', 'حدّد مدينتك والمنطقة الزمنية وطريقة الحساب لعرض مواقيت اليوم والصلاة القادمة.', 'الإعدادات ← مواقيت الصلاة',
    [['حدّد الموقع', 'اختر مدينة أو اسمح باكتشاف الموقع إذا رغبت. تأكد من المنطقة الزمنية.'],
     ['راجع الحساب', 'اختر طريقة الحساب المتّبعة في منطقتك. احفظ الإعدادات وقارن مواقيت اليوم بالتوقيت المحلي المعتمد.'],
     ['اعرض الوقت المتبقي', 'أضف «مواقيت الصلاة» أو «الأسبوع والصلاة». افتح العد التنازلي لعرض تفاصيل اليوم.'],
     ['راجع التنبيهات', 'راجع زر الصوت وصوت الأذان. افتح «قيام الليل» لعرض أوقات الليل وخيارات التذكير.']],
    [['قيام الليل', 'راجع بداية الثلث الأخير من الليل واضبط التذكير. افتح الأدعية لقراءة دعاء أو نسخه.'],
     ['الأذان', 'جرّب التسجيل وحدّد الصلوات التي تريد سماع الأذان لها. يمكنك ضبط توقيت كل صلاة بالدقائق عند الحاجة.'],
     ['الموقع', 'راجع المدينة والمنطقة الزمنية بعد السفر.'], ['الصوت', 'استخدم زر السماعة لكتم الأذان أو إعادة تشغيل صوته بشكل مستقل عن بومودورو.']],
    'استخدم «الأسبوع والصلاة» لعرض الصلاة القادمة بجانب التقويم.',
    'إذا اختلفت المواقيت فراجع المدينة والمنطقة الزمنية وطريقة الحساب قبل تعديل أي تنبيه.'])
