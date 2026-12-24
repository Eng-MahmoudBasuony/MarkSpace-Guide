"""Parallel English and Arabic handbook chapters for personalization, data and help."""
topics = []


def add(slug, en, ar):
    topics.append(dict(id=slug, en=en, ar=ar))


add('appearance', [
    'Themes & language', 'Choose how controls look, then adjust how many cards fit comfortably in your workspace.', 'Settings → Language & appearance',
    [['Pick a language', 'Follow the system language or select English or Arabic. Arabic moves navigation to the right.'],
     ['Choose a theme', 'Use the theme icon in the top bar. Compare the selected tab, a menu and a folder against your own wallpaper.'],
     ['Adjust card size and spacing', 'Preview a few long titles alongside short ones. Try smaller cards for more columns or comfortable spacing for clearer separation.'],
     ['Check a narrow window', 'Resize the window and open a folder. Check that you can still read its name and reach its menu.']],
    [['Classic', 'The original MarkSpace controls and surfaces.'], ['Liquid Glass MarkSpace', 'Translucent panels with the familiar green tint.'],
     ['Liquid Glass Dark', 'Deep neutral surfaces with bright labels.'], ['Liquid Glass Gray', 'A lighter charcoal variation of the dark theme.']],
    'Keep a folder’s custom cover when changing themes. Edit that folder’s appearance separately if you want a different cover.',
    'If text disappears against a busy photo, adjust the wallpaper overlay or blur. For distracting transitions, reduce motion.'], [
    'السمات واللغة', 'اختر مظهر الأزرار والقوائم، ثم اضبط عدد البطاقات التي تناسب مساحة العمل.', 'الإعدادات ← اللغة والمظهر',
    [['اختر اللغة', 'اتبع لغة النظام أو اختر العربية أو الإنجليزية. مع العربية ينتقل التنقّل إلى اليمين.'],
     ['جرّب سمة', 'افتح أيقونة السمة في الشريط العلوي وقارن وضوح التبويب المحدد والقوائم والمجلدات فوق خلفيتك.'],
     ['اضبط الحجم والمسافات', 'عاين بطاقات بعناوين طويلة وقصيرة. صغّر البطاقات لإظهار أعمدة أكثر أو اختر مسافات مريحة للفصل بينها.'],
     ['ضيّق النافذة', 'افتح مجلدًا وتأكد من وضوح اسمه وسهولة الوصول إلى قائمته.']],
    [['Classic', 'المظهر الأصلي لأزرار MarkSpace ولوحاته.'], ['Liquid Glass MarkSpace', 'لوحات شفافة بدرجات MarkSpace الخضراء.'],
     ['Liquid Glass Dark', 'أسطح داكنة محايدة ونصوص فاتحة.'], ['Liquid Glass Gray', 'درجة رمادية أفتح من السمة الداكنة.']],
    'يحتفظ المجلد بغلافه المخصص عند تغيير السمة. يمكنك تعديل الغلاف من تخصيص المجلد نفسه.',
    'إذا صعبت قراءة النص فوق صورة مليئة بالتفاصيل، اضبط طبقة التعتيم أو التمويه. ويمكنك تقليل الحركة إذا شتّتتك الانتقالات.'])

add('backgrounds', [
    'Wallpaper rotation', 'Build a rotation from photos on your device, mix in favorites or discover photos by topic.', 'Settings → Backgrounds → Rotating wallpapers',
    [['Build a collection', 'In Favorites, use Add from device for JPEG, PNG or WebP files up to 12 MB each. Save photos from a search with the heart.'],
     ['Choose pictures for rotation', 'Select at least two favorites. Clear the check on a picture to skip it while keeping it in Favorites.'],
     ['Set the interval', 'Choose 5, 15 or 30 minutes, 1 or 3 hours, or daily. If an interval is disabled, choose a longer one or search Unsplash to refresh the balance. Preview the transition and enable rotation.'],
     ['Try the controls', 'Open your workspace. Use the arrows to step through photos, pause on a favorite and resume on this device.']],
    [['Fixed background', 'Choose the default image, no image, a solid color, gradient or a single picture. Adjust brightness, overlay and blur.'],
     ['Random', 'Choose a provider and a topic such as mountains. MarkSpace reuses a set of results across changes.'],
     ['Transition', 'Crossfade blends the images. Gentle zoom adds movement. Slide moves them sideways. No motion switches directly.']],
    'For a predictable offline rotation, use only photos added from your device. Online images can still need a connection.',
    'Check the pause control and the selected count. With no workspace or settings tab visible, missed changes do not play in sequence when you return.'], [
    'تغيير الخلفيات', 'أنشئ مجموعة من صور جهازك، وأضف إليها من المفضلة أو اكتشف صورًا حسب الموضوع.', 'الإعدادات ← الخلفيات ← الخلفيات المتغيّرة',
    [['كوّن مجموعتك', 'من المفضلة اختر «إضافة من الجهاز» لصور JPEG أو PNG أو WebP حتى 12 ميجابايت للصورة. استخدم القلب لحفظ صور البحث.'],
     ['افتح «اختيار صور التغيير التلقائي»', 'حدّد صورتين على الأقل. أزل علامة الصح لاستبعاد صورة من التغيير مع الاحتفاظ بها في المفضلة.'],
     ['اضبط التوقيت', 'اختر كل 5 أو 15 أو 30 دقيقة، أو كل ساعة أو 3 ساعات، أو يوميًا. إذا تعذّر اختيار فترة، فاختر فترة أطول أو ابحث في Unsplash لتحديث الرصيد. عاين الانتقال وفعّل التغيير التلقائي.'],
     ['جرّب التحكم', 'افتح مساحة العمل واستخدم السهمين للتنقّل. أوقف التغيير مؤقتًا على صورة تعجبك ثم استأنفه على هذا الجهاز.']],
    [['خلفية ثابتة', 'اختر الصورة الافتراضية أو بدون صورة أو لونًا موحّدًا أو تدرّجًا أو صورة واحدة. اضبط السطوع والتعتيم والتمويه.'],
     ['عشوائي', 'اختر مصدرًا وموضوعًا مثل الجبال. يعيد MarkSpace استخدام مجموعة النتائج عند التنقّل.'],
     ['الانتقال', 'يمزج التلاشي الصورتين، ويضيف التكبير الهادئ حركة بسيطة، وينقل الانزلاق الصورة جانبيًا. اختر «بدون حركة» للتبديل المباشر.']],
    'للتغيير دون اتصال استخدم صورًا أضفتها من جهازك فقط. قد تحتاج صور الإنترنت إلى اتصال لعرضها.',
    'راجع الإيقاف المؤقت وعدد الصور المحددة. عند غياب تبويبات مساحة العمل والإعدادات عن الشاشة، لن تتوالى كل التغييرات الفائتة عند العودة.'])

add('providers', [
    'Photo search & limits', 'A search can return up to 18 photos. Rotating through them does not run a new search on every change.', 'Settings → Backgrounds → Explore wallpapers',
    [['Choose a source', 'Select Unsplash or Pexels and check that the provider permits your use. Device photos need no API key.'],
     ['Connect Unsplash', 'In Unsplash Developers, open Your apps, create an application if eligible and copy its Access Key. Keep the Secret Key private.'],
     ['Save the key', 'Paste the matching key into the provider panel, save it and allow access to that provider when prompted.'],
     ['Check the balance', 'If results already appeared, check the quota panel first. Otherwise search once, then review the remaining requests and last report time. Pexels may also show a reset date.']],
    [['Unsplash', 'The panel shows the latest hourly balance. Selecting an image can also use a request. The Access Key stays on this device.'],
     ['Pexels', 'Check current key availability and restrictions on wallpaper apps. The monthly balance comes from the provider. The hourly estimate uses activity on this device.'],
     ['Automatic searches', 'Random rotation requests up to 18 photos once a day. Automatic searches pause when half the allowance remains to leave room for manual searches. A cached set can keep rotating while new searches are paused.']],
    'A request is a call to the provider. For example, one search returning 18 results counts as one search request. Other devices using the same key can affect your balance.',
    'If no balance appears, verify site permission and the key type. At the limit, wait for the allowance to renew or choose local photos. Never post a key in a support request.'], [
    'بحث الصور والحصّة', 'قد يعرض البحث الواحد حتى 18 صورة. التنقّل بينها لا يطلق بحثًا جديدًا مع كل تغيير.', 'الإعدادات ← الخلفيات ← استكشاف الخلفيات',
    [['اختر المصدر', 'اختر Unsplash أو Pexels وراجع شروط الاستخدام المسموح. صور جهازك تعمل دون مفتاح.'],
     ['اربط Unsplash', 'افتح Your apps في بوابة مطوّري Unsplash وأنشئ تطبيقًا إن كنت مؤهلًا. انسخ Access Key واحتفظ بمفتاح Secret Key سرّيًا.'],
     ['احفظ المفتاح', 'الصق مفتاح المصدر في مكانه واحفظه واسمح بالوصول إلى موقع المصدر عند الطلب.'],
     ['اقرأ الرصيد', 'إذا ظهرت النتائج تلقائيًا فراجع لوحة الحصّة مباشرة. وإلا ابحث مرة واحدة ثم راجع الطلبات المتبقية ووقت آخر تحديث. قد يظهر موعد التجديد أيضًا مع Pexels.']],
    [['Unsplash', 'تعرض اللوحة آخر رصيد بالساعة. قد يُحتسب اختيار الصورة أيضًا كطلب. يبقى مفتاح الوصول على هذا الجهاز.'],
     ['Pexels', 'راجع توافر المفاتيح وقيود تطبيقات الخلفيات. يبلّغ المصدر بالرصيد الشهري ويُقدّر الاستهلاك بالساعة من نشاط هذا الجهاز.'],
     ['البحث التلقائي', 'يطلب التغيير العشوائي حتى 18 صورة مرة يوميًا. يتوقف البحث التلقائي عند بقاء نصف الحصّة لتتمكّن من البحث يدويًا. يمكن للمجموعة المحفوظة مواصلة التغيير عند توقّف البحث الجديد.']],
    'الطلب هو اتصال بخدمة الصور. مثلًا، بحث واحد يعرض 18 صورة يُحتسب طلب بحث واحدًا. استخدام المفتاح نفسه على أجهزة أخرى قد يغيّر الرصيد.',
    'إذا لم يظهر الرصيد فتحقق من إذن الموقع ونوع المفتاح. عند نفاد الحصة انتظر التجديد أو اختر صور جهازك. لا ترسل المفتاح في بلاغ الدعم.'])

add('sync', [
    'Google Drive sync', 'Keep two profiles up to date with the same Google account. Each profile can also work locally.', 'Settings → Storage & sync',
    [['Protect both profiles', 'Save a full backup of each workspace before connecting profiles that already contain work.'],
     ['Connect the first profile', 'Choose Google Drive, verify the account and approve access. Wait for a successful sync and check its time.'],
     ['Connect the second profile', 'Choose the same account. Review any differences before accepting a replacement.'],
     ['Verify a small change', 'Create a test folder with a single link. Move it into another folder and check its path and contents on the second profile after sync.']],
    [['Timing', 'Choose a sync interval or trigger a manual sync. Scheduled work needs a running browser, connectivity and available Drive storage.'],
     ['Devices and status', 'Check connected devices, storage usage and pending changes before you repeat an edit on another device.'],
     ['Conflicts', 'If both profiles changed the same item, compare the two versions and choose which to keep for that item. Check independent changes separately.'],
     ['Pause', 'Pause updates on this device during maintenance. Resume explicitly when ready. Sign out to disconnect the account.']],
    'Browser bookmark sync can also propagate moves and deletions. Check both profiles before repeating a change that has yet to appear.',
    'If sync stops, check the account, last success and pause status on both devices. Reconnect if permission was revoked. Keep local copies until the two profiles agree.'], [
    'مزامنة Google Drive', 'حدّث ملفّين شخصيّين باستخدام حساب Google نفسه. يمكن لكل ملف العمل محليًا أيضًا.', 'الإعدادات ← التخزين والمزامنة',
    [['احفظ بيانات الجانبين', 'إذا كانت لديك بيانات في المتصفحَين فاحفظ نسخة كاملة لكل مساحة عمل قبل ربطهما.'],
     ['اربط الملف الأول', 'اختر Google Drive وتحقّق من الحساب ووافق على الوصول. انتظر نجاح المزامنة وراجع توقيتها.'],
     ['اربط الملف الثاني', 'اختر الحساب نفسه. راجع أي اختلافات قبل الموافقة على استبدال البيانات.'],
     ['جرّب تغييرًا صغيرًا', 'أنشئ مجلدًا تجريبيًا فيه رابط واحد وانقله إلى مجلد آخر. بعد المزامنة تحقّق من مساره ومحتواه في الملف الثاني.']],
    [['التوقيت', 'اختر فترة المزامنة أو ابدأ يدويًا. تحتاج الجدولة إلى متصفح يعمل واتصال بالإنترنت ومساحة متاحة في Drive.'],
     ['الأجهزة والحالة', 'راجع الأجهزة المتصلة والمساحة المستخدمة والتغييرات المعلّقة قبل تكرار التعديل على جهاز آخر.'],
     ['التعارضات', 'عند تعديل العنصر نفسه على الجانبين قارن النسختين واختر ما تريد الاحتفاظ به لهذا العنصر. راجع بقية التغييرات على حدة.'],
     ['الإيقاف المؤقت', 'أوقف التحديث على هذا الجهاز أثناء الصيانة واستأنفه بنفسك عند الانتهاء. سجّل الخروج لفصل الحساب.']],
    'قد تنقل مزامنة علامات المتصفح أيضًا عمليات النقل والحذف. راجع الجانبين قبل تكرار تغيير تأخّر ظهوره.',
    'إذا توقفت المزامنة فراجع الحساب ووقت آخر نجاح والإيقاف المؤقت على الجهازين. أعد الربط إذا أُلغي الإذن واحتفظ بنسخك حتى تتطابق البيانات.'])

add('backups', [
    'Backup & recovery', 'Recover a missing folder or transfer an entire workspace. Choose the smallest restore that solves your problem.', 'Settings → Import & export',
    [['Save the current state', 'Create a full backup. Keep the file in a private location with a date and profile name.'],
     ['Preview the source', 'Choose the file or a dated Drive backup. Check the folder names and item counts before proceeding.'],
     ['Choose the scope', 'For a missing project, select its folder and restore a separate copy. Compare it with the existing folder before removing anything.'],
     ['Verify the result', 'Open recovered links and check notes, Quick Access groups and saved work sessions if you restored the full workspace.']],
    [['Full backup', 'Includes workspace data and may contain images, audio, prayer location and a Pexels key. Keep the file private.'],
     ['Import bookmarks', 'Review duplicates in the preview. Choose a new folder to inspect imported links separately, merge to combine them, or replace only after backing up the destination.'],
     ['Bookmark HTML', 'Other apps read links and folders. MarkSpace also embeds recovery data, including a saved location or Pexels key if configured. Keep both export formats private.'],
     ['Drive backup library', 'In Storage & sync, create a copy or schedule backups. Older copies may be permanently removed when the retention limit is exceeded.']],
    'Save an important recovery point to your device before lowering the number of Drive copies to keep.',
    'If a file fails validation, stop and try another intact copy. A full replacement can overwrite newer work and propagate through sync.'], [
    'النسخ والاسترجاع', 'استرجع مجلدًا مفقودًا أو انقل مساحة عمل كاملة. حدّد أقل قدر من البيانات تحتاج إلى استعادته.', 'الإعدادات ← الاستيراد والتصدير',
    [['احفظ الوضع الحالي', 'أنشئ نسخة كاملة واحفظها في مكان خاص باسم يتضمن التاريخ والملف الشخصي.'],
     ['عاين المصدر', 'اختر ملفًا أو نسخة مؤرخة من Drive. راجع أسماء المجلدات وأعداد العناصر قبل المتابعة.'],
     ['حدّد نطاق الاستعادة', 'لاسترجاع مشروع مفقود حدّد مجلده واستعده كنسخة منفصلة. قارنها بالمجلد الحالي قبل حذف أي شيء.'],
     ['تحقّق من النتيجة', 'افتح الروابط المستعادة. إذا استعدت المساحة كاملة فراجع الملاحظات ومجموعات الوصول السريع وجلسات العمل المحفوظة.']],
    [['النسخة الكاملة', 'تشمل بيانات المساحة وقد تحتوي على صور وصوت وموقع الصلاة ومفتاح Pexels. احفظها في مكان خاص.'],
     ['استيراد علامات', 'راجع التكرارات في المعاينة. اختر مجلدًا جديدًا لفحص الروابط على حدة أو ادمجها بالموجود. احفظ نسخة من الوجهة قبل اختيار الاستبدال.'],
     ['ملف HTML', 'تقرأ التطبيقات الأخرى الروابط والمجلدات. يضمّن MarkSpace أيضًا بيانات الاستعادة، ومنها الموقع ومفتاح Pexels عند حفظهما. احتفظ بملفات الصيغتين في مكان خاص.'],
     ['مكتبة نسخ Drive', 'من التخزين والمزامنة أنشئ نسخة أو اضبط الجدولة. عند تجاوز حدّ الاحتفاظ قد تُحذف النسخ الأقدم نهائيًا.']],
    'نزّل النسخة المهمة إلى جهازك قبل تقليل عدد النسخ التي تحتفظ بها في Drive.',
    'إذا فشل التحقق من الملف فتوقف وجرّب نسخة سليمة أخرى. قد يستبدل الاسترجاع الكامل عملًا أحدث وينتقل التغيير بالمزامنة.'])

add('browsers', [
    'Switch browsers', 'Move from Chrome to Brave or Microsoft Edge on desktop using a full backup, even without Google sign-in.', 'Source and destination → Settings → Import & export',
    [['Export at the source', 'Choose Full backup in the browser profile that contains your work. Keep that profile intact.'],
     ['Prepare the destination', 'Install MarkSpace from the Chrome Web Store in the intended profile. Allow extensions from other stores if Edge asks.'],
     ['Inspect before importing', 'Back up existing destination data. Preview the source file and choose the items to restore.'],
     ['Compare both windows', 'Check a nested folder, a note, a Quick Access group and a saved work session. Open a new tab to confirm the workspace appears.']],
    [['One-time transfer', 'Use the file locally. Future edits remain separate unless you enable sync.'],
     ['Ongoing sync', 'Check that Google sign-in works in both profiles before relying on Drive. Browser settings can affect availability.'],
     ['Device setup', 'Recheck optional permissions and supply your Unsplash Access Key on the new profile. History and passwords stay with your browser.']],
    'If your browser has already imported bookmarks, compare a few paths before merging to avoid duplicates.',
    'If another dashboard opens, check which extension controls new tabs in the destination profile. Keep the source profile until verification is complete.'], [
    'الانتقال بين المتصفحات', 'انتقل من Chrome إلى Brave أو Microsoft Edge على الكمبيوتر بنسخة كاملة حتى دون تسجيل الدخول إلى Google.', 'المتصفحان ← الإعدادات ← الاستيراد والتصدير',
    [['صدّر من المتصفح الأصلي', 'اختر نسخة كاملة من الملف الشخصي الذي يحتوي على عملك واحتفظ بالملف الشخصي كما هو.'],
     ['جهّز المتصفح الجديد', 'ثبّت MarkSpace من متجر Chrome في الملف المطلوب. اسمح بإضافات المتاجر الأخرى إذا طلب Edge ذلك.'],
     ['عاين قبل الاستيراد', 'احفظ نسخة من بيانات الوجهة الحالية. عاين ملف المصدر وحدد ما تريد استعادته.'],
     ['قارن النافذتين', 'راجع مجلدًا فرعيًا وملاحظة ومجموعة وصول سريع وجلسة عمل محفوظة. افتح تبويبًا جديدًا للتأكد من ظهور المساحة.']],
    [['نقل مرة واحدة', 'استخدم الملف محليًا. تظل التعديلات التالية مستقلة ما لم تفعّل المزامنة.'],
     ['مزامنة مستمرة', 'تحقق من عمل تسجيل الدخول إلى Google في الملفين قبل الاعتماد على Drive. قد تؤثر إعدادات المتصفح على توفره.'],
     ['إعداد الجهاز', 'راجع الأذونات الاختيارية وأدخل مفتاح Unsplash في الملف الجديد. يبقى السجل وكلمات المرور لدى المتصفح.']],
    'إذا استورد المتصفح علاماتك مسبقًا فقارن بعض المسارات قبل الدمج لتجنب التكرار.',
    'إذا ظهرت لوحة أخرى فراجع الإضافة التي تتحكم في التبويب الجديد داخل الملف المطلوب. احتفظ بالملف الأصلي حتى تنتهي من التحقق.'])

add('privacy', [
    'Privacy & permissions', 'Decide which features can access online services and what to protect when sharing a device.', 'Settings → Storage & sync · Browser → Extensions → MarkSpace → Details',
    [['Check the active profile', 'Anyone who can open this browser profile may see its bookmarks and notes. Use separate profiles on a shared machine.'],
     ['Review connected services', 'Check whether Drive is connected and which account it uses. For local use, leave Drive disconnected and choose device photos.'],
     ['Review optional access', 'Open the extension details in your browser. Check site access for any connected photo service and review permissions after changing a feature.']],
    [['Bookmarks', 'MarkSpace reads and edits browser bookmarks. Browser sync may pass edits to other devices even when Drive is disconnected.'],
     ['Tabs and notifications', 'Tab access supports choosing open tabs for work sessions. Notifications allow timer alerts. Check system notification settings too.'],
     ['Location', 'Prayer times can use device location. Choose a city manually if you prefer.'],
     ['Files and keys', 'A full backup can include personal data and the Pexels key. The Unsplash Access Key is excluded from sync and backups.']],
    'Before sharing a screenshot, hide account names, personal links, API keys and notes.',
    'If a feature stops after a permission change, reopen that feature and check the specific access it requests. Keep unrelated permissions unchanged.'], [
    'الخصوصية والأذونات', 'اختر الخدمات المتصلة بالإنترنت واعرف ما تحتاج إلى حمايته على جهاز مشترك.', 'الإعدادات ← التخزين والمزامنة · المتصفح ← الإضافات ← MarkSpace ← التفاصيل',
    [['راجع الملف النشط', 'قد يرى من يفتح الملف الشخصي علاماتك وملاحظاتك. استخدم ملفات منفصلة عند مشاركة الجهاز.'],
     ['راجع الخدمات المتصلة', 'تحقق من اتصال Drive والحساب المستخدم. للاستخدام المحلي اترك Drive دون ربط واختر صور الجهاز.'],
     ['راجع الأذونات الاختيارية', 'افتح تفاصيل الإضافة في المتصفح وتحقق من الوصول إلى مواقع خدمات الصور المتصلة. راجع الأذونات بعد تعديل الميزات.']],
    [['العلامات', 'يقرأ MarkSpace علامات المتصفح ويعدّلها. قد ينقل المتصفح التغييرات لأجهزة أخرى حتى مع فصل Drive.'],
     ['التبويبات والإشعارات', 'يساعد إذن التبويبات في اختيار الصفحات المفتوحة لجلسات العمل. تتيح الإشعارات تنبيهات المؤقت. راجع إعدادات إشعارات النظام أيضًا.'],
     ['الموقع', 'يمكن لمواقيت الصلاة استخدام موقع الجهاز. اختر المدينة يدويًا إذا فضّلت ذلك.'],
     ['الملفات والمفاتيح', 'قد تشمل النسخة الكاملة بيانات خاصة ومفتاح Pexels. يُستبعد مفتاح Unsplash من المزامنة والنسخ الاحتياطية.']],
    'قبل مشاركة لقطة شاشة أخفِ أسماء الحسابات والروابط الخاصة والمفاتيح والملاحظات.',
    'إذا توقفت ميزة بعد تغيير إذن فافتحها مجددًا وراجع الوصول الذي تطلبه وحده. اترك الأذونات الأخرى كما هي.'])

add('troubleshooting', [
    'Troubleshooting', 'Identify the affected profile and feature before changing settings or restoring data.', 'New tab → Settings → About MarkSpace',
    [['Record the symptom', 'Note your browser, installed version, language and theme. Write down the last action and what appeared instead of the expected result.'],
     ['Protect your work', 'Export a full backup before any reset or reinstall. If data differs across devices, keep a separate copy from each.'],
     ['Repeat one action', 'Open a fresh tab in the same profile and try that action once. Use the checks below to narrow down the cause.']],
    [['Missing link', 'Select saved bookmarks in search. Try a short title or domain and read the folder path. A link hidden from collections may still be pinned.'],
     ['Stale workspace', 'Check the active browser profile, Drive account, pause state and last successful sync before editing again.'],
     ['Silent timer', 'Preview the selected sound, check mute and volume, then check browser notifications and system Focus settings.'],
     ['Frozen wallpaper', 'Check for two selected favorites, resume rotation and test a device photo to isolate online access issues.']],
    'Include short reproduction steps and a cropped screenshot with a support report. Keep backups and keys private.',
    'If a restore preview looks incomplete, cancel it and keep the originals. Avoid clearing browser storage while investigating.'], [
    'حل المشكلات', 'حدّد الملف الشخصي والميزة المتأثرة قبل تغيير الإعدادات أو استعادة البيانات.', 'تبويب جديد ← الإعدادات ← حول MarkSpace',
    [['سجّل المشكلة', 'دوّن المتصفح والإصدار المثبّت واللغة والسمة وآخر خطوة وما ظهر لك وما توقعت حدوثه.'],
     ['احمِ عملك', 'صدّر نسخة كاملة قبل إعادة الضبط أو التثبيت. إذا اختلفت الأجهزة فاحتفظ بنسخة مستقلة من كل جهاز.'],
     ['كرّر خطوة واحدة', 'افتح تبويبًا جديدًا في الملف نفسه وجرّب الإجراء مرة واحدة. استخدم الفحوص التالية لتحديد السبب.']],
    [['رابط مفقود', 'اختر البحث في العلامات المحفوظة. اكتب جزءًا من الاسم أو النطاق وراجع مسار المجلد. قد يظل الرابط المخفي من المجموعات مثبّتًا.'],
     ['مساحة قديمة', 'تحقق من الملف النشط وحساب Drive والإيقاف المؤقت ووقت آخر مزامنة ناجحة قبل تعديل البيانات مجددًا.'],
     ['مؤقت بلا صوت', 'عاين النغمة وراجع الكتم ومستوى الصوت ثم إشعارات المتصفح ووضع التركيز في النظام.'],
     ['خلفية لا تتغير', 'تأكد من تحديد صورتين في المفضلة واستأنف التغيير وجرّب صورة من الجهاز للتحقق من تأثير الاتصال.']],
    'أرفق في بلاغ الدعم خطوات قصيرة ولقطة مقصوصة تخفي بياناتك. احتفظ بالنسخ والمفاتيح لنفسك.',
    'إذا بدت معاينة الاستعادة ناقصة فألغِ العملية واحتفظ بالأصول. تجنّب مسح بيانات المتصفح أثناء الفحص.'])

add('releases', [
    'Release notes', 'Match an improvement to the version running in your browser and check what changed between updates.', 'Settings → What’s new',
    [['Find the installed version', 'Read the version in MarkSpace or the extension details in your browser. Record all three numbers.'],
     ['Open the release history', 'Find that version in the linked history. If you skipped updates, read the entries between the old and current versions.'],
     ['Check the affected feature', 'For example, version 1.38.7 reduces startup flashes with device, Unsplash and Pexels photos. Open a new tab with your usual wallpaper to compare.']],
    [['Installed version', 'The version actually running in this browser profile.'], ['Store listing', 'The release shown in the Chrome Web Store. Your browser may still be updating.'],
     ['Guide coverage', 'Screenshots reflect the documented version and sample data. Your language, theme and saved settings affect the view.']],
    'When reporting an issue after an update, include the previous working version if you know it.',
    'If the versions differ, check the correct browser profile and extension details. Keep your workspace intact while waiting for the update.'], [
    'سجل الإصدارات', 'اربط التحسين بالإصدار الذي يعمل في متصفحك وراجع ما تغيّر بين تحديثين.', 'الإعدادات ← ما الجديد',
    [['اعرف الإصدار المثبّت', 'اقرأ الرقم من MarkSpace أو تفاصيل الإضافة في المتصفح. دوّن الأجزاء الثلاثة للرقم.'],
     ['افتح سجل الإصدارات', 'ابحث عن الرقم في السجل المرتبط. إذا تخطيت تحديثات فراجع ما بين إصدارك السابق والحالي.'],
     ['جرّب الميزة المعنيّة', 'مثلًا يقلل الإصدار 1.38.7 الوميض مع صور الجهاز وUnsplash وPexels. افتح تبويبًا جديدًا بخلفيتك المعتادة للمقارنة.']],
    [['الإصدار المثبّت', 'النسخة التي تعمل فعليًا في هذا الملف الشخصي.'], ['صفحة المتجر', 'تعرض النسخة المتاحة على متجر Chrome وقد يكون المتصفح ما زال يتلقّى التحديث.'],
     ['نطاق الدليل', 'تعرض الصور إصدار الدليل ببيانات تجريبية. تختلف الواجهة بحسب لغتك وسمتك وإعداداتك المحفوظة.']],
    'عند الإبلاغ عن مشكلة بعد التحديث اذكر آخر إصدار عمل معك جيدًا إن كنت تعرفه.',
    'إذا اختلف الرقمان فتأكد من الملف الشخصي وتفاصيل الإضافة. احتفظ بمساحتك كما هي في انتظار التحديث.'])
