"""Parallel English and Arabic handbook chapters for personalization, data and help."""
topics = []


def add(slug, en, ar):
    topics.append(dict(id=slug, en=en, ar=ar))


add('appearance', [
    'Themes & language', "If folder names are hard to read, try changing the card size before giving up your favorite wallpaper.", 'Settings → Language & appearance',
    [['Pick a language', "Choose English, Arabic or the system language. In Arabic, navigation starts on the right."],
     ['Choose a theme', "Choose a glass theme from the top bar. Open a menu over your own photo to judge how easily you can read it."],
     ['Adjust card size and spacing', "Watch the longest name in the preview. Larger cards give it more room. Smaller cards fit more items per row."],
     ['Check a narrow window', "Resize the window as you would when working beside another app. Check that you can read the folder name and reach its menu."]],
    [['Classic', 'The original MarkSpace controls and surfaces.'], ['Liquid Glass MarkSpace', 'Translucent panels with the familiar green tint.'],
     ['Liquid Glass Dark', 'Deep neutral surfaces with bright labels.'], ['Liquid Glass Gray', 'A lighter charcoal variation of the dark theme.']],
    'Keep a folder’s custom cover when changing themes. Edit that folder’s appearance separately if you want a different cover.',
    'If text disappears against a busy photo, adjust the wallpaper overlay or blur. For distracting transitions, reduce motion.'], [
    'السمات واللغة', "إذا كان عنوان المجلد يصعب قراءته، جرّب تغيير حجم البطاقة قبل تغيير خلفيتك المفضلة.", 'الإعدادات ← اللغة والمظهر',
    [['اختر اللغة', "اختر العربية أو الإنجليزية، أو اترك اللغة تتبع النظام. عند اختيار العربية ستجد عناصر التنقّل تبدأ من اليمين."],
     ['جرّب سمة', "افتح قائمة السمات من الشريط العلوي. جرّب سمة زجاجية وافتح قائمة فوق صورتك لترى إن كانت الكلمات واضحة."],
     ['اضبط الحجم والمسافات', "راقب أطول عنوان في المعاينة. كبّر البطاقات لتمنحه مساحة، أو صغّرها إذا كنت تريد رؤية بطاقات أكثر في الصف."],
     ['ضيّق النافذة', "جرّب عرض النافذة الذي تعمل به عادةً بجوار تطبيق آخر. تأكد أن اسم المجلد وقائمته يظلان واضحين."]],
    [['Classic', 'المظهر الأصلي لأزرار MarkSpace ولوحاته.'], ['Liquid Glass MarkSpace', 'لوحات شفافة بدرجات MarkSpace الخضراء.'],
     ['Liquid Glass Dark', 'أسطح داكنة محايدة ونصوص فاتحة.'], ['Liquid Glass Gray', 'درجة رمادية أفتح من السمة الداكنة.']],
    'يحتفظ المجلد بغلافه المخصص عند تغيير السمة. يمكنك تعديل الغلاف من تخصيص المجلد نفسه.',
    'إذا صعبت قراءة النص فوق صورة مليئة بالتفاصيل، اضبط طبقة التعتيم أو التمويه. ويمكنك تقليل الحركة إذا شتّتتك الانتقالات.'])

add('backgrounds', [
    'Wallpaper rotation', "Want a different background every half hour, even offline? Try rotating two photos from your device.", 'Settings → Backgrounds → Rotating wallpapers',
    [['Build a collection', "In Favorites, choose Add from device. Add two JPEG, PNG or WebP files, each no larger than 12 MB."],
     ['Choose pictures for rotation', "Select both pictures. Later, you can uncheck a photo to skip it while keeping it in Favorites. Leave at least two selected."],
     ['Set the interval', "Select 30 minutes and preview Crossfade to see one image blend into the next. Then turn on rotation."],
     ['Try the controls', "Use the arrow to see the second picture right away. Pause to keep a favorite on screen, then resume rotation."]],
    [['Fixed background', 'Choose the default image, no image, a solid color, gradient or a single picture. Adjust brightness, overlay and blur.'],
     ['Random', 'Choose a provider and a topic such as mountains. MarkSpace reuses a set of results across changes.'],
     ['Transition', 'Crossfade blends the images. Gentle zoom adds movement. Slide moves them sideways. No motion switches directly.']],
    'For a predictable offline rotation, use only photos added from your device. Online images can still need a connection.',
    'Check the pause control and the selected count. With no workspace or settings tab visible, missed changes do not play in sequence when you return.'], [
    'تغيير الخلفيات', "تريد صورة مختلفة كل نصف ساعة حتى دون إنترنت؟ جرّب التغيير التلقائي بصورتين من جهازك.", 'الإعدادات ← الخلفيات ← الخلفيات المتغيّرة',
    [['كوّن مجموعتك', "من المفضلة اختر «إضافة من الجهاز» وأضف صورتين بصيغة JPEG أو PNG أو WebP، بحد أقصى 12 ميجابايت للصورة."],
     ['افتح «اختيار صور التغيير التلقائي»', "حدّد الصورتين. لاحقًا يمكنك استبعاد صورة بإزالة علامة الاختيار مع إبقائها في المفضلة. اترك صورتين محددتين على الأقل."],
     ['اضبط التوقيت', "اختر 30 دقيقة وعاين التلاشي التدريجي لترى كيف تحل صورة محل الأخرى، ثم فعّل التغيير التلقائي."],
     ['جرّب التحكم', "استخدم السهم للانتقال إلى الصورة الثانية فورًا. جرّب الإيقاف المؤقت عندما تعجبك صورة، ثم استأنف التغيير."]],
    [['خلفية ثابتة', 'اختر الصورة الافتراضية أو بدون صورة أو لونًا موحّدًا أو تدرّجًا أو صورة واحدة. اضبط السطوع والتعتيم والتمويه.'],
     ['عشوائي', 'اختر مصدرًا وموضوعًا مثل الجبال. يعيد MarkSpace استخدام مجموعة النتائج عند التنقّل.'],
     ['الانتقال', 'يمزج التلاشي الصورتين، ويضيف التكبير الهادئ حركة بسيطة، وينقل الانزلاق الصورة جانبيًا. اختر «بدون حركة» للتبديل المباشر.']],
    'للتغيير دون اتصال استخدم صورًا أضفتها من جهازك فقط. قد تحتاج صور الإنترنت إلى اتصال لعرضها.',
    'راجع الإيقاف المؤقت وعدد الصور المحددة. عند غياب تبويبات مساحة العمل والإعدادات عن الشاشة، لن تتوالى كل التغييرات الفائتة عند العودة.'])

add('providers', [
    'Photo search & limits', "Does seeing 18 photos cost 18 searches? One search can return all 18. Here’s how to read your balance before searching again.", 'Settings → Backgrounds → Explore wallpapers',
    [['Choose a source', "Choose Unsplash or Pexels after checking eligibility. If you don’t have a key, device photos work without an account."],
     ['Connect Unsplash', "For Unsplash, open Your apps on the developer site. If eligible, create an application and copy only the Access Key. Keep the Secret Key private."],
     ['Save the key', "Save the key in the matching provider’s panel. If the browser asks for access, review the permission before continuing."],
     ['Check the balance', "If photos already appeared, check the balance and last report time before clicking Search. Otherwise, search once for mountains and check the balance."]],
    [['Unsplash', 'The panel shows the latest hourly balance. Selecting an image can also use a request. The Access Key stays on this device.'],
     ['Pexels', 'Check current key availability and restrictions on wallpaper apps. The monthly balance comes from the provider. The hourly estimate uses activity on this device.'],
     ['Automatic searches', 'Random rotation requests up to 18 photos once a day. Automatic searches pause when half the allowance remains to leave room for manual searches. A cached set can keep rotating while new searches are paused.']],
    'A request is a call to the provider. For example, one search returning 18 results counts as one search request. Other devices using the same key can affect your balance.',
    'If no balance appears, verify site permission and the key type. At the limit, wait for the allowance to renew or choose local photos. Never post a key in a support request.'], [
    'بحث الصور والحصّة', "هل يستهلك عرض 18 صورة 18 طلب بحث؟ البحث الواحد قد يعيدها كلها في طلب واحد. تعرّف على طريقة قراءة الرصيد قبل البحث مرة أخرى.", 'الإعدادات ← الخلفيات ← استكشاف الخلفيات',
    [['اختر المصدر', "اختر Unsplash أو Pexels بعد مراجعة شروط الاستخدام. إذا لم يتوفر لك مفتاح، يمكنك استخدام صور الجهاز دون حساب."],
     ['اربط Unsplash', "إذا اخترت Unsplash، افتح Your apps في موقع المطورين. أنشئ تطبيقًا إن كنت مؤهلًا وانسخ Access Key فقط. احتفظ بالمفتاح السري لنفسك."],
     ['احفظ المفتاح', "الصق المفتاح في خانة الخدمة نفسها واحفظه. وافق على إذن الوصول إلى الخدمة إذا طلبه المتصفح وأردت المتابعة."],
     ['اقرأ الرصيد', "إذا ظهرت صور بالفعل، راجع الرصيد ووقت آخر تحديث قبل أن تضغط بحث. إذا لم تظهر، ابحث مرة واحدة عن «جبال» ثم راجع الرصيد."]],
    [['Unsplash', 'تعرض اللوحة آخر رصيد بالساعة. قد يُحتسب اختيار الصورة أيضًا كطلب. يبقى مفتاح الوصول على هذا الجهاز.'],
     ['Pexels', 'راجع توافر المفاتيح وقيود تطبيقات الخلفيات. يبلّغ المصدر بالرصيد الشهري ويُقدّر الاستهلاك بالساعة من نشاط هذا الجهاز.'],
     ['البحث التلقائي', 'يطلب التغيير العشوائي حتى 18 صورة مرة يوميًا. يتوقف البحث التلقائي عند بقاء نصف الحصّة لتتمكّن من البحث يدويًا. يمكن للمجموعة المحفوظة مواصلة التغيير عند توقّف البحث الجديد.']],
    'الطلب هو اتصال بخدمة الصور. مثلًا، بحث واحد يعرض 18 صورة يُحتسب طلب بحث واحدًا. استخدام المفتاح نفسه على أجهزة أخرى قد يغيّر الرصيد.',
    'إذا لم يظهر الرصيد فتحقق من إذن الموقع ونوع المفتاح. عند نفاد الحصة انتظر التجديد أو اختر صور جهازك. لا ترسل المفتاح في بلاغ الدعم.'])

add('sync', [
    'Google Drive sync', "Want a folder you move on your laptop to appear in the same place on your desktop? Connect both profiles to the same Google account and try a test folder first.", 'Settings → Storage & sync',
    [['Protect both profiles', "Before connecting, save a full backup from each workspace. Include the device name and date in each filename so you can tell them apart."],
     ['Connect the first profile', "Choose Google Drive on the first device. Check the email address, grant access and wait for the last successful sync time to appear."],
     ['Connect the second profile', "Connect the second device with the same account. If you see differences, compare the contents before agreeing to replace anything."],
     ['Verify a small change', "Create a Test folder, add one link and move the folder inside another. After sync finishes, check the path on the second device and confirm the link appears once."]],
    [['Timing', 'Choose a sync interval or trigger a manual sync. Scheduled work needs a running browser, connectivity and available Drive storage.'],
     ['Devices and status', 'Check connected devices, storage usage and pending changes before you repeat an edit on another device.'],
     ['Conflicts', 'If both profiles changed the same item, compare the two versions and choose which to keep for that item. Check independent changes separately.'],
     ['Pause', 'Pause updates on this device during maintenance. Resume explicitly when ready. Sign out to disconnect the account.']],
    'Browser bookmark sync can also propagate moves and deletions. Check both profiles before repeating a change that has yet to appear.',
    'If sync stops, check the account, last success and pause status on both devices. Reconnect if permission was revoked. Keep local copies until the two profiles agree.'], [
    'مزامنة Google Drive', "تريد أن يظهر المجلد الذي نقلته على الكمبيوتر الأول في مكانه الجديد على الثاني؟ اربط الجهازين بحساب Google نفسه وجرّب بمجلد فارغ أولًا.", 'الإعدادات ← التخزين والمزامنة',
    [['احفظ بيانات الجانبين', "قبل ربط الجهازين، احفظ نسخة كاملة من كل مساحة عمل. سمِّ كل ملف باسم الجهاز والتاريخ حتى تعرف أي نسخة تستعيدها."],
     ['اربط الملف الأول', "اختر Google Drive على الجهاز الأول. راجع عنوان البريد وامنح الإذن، ثم انتظر ظهور وقت آخر مزامنة ناجحة."],
     ['اربط الملف الثاني', "كرّر الخطوات بالحساب نفسه على الجهاز الثاني. إذا ظهرت اختلافات، قارن المحتوى قبل الموافقة على أي استبدال."],
     ['جرّب تغييرًا صغيرًا', "أنشئ مجلدًا باسم «تجربة» وأضف رابطًا واحدًا. انقله داخل مجلد آخر وانتظر المزامنة. على الجهاز الثاني تأكّد من المسار ومن وجود الرابط مرة واحدة."]],
    [['التوقيت', 'اختر فترة المزامنة أو ابدأ يدويًا. تحتاج الجدولة إلى متصفح يعمل واتصال بالإنترنت ومساحة متاحة في Drive.'],
     ['الأجهزة والحالة', 'راجع الأجهزة المتصلة والمساحة المستخدمة والتغييرات المعلّقة قبل تكرار التعديل على جهاز آخر.'],
     ['التعارضات', 'عند تعديل العنصر نفسه على الجانبين قارن النسختين واختر ما تريد الاحتفاظ به لهذا العنصر. راجع بقية التغييرات على حدة.'],
     ['الإيقاف المؤقت', 'أوقف التحديث على هذا الجهاز أثناء الصيانة واستأنفه بنفسك عند الانتهاء. سجّل الخروج لفصل الحساب.']],
    'قد تنقل مزامنة علامات المتصفح أيضًا عمليات النقل والحذف. راجع الجانبين قبل تكرار تغيير تأخّر ظهوره.',
    'إذا توقفت المزامنة فراجع الحساب ووقت آخر نجاح والإيقاف المؤقت على الجهازين. أعد الربط إذا أُلغي الإذن واحتفظ بنسخك حتى تتطابق البيانات.'])

add('backups', [
    'Backup & recovery', "Deleted a folder yesterday and added links today? Recover just the folder so you can keep today’s work.", 'Settings → Import & export',
    [['Save the current state', "Save a full backup of your current workspace somewhere private. This gives you a way back to today’s links if you pick the wrong snapshot."],
     ['Preview the source', "Choose a local file or a Drive backup from before the deletion. Find the folder in the preview and check its link count."],
     ['Choose the scope', "Select the folder and restore it as a separate copy. This lets you compare both versions before removing anything."],
     ['Verify the result', "Open a recovered link and the newest link you saved today. Check that both work before cleaning up duplicates."]],
    [['Full backup', 'Includes workspace data and may contain images, audio, prayer location and a Pexels key. Keep the file private.'],
     ['Import bookmarks', 'Review duplicates in the preview. Choose a new folder to inspect imported links separately, merge to combine them, or replace only after backing up the destination.'],
     ['Bookmark HTML', 'Other apps read links and folders. MarkSpace also embeds recovery data, including a saved location or Pexels key if configured. Keep both export formats private.'],
     ['Drive backup library', 'In Storage & sync, create a copy or schedule backups. Older copies may be permanently removed when the retention limit is exceeded.']],
    'Save an important recovery point to your device before lowering the number of Drive copies to keep.',
    'If a file fails validation, stop and try another intact copy. A full replacement can overwrite newer work and propagate through sync.'], [
    'النسخ والاسترجاع', "حذفت مجلدًا أمس وأضفت روابط جديدة اليوم؟ استرجع المجلد وحده حتى تحتفظ بعمل اليوم.", 'الإعدادات ← الاستيراد والتصدير',
    [['احفظ الوضع الحالي', "احفظ نسخة كاملة من وضعك الحالي في مكان خاص. هكذا يمكنك العودة إلى روابط اليوم إذا اخترت نسخة غير مناسبة."],
     ['عاين المصدر', "اختر ملفًا محليًا أو نسخة من Drive تسبق الحذف. ابحث في المعاينة عن اسم المجلد وراجع عدد الروابط."],
     ['حدّد نطاق الاستعادة', "حدّد المجلد واستعده كنسخة منفصلة. بهذه الطريقة تستطيع مقارنة النسختين قبل إزالة أي شيء."],
     ['تحقّق من النتيجة', "افتح رابطًا من المجلد المستعاد ثم راجع أحدث رابط حفظته اليوم. تأكد أن الاثنين يعملان قبل تنظيف أي نسخ مكررة."]],
    [['النسخة الكاملة', 'تشمل بيانات المساحة وقد تحتوي على صور وصوت وموقع الصلاة ومفتاح Pexels. احفظها في مكان خاص.'],
     ['استيراد علامات', 'راجع التكرارات في المعاينة. اختر مجلدًا جديدًا لفحص الروابط على حدة أو ادمجها بالموجود. احفظ نسخة من الوجهة قبل اختيار الاستبدال.'],
     ['ملف HTML', 'تقرأ التطبيقات الأخرى الروابط والمجلدات. يضمّن MarkSpace أيضًا بيانات الاستعادة، ومنها الموقع ومفتاح Pexels عند حفظهما. احتفظ بملفات الصيغتين في مكان خاص.'],
     ['مكتبة نسخ Drive', 'من التخزين والمزامنة أنشئ نسخة أو اضبط الجدولة. عند تجاوز حدّ الاحتفاظ قد تُحذف النسخ الأقدم نهائيًا.']],
    'نزّل النسخة المهمة إلى جهازك قبل تقليل عدد النسخ التي تحتفظ بها في Drive.',
    'إذا فشل التحقق من الملف فتوقف وجرّب نسخة سليمة أخرى. قد يستبدل الاسترجاع الكامل عملًا أحدث وينتقل التغيير بالمزامنة.'])

add('browsers', [
    'Switch browsers', "Moving from Chrome to Brave or Edge on desktop? A full MarkSpace backup lets you bring your workspace over without signing in to Google.", 'Source and destination → Settings → Import & export',
    [['Export at the source', "In Chrome, open Import & export and choose Full backup. Keep the original workspace intact until you’ve checked the new one."],
     ['Prepare the destination', "Install MarkSpace from the Chrome Web Store in the destination profile. Edge may ask you to allow extensions from other stores."],
     ['Inspect before importing', "Back up any work already in the new browser. Preview the Chrome file and check what will be imported before applying it."],
     ['Compare both windows', "Open both browsers side by side. Compare a nested folder, a note, a Quick Access group and a saved session. Open a new tab to check your workspace."]],
    [['One-time transfer', 'Use the file locally. Future edits remain separate unless you enable sync.'],
     ['Ongoing sync', 'Check that Google sign-in works in both profiles before relying on Drive. Browser settings can affect availability.'],
     ['Device setup', 'Recheck optional permissions and supply your Unsplash Access Key on the new profile. History and passwords stay with your browser.']],
    'If your browser has already imported bookmarks, compare a few paths before merging to avoid duplicates.',
    'If another dashboard opens, check which extension controls new tabs in the destination profile. Keep the source profile until verification is complete.'], [
    'الانتقال بين المتصفحات', "للانتقال من Chrome إلى Brave أو Edge مرة واحدة، استخدم نسخة كاملة من MarkSpace. يمكنك نقل مساحة العمل بهذه الطريقة دون تسجيل الدخول إلى Google.", 'المتصفحان ← الإعدادات ← الاستيراد والتصدير',
    [['صدّر من المتصفح الأصلي', "في Chrome افتح «الاستيراد والتصدير» واختر «نسخة احتياطية كاملة». اترك مساحة العمل الأصلية كما هي حتى تنتهي من المقارنة."],
     ['جهّز المتصفح الجديد', "افتح الملف الشخصي المطلوب في المتصفح الجديد وثبّت MarkSpace من متجر Chrome. قد يطلب Edge السماح بإضافات من متاجر أخرى."],
     ['عاين قبل الاستيراد', "إذا كان لديك عمل في المتصفح الجديد، احفظ نسخة منه أولًا. افتح ملف Chrome في المعاينة وراجع ما سيُضاف قبل الاستيراد."],
     ['قارن النافذتين', "افتح المتصفحين جنبًا إلى جنب. قارن مجلدًا فرعيًا وملاحظة ومجموعة وصول سريع وجلسة عمل. افتح تبويبًا جديدًا للتأكد من ظهور مساحتك."]],
    [['نقل مرة واحدة', 'استخدم الملف محليًا. تظل التعديلات التالية مستقلة ما لم تفعّل المزامنة.'],
     ['مزامنة مستمرة', 'تحقق من عمل تسجيل الدخول إلى Google في الملفين قبل الاعتماد على Drive. قد تؤثر إعدادات المتصفح على توفره.'],
     ['إعداد الجهاز', 'راجع الأذونات الاختيارية وأدخل مفتاح Unsplash في الملف الجديد. يبقى السجل وكلمات المرور لدى المتصفح.']],
    'إذا استورد المتصفح علاماتك مسبقًا فقارن بعض المسارات قبل الدمج لتجنب التكرار.',
    'إذا ظهرت لوحة أخرى فراجع الإضافة التي تتحكم في التبويب الجديد داخل الملف المطلوب. احتفظ بالملف الأصلي حتى تنتهي من التحقق.'])

add('privacy', [
    'Privacy & permissions', "Sharing a computer? Anyone who opens the same browser profile may be able to read your notes, even when you keep everything local.", 'Settings → Storage & sync · Browser → Extensions → MarkSpace → Details',
    [['Check the active profile', "Check the browser profile before adding private notes. Give each person on a shared computer a separate profile."],
     ['Review connected services', "In Storage & sync, check the email connected to Drive. To start locally, leave Drive disconnected and choose photos from your device."],
     ['Review optional access', "Open MarkSpace in your browser’s extension details. Review site access, especially after switching photo providers."]],
    [['Bookmarks', 'MarkSpace reads and edits browser bookmarks. Browser sync may pass edits to other devices even when Drive is disconnected.'],
     ['Tabs and notifications', 'Tab access supports choosing open tabs for work sessions. Notifications allow timer alerts. Check system notification settings too.'],
     ['Location', 'Prayer times can use device location. Choose a city manually if you prefer.'],
     ['Files and keys', 'A full backup can include personal data and the Pexels key. The Unsplash Access Key is excluded from sync and backups.']],
    'Before sharing a screenshot, hide account names, personal links, API keys and notes.',
    'If a feature stops after a permission change, reopen that feature and check the specific access it requests. Keep unrelated permissions unchanged.'], [
    'الخصوصية والأذونات', "هل تستخدم جهازًا مشتركًا؟ حتى لو حفظت بياناتك محليًا، يمكن لمن يفتح ملف المتصفح نفسه رؤية ملاحظاتك.", 'الإعدادات ← التخزين والمزامنة · المتصفح ← الإضافات ← MarkSpace ← التفاصيل',
    [['راجع الملف النشط', "راجع اسم الملف الشخصي في المتصفح قبل إضافة ملاحظات خاصة. خصّص ملفًا لكل مستخدم على الجهاز المشترك."],
     ['راجع الخدمات المتصلة', "من «التخزين والمزامنة» راجع البريد المرتبط بحساب Drive. إذا كنت تبدأ محليًا، يمكنك تركه دون ربط واختيار صور من جهازك."],
     ['راجع الأذونات الاختيارية', "افتح تفاصيل MarkSpace في صفحة إضافات المتصفح. راجع المواقع المسموح بها، خصوصًا إذا غيّرت خدمة الصور التي تستخدمها."]],
    [['العلامات', 'يقرأ MarkSpace علامات المتصفح ويعدّلها. قد ينقل المتصفح التغييرات لأجهزة أخرى حتى مع فصل Drive.'],
     ['التبويبات والإشعارات', 'يساعد إذن التبويبات في اختيار الصفحات المفتوحة لجلسات العمل. تتيح الإشعارات تنبيهات المؤقت. راجع إعدادات إشعارات النظام أيضًا.'],
     ['الموقع', 'يمكن لمواقيت الصلاة استخدام موقع الجهاز. اختر المدينة يدويًا إذا فضّلت ذلك.'],
     ['الملفات والمفاتيح', 'قد تشمل النسخة الكاملة بيانات خاصة ومفتاح Pexels. يُستبعد مفتاح Unsplash من المزامنة والنسخ الاحتياطية.']],
    'قبل مشاركة لقطة شاشة أخفِ أسماء الحسابات والروابط الخاصة والمفاتيح والملاحظات.',
    'إذا توقفت ميزة بعد تغيير إذن فافتحها مجددًا وراجع الوصول الذي تطلبه وحده. اترك الأذونات الأخرى كما هي.'])

add('troubleshooting', [
    'Troubleshooting', "A link hasn’t appeared on your second device. Before adding it again, check whether it’s missing or still waiting to sync.", 'New tab → Settings → About MarkSpace',
    [['Record the symptom', "Search for the domain on both devices. If the link turns up in another folder, check its path before making a copy. Note the browser and extension version."],
     ['Protect your work', "If the workspaces differ, save a separate backup from each device before any reset or reinstall."],
     ['Repeat one action', "Check the account and last successful sync time on each device. Once sync succeeds, open a fresh tab and repeat the search once."]],
    [['Missing link', 'Select saved bookmarks in search. Try a short title or domain and read the folder path. A link hidden from collections may still be pinned.'],
     ['Stale workspace', 'Check the active browser profile, Drive account, pause state and last successful sync before editing again.'],
     ['Silent timer', 'Preview the selected sound, check mute and volume, then check browser notifications and system Focus settings.'],
     ['Frozen wallpaper', 'Check for two selected favorites, resume rotation and test a device photo to isolate online access issues.']],
    'Include short reproduction steps and a cropped screenshot with a support report. Keep backups and keys private.',
    'If a restore preview looks incomplete, cancel it and keep the originals. Avoid clearing browser storage while investigating.'], [
    'حل المشكلات', "لم يظهر رابط على الجهاز الثاني؟ قبل إضافته مرة أخرى، تحقّق هل اختفى فعلًا أم تأخرت المزامنة.", 'تبويب جديد ← الإعدادات ← حول MarkSpace',
    [['سجّل المشكلة', "ابحث باسم الموقع على الجهازين. إذا وجدته في مجلد آخر، راجع المسار قبل إنشاء نسخة جديدة. دوّن إصدار الإضافة واسم المتصفح."],
     ['احمِ عملك', "إذا اختلفت البيانات، احفظ نسخة مستقلة من كل جهاز قبل إعادة الضبط أو التثبيت."],
     ['كرّر خطوة واحدة', "راجع الحساب ووقت آخر مزامنة ناجحة على الجهازين. بعد نجاح المزامنة افتح تبويبًا جديدًا وكرّر البحث مرة واحدة."]],
    [['رابط مفقود', 'اختر البحث في العلامات المحفوظة. اكتب جزءًا من الاسم أو النطاق وراجع مسار المجلد. قد يظل الرابط المخفي من المجموعات مثبّتًا.'],
     ['مساحة قديمة', 'تحقق من الملف النشط وحساب Drive والإيقاف المؤقت ووقت آخر مزامنة ناجحة قبل تعديل البيانات مجددًا.'],
     ['مؤقت بلا صوت', 'عاين النغمة وراجع الكتم ومستوى الصوت ثم إشعارات المتصفح ووضع التركيز في النظام.'],
     ['خلفية لا تتغير', 'تأكد من تحديد صورتين في المفضلة واستأنف التغيير وجرّب صورة من الجهاز للتحقق من تأثير الاتصال.']],
    'أرفق في بلاغ الدعم خطوات قصيرة ولقطة مقصوصة تخفي بياناتك. احتفظ بالنسخ والمفاتيح لنفسك.',
    'إذا بدت معاينة الاستعادة ناقصة فألغِ العملية واحتفظ بالأصول. تجنّب مسح بيانات المتصفح أثناء الفحص.'])

add('releases', [
    'Release notes', "Read about a wallpaper improvement but haven’t seen it yet? Compare your installed version with the release that introduced the change.", 'Settings → What’s new',
    [['Find the installed version', "Open What’s new and look for Installed version. Note the complete number, such as 1.38.7."],
     ['Open the release history', "Find that number in the release history. If you skipped updates, read the entries between your old version and the installed one."],
     ['Check the affected feature', "For example, version 1.38.7 addresses wallpaper flashes on startup. Once installed, open a new tab with your usual background to compare."]],
    [['Installed version', 'The version actually running in this browser profile.'], ['Store listing', 'The release shown in the Chrome Web Store. Your browser may still be updating.'],
     ['Guide coverage', 'Screenshots reflect the documented version and sample data. Your language, theme and saved settings affect the view.']],
    'When reporting an issue after an update, include the previous working version if you know it.',
    'If the versions differ, check the correct browser profile and extension details. Keep your workspace intact while waiting for the update.'], [
    'سجل الإصدارات', "قرأت عن تحسين في الخلفيات ولم تلاحظه بعد؟ ابدأ بمقارنة الإصدار المثبّت بالرقم المذكور في سجل التغييرات.", 'الإعدادات ← ما الجديد',
    [['اعرف الإصدار المثبّت', "افتح «ما الجديد» واقرأ الرقم بجوار الإصدار المثبّت. دوّن الرقم كاملًا، مثل 1.38.7."],
     ['افتح سجل الإصدارات', "ابحث عن الرقم نفسه في سجل الإصدارات. إذا تخطيت عدة تحديثات، راجع أيضًا ما صدر بين نسختك القديمة والحالية."],
     ['جرّب الميزة المعنيّة', "مثلًا، يتناول الإصدار 1.38.7 تقليل وميض الخلفية. بعد تثبيته افتح تبويبًا جديدًا بخلفيتك المعتادة لتلاحظ الفرق."]],
    [['الإصدار المثبّت', 'النسخة التي تعمل فعليًا في هذا الملف الشخصي.'], ['صفحة المتجر', 'تعرض النسخة المتاحة على متجر Chrome وقد يكون المتصفح ما زال يتلقّى التحديث.'],
     ['نطاق الدليل', 'تعرض الصور إصدار الدليل ببيانات تجريبية. تختلف الواجهة بحسب لغتك وسمتك وإعداداتك المحفوظة.']],
    'عند الإبلاغ عن مشكلة بعد التحديث اذكر آخر إصدار عمل معك جيدًا إن كنت تعرفه.',
    'إذا اختلف الرقمان فتأكد من الملف الشخصي وتفاصيل الإضافة. احتفظ بمساحتك كما هي في انتظار التحديث.'])
