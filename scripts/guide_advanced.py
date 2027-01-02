"""Parallel English and Arabic handbook chapters for personalization, data and help."""
topics = []


def add(slug, en, ar):
    topics.append(dict(id=slug, en=en, ar=ar))


add('appearance', [
    'Themes & language', "Choose the interface language, theme and card size that make folder names easy to read.", 'Settings → Language & appearance',
    [['Pick a language', "Open Language & appearance. Choose Arabic, English or the system language. Arabic places navigation on the right."],
     ['Choose a theme', "Click the theme icon in the top bar and select a theme. Open a menu to check text contrast against your wallpaper."],
     ['Adjust card size and spacing', "Adjust card size and spacing. Check the longest name in the preview. Increase card size if it gets cut off."],
     ['Check a narrow window', "Narrow the browser window and check that you can still see the folder name and menu button."]],
    [['Classic', 'The original MarkSpace controls and surfaces.'], ['Liquid Glass MarkSpace', 'Translucent panels with the familiar green tint.'],
     ['Liquid Glass Dark', 'Deep neutral surfaces with bright labels.'], ['Liquid Glass Gray', 'A lighter charcoal variation of the dark theme.']],
    'Keep a folder’s custom cover when changing themes. Edit that folder’s appearance separately if you want a different cover.',
    'If text disappears against a busy photo, adjust the wallpaper overlay or blur. For distracting transitions, reduce motion.'], [
    'السمات واللغة', "غيّر لغة الواجهة وألوانها وحجم البطاقات لتتمكن من قراءة أسماء المجلدات بسهولة.", 'الإعدادات ← اللغة والمظهر',
    [['اختر اللغة', "افتح «اللغة والمظهر». اختر العربية أو الإنجليزية أو لغة النظام. عند اختيار العربية تنتقل القوائم إلى اليمين."],
     ['جرّب سمة', "اضغط أيقونة السمة في الشريط العلوي واختر السمة المطلوبة. افتح قائمة لتتأكد أن النص واضح فوق الخلفية."],
     ['اضبط الحجم والمسافات', "غيّر حجم البطاقات والمسافة بينها. راقب أطول اسم في المعاينة. كبّر البطاقة إذا كان الاسم مقطوعًا."],
     ['ضيّق النافذة', "ضيّق نافذة المتصفح وتأكد أن اسم المجلد وزر القائمة ما زالا ظاهرين."]],
    [['Classic', 'المظهر الأصلي لأزرار MarkSpace ولوحاته.'], ['Liquid Glass MarkSpace', 'لوحات شفافة بدرجات MarkSpace الخضراء.'],
     ['Liquid Glass Dark', 'أسطح داكنة محايدة ونصوص فاتحة.'], ['Liquid Glass Gray', 'درجة رمادية أفتح من السمة الداكنة.']],
    'يحتفظ المجلد بغلافه المخصص عند تغيير السمة. يمكنك تعديل الغلاف من تخصيص المجلد نفسه.',
    'إذا صعبت قراءة النص فوق صورة مليئة بالتفاصيل، اضبط طبقة التعتيم أو التمويه. ويمكنك تقليل الحركة إذا شتّتتك الانتقالات.'])

add('backgrounds', [
    'Wallpaper rotation', "Choose two photos from your device and switch between them automatically every 30 minutes.", 'Settings → Backgrounds → Rotating wallpapers',
    [['Build a collection', "Open Favorites and click Add from device. Choose two JPEG, PNG or WebP images, up to 12 MB each."],
     ['Choose pictures for rotation', "Open the rotation picker and check at least two photos. Unchecking a photo keeps it in Favorites but skips it during rotation."],
     ['Set the interval', "Select 30 minutes and Crossfade. Preview the transition, then enable automatic rotation."],
     ['Try the controls', "Click an arrow to change the photo now. Pause to keep the current photo until you resume."]],
    [['Fixed background', 'Choose the default image, no image, a solid color, gradient or a single picture. Adjust brightness, overlay and blur.'],
     ['Random', 'Choose a provider and a topic such as mountains. MarkSpace reuses a set of results across changes.'],
     ['Transition', 'Crossfade blends the images. Gentle zoom adds movement. Slide moves them sideways. No motion switches directly.']],
    'For a predictable offline rotation, use only photos added from your device. Online images can still need a connection.',
    'Check the pause control and the selected count. With no workspace or settings tab visible, missed changes do not play in sequence when you return.'], [
    'تغيير الخلفيات', "اختر صورتين من جهازك واضبط الخلفية لتتبدّل بينهما كل نصف ساعة.", 'الإعدادات ← الخلفيات ← الخلفيات المتغيّرة',
    [['كوّن مجموعتك', "افتح «المفضلة» واضغط «إضافة من الجهاز». اختر صورتين بصيغة JPEG أو PNG أو WebP. الحد الأقصى لكل صورة 12 ميجابايت."],
     ['افتح «اختيار صور التغيير التلقائي»', "افتح «اختيار صور التغيير التلقائي» وحدّد صورتين على الأقل. إزالة علامة الصح تستبعد الصورة من التغيير وتُبقيها في المفضلة."],
     ['اضبط التوقيت', "اختر «30 دقيقة» وحدّد التلاشي التدريجي. عاين الانتقال ثم فعّل التغيير التلقائي."],
     ['جرّب التحكم', "اضغط السهم لتغيير الصورة فورًا. اضغط «إيقاف مؤقت» لتبقى الصورة الحالية حتى تستأنف التغيير."]],
    [['خلفية ثابتة', 'اختر الصورة الافتراضية أو بدون صورة أو لونًا موحّدًا أو تدرّجًا أو صورة واحدة. اضبط السطوع والتعتيم والتمويه.'],
     ['عشوائي', 'اختر مصدرًا وموضوعًا مثل الجبال. يعيد MarkSpace استخدام مجموعة النتائج عند التنقّل.'],
     ['الانتقال', 'يمزج التلاشي الصورتين، ويضيف التكبير الهادئ حركة بسيطة، وينقل الانزلاق الصورة جانبيًا. اختر «بدون حركة» للتبديل المباشر.']],
    'للتغيير دون اتصال استخدم صورًا أضفتها من جهازك فقط. قد تحتاج صور الإنترنت إلى اتصال لعرضها.',
    'راجع الإيقاف المؤقت وعدد الصور المحددة. عند غياب تبويبات مساحة العمل والإعدادات عن الشاشة، لن تتوالى كل التغييرات الفائتة عند العودة.'])

add('providers', [
    'Photo search & limits', "Connect your photo provider and check how many searches remain. One request can return several photos.", 'Settings → Backgrounds → Explore wallpapers',
    [['Choose a source', "Choose Unsplash or Pexels and review the service requirements. Without a key, you can still use device photos."],
     ['Connect Unsplash', "For Unsplash, open Your apps on the developer site. If eligible, create an app and copy only the Access Key. Keep the Secret Key private. For Pexels, use your Pexels API key in the next step."],
     ['Save the key', "Paste the key into the matching provider’s field and save. Check the site name before approving any browser permission."],
     ['Check the balance', "If photos appear, check the remaining requests and last update time. Otherwise, run one search and check again."]],
    [['Unsplash', 'The panel shows the latest hourly balance. Selecting an image can also use a request. The Access Key stays on this device.'],
     ['Pexels', 'Check current key availability and restrictions on wallpaper apps. The monthly balance comes from the provider. The hourly estimate uses activity on this device.'],
     ['Automatic searches', 'Random rotation requests up to 18 photos once a day. Automatic searches pause when half the allowance remains to leave room for manual searches. A cached set can keep rotating while new searches are paused.']],
    'A request is a call to the provider. For example, one search returning 18 results counts as one search request. Other devices using the same key can affect your balance.',
    'If no balance appears, verify site permission and the key type. At the limit, wait for the allowance to renew or choose local photos. Never post a key in a support request.'], [
    'بحث الصور والحصّة', "اربط خدمة الصور التي تستخدمها وتحقق من عدد طلبات البحث المتبقية. قد يعرض طلب واحد عدة صور.", 'الإعدادات ← الخلفيات ← استكشاف الخلفيات',
    [['اختر المصدر', "اختر Unsplash أو Pexels وراجع شروط الخدمة. إذا لم يكن لديك مفتاح، يمكنك اختيار صور من جهازك دون حساب."],
     ['اربط Unsplash', "إذا اخترت Unsplash، افتح Your apps في موقع المطورين. إذا كنت مؤهلًا، أنشئ تطبيقًا وانسخ Access Key فقط. لا تشارك Secret Key. لمستخدمي Pexels، استخدم مفتاح Pexels في الخطوة التالية."],
     ['احفظ المفتاح', "الصق المفتاح في خانة الخدمة المطابقة واضغط حفظ. إذا طلب المتصفح إذنًا، راجع اسم الموقع قبل الموافقة."],
     ['اقرأ الرصيد', "إذا ظهرت الصور، راجع عدد الطلبات المتبقية ووقت آخر تحديث. إذا لم تظهر، ابحث مرة واحدة ثم راجع العدد."]],
    [['Unsplash', 'تعرض اللوحة آخر رصيد بالساعة. قد يُحتسب اختيار الصورة أيضًا كطلب. يبقى مفتاح الوصول على هذا الجهاز.'],
     ['Pexels', 'راجع توافر المفاتيح وقيود تطبيقات الخلفيات. يبلّغ المصدر بالرصيد الشهري ويُقدّر الاستهلاك بالساعة من نشاط هذا الجهاز.'],
     ['البحث التلقائي', 'يطلب التغيير العشوائي حتى 18 صورة مرة يوميًا. يتوقف البحث التلقائي عند بقاء نصف الحصّة لتتمكّن من البحث يدويًا. يمكن للمجموعة المحفوظة مواصلة التغيير عند توقّف البحث الجديد.']],
    'الطلب هو اتصال بخدمة الصور. مثلًا، بحث واحد يعرض 18 صورة يُحتسب طلب بحث واحدًا. استخدام المفتاح نفسه على أجهزة أخرى قد يغيّر الرصيد.',
    'إذا لم يظهر الرصيد فتحقق من إذن الموقع ونوع المفتاح. عند نفاد الحصة انتظر التجديد أو اختر صور جهازك. لا ترسل المفتاح في بلاغ الدعم.'])

add('sync', [
    'Google Drive sync', "Connect both devices to the same Google account, then move a test folder and check its location on the other device.", 'Settings → Storage & sync',
    [['Protect both profiles', "Export a full backup on each device before connecting. Include the device name and date in each filename."],
     ['Connect the first profile', "On the first device, open Storage & sync and select Google Drive. Check the email before granting access. Choose when to start syncing and check the last successful sync time."],
     ['Connect the second profile', "Connect the same Google account on the second device. If the contents differ, compare them before agreeing to replace anything."],
     ['Verify a small change', "Create a test folder, add one link and move the folder inside another. After sync, open the same path on the second device and check that the link appears once."]],
    [['Timing', 'Choose a sync interval or trigger a manual sync. Scheduled work needs a running browser, connectivity and available Drive storage.'],
     ['Devices and status', 'Check connected devices, storage usage and pending changes before you repeat an edit on another device.'],
     ['Conflicts', 'If both profiles changed the same item, compare the two versions and choose which to keep for that item. Check independent changes separately.'],
     ['Same address, different bookmarks', 'From 1.54.1, renaming or deleting one bookmark leaves other bookmarks with the same URL intact during sync. Check the folder path to pick the right one.'],
     ['Pause', 'Pause updates on this device during maintenance. Resume explicitly when ready. Sign out to disconnect the account.']],
    'Browser bookmark sync can also propagate moves and deletions. Check both profiles before repeating a change that has yet to appear.',
    'If sync stops, check the account, last success and pause status on both devices. Reconnect if permission was revoked. Keep local copies until the two profiles agree.'], [
    'مزامنة Google Drive', "اربط الجهازين بحساب Google نفسه، ثم انقل مجلدًا تجريبيًا وتحقّق من مكانه على الجهاز الآخر.", 'الإعدادات ← التخزين والمزامنة',
    [['احفظ بيانات الجانبين', "صدّر نسخة احتياطية كاملة من كل جهاز قبل الربط. أضف اسم الجهاز والتاريخ إلى اسم كل ملف."],
     ['اربط الملف الأول', "على الجهاز الأول، افتح «التخزين والمزامنة» واختر Google Drive. راجع البريد قبل منح الإذن. اختر متى تبدأ المزامنة وراجع وقت آخر مزامنة ناجحة."],
     ['اربط الملف الثاني', "على الجهاز الثاني، اربط حساب Google نفسه. إذا ظهرت اختلافات، قارن المحتوى قبل الموافقة على أي استبدال."],
     ['جرّب تغييرًا صغيرًا', "أنشئ مجلدًا تجريبيًا وأضف إليه رابطًا وانقله داخل مجلد آخر. بعد المزامنة، افتح المسار نفسه على الجهاز الثاني وتأكد أن الرابط يظهر مرة واحدة."]],
    [['التوقيت', 'اختر فترة المزامنة أو ابدأ يدويًا. تحتاج الجدولة إلى متصفح يعمل واتصال بالإنترنت ومساحة متاحة في Drive.'],
     ['الأجهزة والحالة', 'راجع الأجهزة المتصلة والمساحة المستخدمة والتغييرات المعلّقة قبل تكرار التعديل على جهاز آخر.'],
     ['التعارضات', 'عند تعديل العنصر نفسه على الجانبين قارن النسختين واختر ما تريد الاحتفاظ به لهذا العنصر. راجع بقية التغييرات على حدة.'],
     ['علامات مختلفة لنفس العنوان', 'بدءًا من 1.54.1، عند تغيير اسم علامة أو حذفها، تُبقي المزامنة العلامات الأخرى التي تحمل عنوان الموقع نفسه كما هي. راجع مسار المجلد لتختار العلامة الصحيحة.'],
     ['الإيقاف المؤقت', 'أوقف التحديث على هذا الجهاز أثناء الصيانة واستأنفه بنفسك عند الانتهاء. سجّل الخروج لفصل الحساب.']],
    'قد تنقل مزامنة علامات المتصفح أيضًا عمليات النقل والحذف. راجع الجانبين قبل تكرار تغيير تأخّر ظهوره.',
    'إذا توقفت المزامنة فراجع الحساب ووقت آخر نجاح والإيقاف المؤقت على الجهازين. أعد الربط إذا أُلغي الإذن واحتفظ بنسخك حتى تتطابق البيانات.'])

add('backups', [
    'Backup & recovery', "Deleted a folder yesterday and added links today? Recover just the folder so you can keep today’s work.", 'Settings → Import & export',
    [['Save the current state', "In Import & export, save a full backup of your current data in a private location before restoring."],
     ['Preview the source', "Select a local file or Drive backup dated before the deletion. Find the folder in the preview and check its link count."],
     ['Choose the scope', "Select only the folder you need. Restore it as a separate copy to keep your current version intact."],
     ['Verify the result', "Open a restored link and a recently saved link. Check both before removing any duplicates."]],
    [['Full backup', 'Includes workspace data and may contain images, audio, prayer location and a Pexels key. Keep the file private.'],
     ['Import bookmarks', 'Review duplicates in the preview. Choose a new folder to inspect imported links separately, merge to combine them, or replace only after backing up the destination.'],
     ['Bookmark HTML', 'Other apps read links and folders. MarkSpace also embeds recovery data, including a saved location or Pexels key if configured. Keep both export formats private.'],
     ['Drive backup library', 'In Storage & sync, create a copy or schedule backups. Older copies may be permanently removed when the retention limit is exceeded.']],
    'Save an important recovery point to your device before lowering the number of Drive copies to keep.',
    'If a file fails validation, stop and try another intact copy. A full replacement can overwrite newer work and propagate through sync.'], [
    'النسخ والاسترجاع', "حذفت مجلدًا أمس وأضفت روابط جديدة اليوم؟ استرجع المجلد وحده حتى تحتفظ بعمل اليوم.", 'الإعدادات ← الاستيراد والتصدير',
    [['احفظ الوضع الحالي', "من «الاستيراد والتصدير»، احفظ نسخة كاملة من بياناتك الحالية في مكان خاص قبل الاستعادة."],
     ['عاين المصدر', "اختر ملفًا من جهازك أو نسخة من Drive بتاريخ يسبق الحذف. ابحث عن المجلد في المعاينة وراجع عدد روابطه."],
     ['حدّد نطاق الاستعادة', "حدّد المجلد المطلوب فقط واستعده كنسخة منفصلة حتى تبقى النسخة الحالية كما هي."],
     ['تحقّق من النتيجة', "افتح رابطًا من المجلد المستعاد وآخر حفظته مؤخرًا. تأكد أن كليهما يعمل قبل حذف أي نسخة مكررة."]],
    [['النسخة الكاملة', 'تشمل بيانات المساحة وقد تحتوي على صور وصوت وموقع الصلاة ومفتاح Pexels. احفظها في مكان خاص.'],
     ['استيراد علامات', 'راجع التكرارات في المعاينة. اختر مجلدًا جديدًا لفحص الروابط على حدة أو ادمجها بالموجود. احفظ نسخة من الوجهة قبل اختيار الاستبدال.'],
     ['ملف HTML', 'تقرأ التطبيقات الأخرى الروابط والمجلدات. يضمّن MarkSpace أيضًا بيانات الاستعادة، ومنها الموقع ومفتاح Pexels عند حفظهما. احتفظ بملفات الصيغتين في مكان خاص.'],
     ['مكتبة نسخ Drive', 'من التخزين والمزامنة أنشئ نسخة أو اضبط الجدولة. عند تجاوز حدّ الاحتفاظ قد تُحذف النسخ الأقدم نهائيًا.']],
    'نزّل النسخة المهمة إلى جهازك قبل تقليل عدد النسخ التي تحتفظ بها في Drive.',
    'إذا فشل التحقق من الملف فتوقف وجرّب نسخة سليمة أخرى. قد يستبدل الاسترجاع الكامل عملًا أحدث وينتقل التغيير بالمزامنة.'])

add('browsers', [
    'Switch browsers', "Moving from Chrome to Brave or Edge on desktop? A full MarkSpace backup lets you bring your workspace over without signing in to Google.", 'Source and destination → Settings → Import & export',
    [['Export at the source', "In Chrome, open Import & export and save a full backup. Keep the original data until you verify the transfer."],
     ['Prepare the destination', "Open the destination profile and install MarkSpace from the Chrome Web Store. Edge may ask you to allow extensions from other stores."],
     ['Inspect before importing', "Back up any data already in the new browser. Select the Chrome file and review the preview before confirming the import."],
     ['Compare both windows', "Open a new tab in each browser. Compare a nested folder, note, Quick Access group and saved session if available."]],
    [['One-time transfer', 'Use the file locally. Future edits remain separate unless you enable sync.'],
     ['Ongoing sync', 'Check that Google sign-in works in both profiles before relying on Drive. Browser settings can affect availability.'],
     ['Device setup', 'Recheck optional permissions and supply your Unsplash Access Key on the new profile. History and passwords stay with your browser.']],
    'If your browser has already imported bookmarks, compare a few paths before merging to avoid duplicates.',
    'If another dashboard opens, check which extension controls new tabs in the destination profile. Keep the source profile until verification is complete.'], [
    'الانتقال بين المتصفحات', "للانتقال من Chrome إلى Brave أو Edge مرة واحدة، استخدم نسخة كاملة من MarkSpace. يمكنك نقل مساحة العمل بهذه الطريقة دون تسجيل الدخول إلى Google.", 'المتصفحان ← الإعدادات ← الاستيراد والتصدير',
    [['صدّر من المتصفح الأصلي', "في Chrome، افتح «الاستيراد والتصدير» واحفظ نسخة كاملة. احتفظ بالبيانات الأصلية حتى تتأكد من نجاح النقل."],
     ['جهّز المتصفح الجديد', "افتح الملف الشخصي المطلوب في المتصفح الجديد وثبّت MarkSpace من متجر Chrome. قد يطلب Edge السماح بإضافات من متاجر أخرى."],
     ['عاين قبل الاستيراد', "احفظ نسخة من أي بيانات موجودة في المتصفح الجديد. اختر ملف Chrome وراجع المعاينة قبل تأكيد الاستيراد."],
     ['قارن النافذتين', "افتح تبويبًا جديدًا في كل متصفح. قارن مجلدًا فرعيًا وملاحظة ومجموعة وصول سريع وجلسة محفوظة إن وجدت."]],
    [['نقل مرة واحدة', 'استخدم الملف محليًا. تظل التعديلات التالية مستقلة ما لم تفعّل المزامنة.'],
     ['مزامنة مستمرة', 'تحقق من عمل تسجيل الدخول إلى Google في الملفين قبل الاعتماد على Drive. قد تؤثر إعدادات المتصفح على توفره.'],
     ['إعداد الجهاز', 'راجع الأذونات الاختيارية وأدخل مفتاح Unsplash في الملف الجديد. يبقى السجل وكلمات المرور لدى المتصفح.']],
    'إذا استورد المتصفح علاماتك مسبقًا فقارن بعض المسارات قبل الدمج لتجنب التكرار.',
    'إذا ظهرت لوحة أخرى فراجع الإضافة التي تتحكم في التبويب الجديد داخل الملف المطلوب. احتفظ بالملف الأصلي حتى تنتهي من التحقق.'])

add('privacy', [
    'Privacy & permissions', "Sharing a computer? Anyone who opens the same browser profile may be able to read your regular notes, even when you keep everything local.", 'Settings → Storage & sync · Browser → Extensions → MarkSpace → Details',
    [['Check the active profile', "Check your browser profile before writing private notes. On shared computers, use a separate profile for each person."],
     ['Review connected services', "Open Storage & sync and check the Drive email. To work locally, leave Drive disconnected and use photos from your device."],
     ['Review optional access', "Open MarkSpace details in your browser’s extensions page. Review site access, especially after switching photo providers."]],
    [['Bookmarks', 'MarkSpace reads and edits browser bookmarks. Browser sync may pass edits to other devices even when Drive is disconnected.'],
     ['Tabs and notifications', 'Tab access supports choosing open tabs for work sessions. Notifications allow timer alerts. Check system notification settings too.'],
     ['Location', 'Prayer times can use device location. Choose a city manually if you prefer.'],
     ['Files and keys', 'A full backup can include personal data and the Pexels key. The Unsplash Access Key is excluded from sync and backups.']],
    'Before sharing a screenshot, hide account names, personal links, API keys and notes.',
    'If a feature stops after a permission change, reopen that feature and check the specific access it requests. Keep unrelated permissions unchanged.'], [
    'الخصوصية والأذونات', "هل تستخدم جهازًا مشتركًا؟ حتى لو حفظت بياناتك محليًا، يمكن لمن يفتح ملف المتصفح نفسه رؤية ملاحظاتك العادية.", 'الإعدادات ← التخزين والمزامنة · المتصفح ← الإضافات ← MarkSpace ← التفاصيل',
    [['راجع الملف النشط', "راجع اسم الملف الشخصي في المتصفح قبل كتابة ملاحظات خاصة. على جهاز مشترك استخدم ملفًا مستقلًا لكل شخص."],
     ['راجع الخدمات المتصلة', "افتح «التخزين والمزامنة» وراجع البريد المرتبط بـ Drive. للاستخدام المحلي، اترك Drive دون ربط واختر صورًا من جهازك."],
     ['راجع الأذونات الاختيارية', "من صفحة الإضافات في المتصفح افتح تفاصيل MarkSpace. راجع المواقع المسموح بها، خصوصًا بعد تغيير خدمة الصور."]],
    [['العلامات', 'يقرأ MarkSpace علامات المتصفح ويعدّلها. قد ينقل المتصفح التغييرات لأجهزة أخرى حتى مع فصل Drive.'],
     ['التبويبات والإشعارات', 'يساعد إذن التبويبات في اختيار الصفحات المفتوحة لجلسات العمل. تتيح الإشعارات تنبيهات المؤقت. راجع إعدادات إشعارات النظام أيضًا.'],
     ['الموقع', 'يمكن لمواقيت الصلاة استخدام موقع الجهاز. اختر المدينة يدويًا إذا فضّلت ذلك.'],
     ['الملفات والمفاتيح', 'قد تشمل النسخة الكاملة بيانات خاصة ومفتاح Pexels. يُستبعد مفتاح Unsplash من المزامنة والنسخ الاحتياطية.']],
    'قبل مشاركة لقطة شاشة أخفِ أسماء الحسابات والروابط الخاصة والمفاتيح والملاحظات.',
    'إذا توقفت ميزة بعد تغيير إذن فافتحها مجددًا وراجع الوصول الذي تطلبه وحده. اترك الأذونات الأخرى كما هي.'])

add('troubleshooting', [
    'Troubleshooting', "If a link is missing on your second device, search for it and check sync before adding it again.", 'New tab → Settings → About MarkSpace',
    [['Record the symptom', "Search for the domain on both devices. Compare the paths before adding another copy. Note the browser and extension version."],
     ['Protect your work', "If the contents differ, back up each device separately before resetting or reinstalling."],
     ['Repeat one action', "Check the Google account and last successful sync time on both devices. After sync succeeds, open a new tab and search again."]],
    [['Missing link', 'Select saved bookmarks in search. Try a short title or domain and read the folder path. A link hidden from collections may still be pinned.'],
     ['Stale workspace', 'Check the active browser profile, Drive account, pause state and last successful sync before editing again.'],
     ['Silent timer', 'Preview the selected sound, check mute and volume, then check browser notifications and system Focus settings.'],
     ['Frozen wallpaper', 'Check for two selected favorites, resume rotation and test a device photo to isolate online access issues.']],
    'Include short reproduction steps and a cropped screenshot with a support report. Keep backups and keys private.',
    'If a restore preview looks incomplete, cancel it and keep the originals. Avoid clearing browser storage while investigating.'], [
    'حل المشكلات', "إذا لم تجد رابطًا على جهازك الثاني، ابحث عنه أولًا ثم راجع حالة المزامنة قبل إضافته مرة أخرى.", 'تبويب جديد ← الإعدادات ← حول MarkSpace',
    [['سجّل المشكلة', "ابحث باسم الموقع على الجهازين. إذا وجدت الرابط، قارن مساره قبل إضافة نسخة أخرى. سجّل اسم المتصفح وإصدار الإضافة."],
     ['احمِ عملك', "إذا اختلف المحتوى، احفظ نسخة احتياطية مستقلة من كل جهاز قبل إعادة الضبط أو إعادة تثبيت الإضافة."],
     ['كرّر خطوة واحدة', "راجع حساب Google ووقت آخر مزامنة ناجحة على الجهازين. بعد نجاح المزامنة، افتح تبويبًا جديدًا وكرّر البحث."]],
    [['رابط مفقود', 'اختر البحث في العلامات المحفوظة. اكتب جزءًا من الاسم أو النطاق وراجع مسار المجلد. قد يظل الرابط المخفي من المجموعات مثبّتًا.'],
     ['مساحة قديمة', 'تحقق من الملف النشط وحساب Drive والإيقاف المؤقت ووقت آخر مزامنة ناجحة قبل تعديل البيانات مجددًا.'],
     ['مؤقت بلا صوت', 'عاين النغمة وراجع الكتم ومستوى الصوت ثم إشعارات المتصفح ووضع التركيز في النظام.'],
     ['خلفية لا تتغير', 'تأكد من تحديد صورتين في المفضلة واستأنف التغيير وجرّب صورة من الجهاز للتحقق من تأثير الاتصال.']],
    'أرفق في بلاغ الدعم خطوات قصيرة ولقطة مقصوصة تخفي بياناتك. احتفظ بالنسخ والمفاتيح لنفسك.',
    'إذا بدت معاينة الاستعادة ناقصة فألغِ العملية واحتفظ بالأصول. تجنّب مسح بيانات المتصفح أثناء الفحص.'])

add('releases', [
    'Release notes', "Compare the installed version number with the release notes to see whether you have the update.", 'Settings → What’s new',
    [['Find the installed version', "Open What’s new in Settings and copy the full installed version number."],
     ['Open the release history', "Find that number in the release history. Review the changes between your previous and installed versions."],
     ['Check the affected feature', "For example, in 1.54.1, open a project workspace and choose Add new. Look for Add shortcut and check which items you can select."]],
    [['Installed version', 'The version actually running in this browser profile.'], ['Store listing', 'The release shown in the Chrome Web Store. Your browser may still be updating.'],
     ['Guide coverage', 'Features marked as in review may be missing from the public version. Screenshots use sample data. Your language, theme and settings affect the view.']],
    'When reporting an issue after an update, include the previous working version if you know it.',
    'If the versions differ, check the correct browser profile and extension details. Keep your workspace intact while waiting for the update.'], [
    'سجل الإصدارات', "قارن رقم الإصدار المثبّت بسجل الإصدارات لتعرف هل وصلك التحديث.", 'الإعدادات ← ما الجديد',
    [['اعرف الإصدار المثبّت', "افتح «ما الجديد» في الإعدادات وانسخ رقم الإصدار المثبّت كاملًا."],
     ['افتح سجل الإصدارات', "ابحث عن الرقم في سجل الإصدارات. إذا فاتتك تحديثات، اقرأ التغييرات بين إصدارك السابق والإصدار المثبّت."],
     ['جرّب الميزة المعنيّة', "مثلًا، في الإصدار 1.54.1، افتح مساحة مشروع واختر «إضافة جديد». ابحث عن «إضافة اختصار» وراجع العناصر التي يمكنك اختيارها."]],
    [['الإصدار المثبّت', 'النسخة التي تعمل فعليًا في هذا الملف الشخصي.'], ['صفحة المتجر', 'تعرض النسخة المتاحة على متجر Chrome وقد يكون المتصفح ما زال يتلقّى التحديث.'],
     ['نطاق الدليل', 'قد لا تظهر ميزات الإصدار قيد المراجعة في الإصدار المتاح بالمتجر. تستخدم الصور بيانات تجريبية وتختلف الواجهة بحسب لغتك وسمتك وإعداداتك.']],
    'عند الإبلاغ عن مشكلة بعد التحديث اذكر آخر إصدار عمل معك جيدًا إن كنت تعرفه.',
    'إذا اختلف الرقمان فتأكد من الملف الشخصي وتفاصيل الإضافة. احتفظ بمساحتك كما هي في انتظار التحديث.'])


add('private', [
    'Create and lock a private item', 'A private folder, link or text note stays encrypted on this device, outside Chrome bookmarks and Google Drive sync. Keep the window active while you work. Leaving it discards the draft.', 'Workspace → Add new → Private',
    [['Private selected in the creation window', 'From the top level of your workspace, open Add new. Choose New folder, New link or Sticky note. Select Private before typing. Enter the details and select Set up lock.'],
     ['Private, Visible and Hidden options under When locked', 'Enter a password of at least 12 characters and confirm it. Under When locked choose Private, Visible or Hidden. If you choose Hidden, record the secret alias without switching apps. Select the button to create and lock your item.'],
     ['Two locked folders numbered 1 and 2 in a workspace', 'Select the card and enter its password. For a hidden item, open Settings → Storage & sync → Private vault → Open by alias. Enter the secret alias and password. Return to the workspace to see the open lock on the card. You can reopen it in the same active tab. Choose Lock now when finished.'],
     ['Customize an unlocked private folder', 'Open Customize on the unlocked card. Set the label shown while locked separately from the encrypted title. Choose a folder size or select Pin to add a shortcut to every Quick Access group in this workspace on this device. Unpin keeps the original. The shortcut and card lock together.'],
     ['Work in the unlocked folder', 'Use the path to go back. Change between grid and list, move cards, undo a deletion or use a timer on a checklist task. The timer runs in this tab and clears when you lock the folder.'],
     ['Filter the folder or search the web', 'Choose a type to narrow local results. For a web search, select a provider and type in the empty field. Press Enter to review the query. Sending it locks the folder. Cancel to keep working locally.']],
    [['Private', 'The card hides the name and preview. Numbers distinguish unnamed cards of the same type in this workspace.'],
     ['Visible', 'The title is stored unencrypted on this device and appears in the workspace and vault. A folder can also show its cover.'],
     ['Hidden', 'The item disappears from the workspace and search. Keep the secret alias safe. Losing both the alias and its recovery code means losing access. Neither can reset the password.']],
    'Keep your password safe. A forgotten password cannot be recovered. To cancel a draft, press Escape and confirm that you want to discard it.',
    'Check the password and try again. Keep the original if it still won’t open. If you previously exported an encrypted file, open Settings → Storage & sync → Private vault → Import encrypted copy. Use the password from the time of export to import a separate copy.'
], [
    'أنشئ عنصرًا خاصًا واقفله', 'يُحفظ محتوى المجلد أو الرابط أو الملاحظة النصية الخاصة مشفّرًا على هذا الجهاز فقط، خارج علامات Chrome ومزامنة Google Drive. ابقَ في النافذة حتى تنتهي لأنّ مغادرتها تُلغي المسودة.', 'مساحة العمل ← إضافة جديد ← خاص',
    [['اختيار «خاص» في نافذة الإنشاء', 'افتح «إضافة جديد» من مساحة العمل دون الدخول إلى مجلد. اختر «مجلد جديد» أو «رابط جديد» أو «ملاحظة لاصقة». اختر «خاص» قبل الكتابة. أدخل التفاصيل واضغط «إعداد القفل».'],
     ['خيارات «خاص» و«ظاهر» و«مخفي» عند القفل', 'اكتب كلمة مرور من 12 حرفًا على الأقل وأكّدها. ضمن «الظهور عند القفل» اختر «خاص» أو «ظاهر» أو «مخفي». إذا اخترت «مخفي»، دوّن الاسم السرّي دون الانتقال إلى تطبيق آخر. اضغط زر إنشاء العنصر وقفله.'],
     ['بطاقتا مجلدين مقفلين برقمَي 1 و2 في مساحة العمل', 'اضغط البطاقة وأدخل كلمة المرور. للعنصر المخفي، افتح «الإعدادات» ثم «التخزين والمزامنة» ثم «الخزنة الخاصة» واختر «فتح بالاسم السرّي». أدخل الاسم السرّي وكلمة المرور. ارجع إلى المساحة لتظهر البطاقة بقفل مفتوح. يمكنك فتحها مجددًا في نفس التبويب النشط. عند الانتهاء اختر «اقفل الآن».'],
     ['تخصيص مجلد خاص بعد فتحه', 'افتح «تخصيص» على البطاقة المفتوحة. اختر الاسم الظاهر عند القفل بشكل مستقل عن العنوان المشفّر. غيّر حجم المجلد أو اختر «تثبيت» ليظهر اختصاره في كل مجموعات الوصول السريع بهذه المساحة على هذا الجهاز. يظل الأصل عند إلغاء التثبيت. تُقفل البطاقة واختصارها معًا.'],
     ['استخدام المجلد بعد فتح القفل', 'اضغط اسم المجلد في المسار للرجوع إليه. بدّل بين الشبكة والقائمة، وانقل البطاقات أو تراجع عن الحذف. يمكنك تشغيل مؤقت لمهمة في ملاحظة. يعمل المؤقت في هذا التبويب وينتهي عند القفل.'],
     ['تصفية المجلد أو البحث على الويب', 'اختر نوع العنصر لتصفية النتائج المحلية. للبحث على الويب اختر محركًا واكتب في الخانة الفارغة. اضغط Enter لمراجعة النص. عند إرساله يُقفل المجلد. اختر إلغاء لمواصلة العمل محليًا.']],
    [['خاص', 'تظهر البطاقة بلا اسم أو معاينة. تميّز الأرقام البطاقات بلا عنوان من النوع نفسه داخل المساحة.'],
     ['ظاهر', 'يُحفظ العنوان دون تشفير على هذا الجهاز ويظهر في مساحة العمل والخزنة. قد يظهر غلاف المجلد أيضًا.'],
     ['مخفي', 'يختفي العنصر من المساحة والبحث. احتفظ بالاسم السرّي في مكان آمن. إذا فقدته وفقدت رمز استرداده فلن تتمكّن من فتح العنصر. ولا يمكن لأيّ منهما إعادة تعيين كلمة المرور.']],
    'احتفظ بكلمة المرور في مكان آمن. إذا نسيتها فلا يمكن استعادتها. لإلغاء المسودة، اضغط Escape وأكّد رغبتك في إلغائها.',
    'تحقّق من كلمة المرور وحاول مجددًا. إذا تعذّر الفتح فاحتفظ بالأصل. إذا سبق لك تصدير ملف مشفّر، افتح «الإعدادات» ثم «التخزين والمزامنة» ثم «الخزنة الخاصة» واختر «استيراد نسخة مشفّرة». استخدم كلمة المرور التي كانت سارية وقت التصدير لاستيراد نسخة مستقلة.'
])
