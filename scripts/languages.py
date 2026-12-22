"""Published languages. Names are the languages' own names. No flags."""

MENU_CODES = (
    "en", "es", "pt", "fil", "ceb", "vi", "id",
    "fr", "sw", "am", "ht", "hi", "bn", "ne", "ur", "my", "km", "lo", "th",
    "zh-Hans", "zh-Hant", "ja", "ko", "ms", "dz", "ar", "ru", "ro", "hu", "mk", "de", "sv",
    "nv", "cro", "lkt",
)
SEMESTER_CODES = ("en", "es", "pt", "fil", "ceb", "vi", "id")
NEW_CODES = tuple(code for code in MENU_CODES if code not in ("en", "es", "pt", "fil", "ceb", "vi", "id"))
RTL_CODES = ("ar", "ur")

NAMES = {
    "en": "English",
    "es": "Español",
    "pt": "Português",
    "fil": "Filipino",
    "ceb": "Cebuano",
    "vi": "Tiếng Việt",
    "id": "Bahasa Indonesia",
    "fr": "Français",
    "sw": "Kiswahili",
    "am": "አማርኛ",
    "ht": "Kreyòl ayisyen",
    "hi": "हिन्दी",
    "bn": "বাংলা",
    "ne": "नेपाली",
    "ur": "اردو",
    "my": "မြန်မာ",
    "km": "ខ្មែរ",
    "lo": "ລາວ",
    "th": "ไทย",
    "zh-Hans": "简体中文",
    "zh-Hant": "繁體中文",
    "ja": "日本語",
    "ko": "한국어",
    "ms": "Bahasa Melayu",
    "dz": "རྫོང་ཁ",
    "ar": "العربية",
    "ru": "Русский",
    "ro": "Română",
    "hu": "Magyar",
    "mk": "Македонски",
    "de": "Deutsch",
    "sv": "Svenska",
}

LOCALES = {
    "fil": "fil_PH", "ceb": "ceb_PH", "vi": "vi_VN", "id": "id_ID",
    "fr": "fr_FR", "sw": "sw", "am": "am_ET", "ht": "ht", "hi": "hi_IN",
    "bn": "bn_BD", "ne": "ne_NP", "ur": "ur_PK", "my": "my_MM", "km": "km_KH",
    "lo": "lo_LA", "th": "th_TH", "zh-Hans": "zh_Hans", "zh-Hant": "zh_Hant",
    "ja": "ja_JP", "ko": "ko_KR", "ms": "ms_MY", "dz": "dz_BT", "ar": "ar",
    "ru": "ru_RU", "ro": "ro_RO", "hu": "hu_HU", "mk": "mk_MK", "de": "de_DE",
    "sv": "sv_SE",
}

# Literal name of Pentecostal Church of God. Not a name for Almighty God.
CHURCH = {code: "Pentecostal Church of God" for code in (
    "fr", "sw", "am", "ht", "hi", "bn", "ne", "ur", "my", "km", "lo", "th",
    "zh-Hans", "zh-Hant", "ja", "ko", "ms", "dz", "ar", "ru", "ro", "hu", "mk", "de", "sv",
)}

# Script font file, loaded only on pages in that language. Empty means the shared Latin face.
FONT = {
    "am": "ethiopic",
    "hi": "devanagari",
    "ne": "devanagari",
    "bn": "bengali",
    "ur": "nastaliq",
    "ar": "arabic",
    "my": "myanmar",
    "km": "khmer",
    "lo": "lao",
    "th": "thai",
    "dz": "tibetan",
    "zh-Hans": "cjk-sc",
    "zh-Hant": "cjk-tc",
    "ja": "cjk-ja",
    "ko": "cjk-ko",
    "ru": "cyrillic",
    "mk": "cyrillic",
}

SEARCH = {
    "en": "Search languages",
    "es": "Buscar idioma",
    "pt": "Buscar idioma",
    "fil": "Hanapin ang wika",
    "ceb": "Pangitaa ang pinulongan",
    "vi": "Tìm ngôn ngữ",
    "id": "Cari bahasa",
    "fr": "Rechercher une langue",
    "sw": "Tafuta lugha",
    "am": "ቋንቋ ፈልግ",
    "ht": "Chèche yon lang",
    "hi": "भाषा खोजें",
    "bn": "ভাষা খুঁজুন",
    "ne": "भाषा खोज्नुहोस्",
    "ur": "زبان تلاش کریں",
    "my": "ဘာသာစကား ရှာရန်",
    "km": "ស្វែងរកភាសា",
    "lo": "ຊອກຫາພາສາ",
    "th": "ค้นหาภาษา",
    "zh-Hans": "搜索语言",
    "zh-Hant": "搜尋語言",
    "ja": "言語を検索",
    "ko": "언어 검색",
    "ms": "Cari bahasa",
    "dz": "སྐད་ཡིག་འཚོལ།",
    "ar": "البحث في اللغات",
    "ru": "Найти язык",
    "ro": "Caută o limbă",
    "hu": "Nyelv keresése",
    "mk": "Пребарај јазик",
    "de": "Sprache suchen",
    "sv": "Sök språk",
}

LANG_LIST = {
    "en": "Languages",
    "es": "Idiomas",
    "pt": "Idiomas",
    "fil": "Mga wika",
    "ceb": "Mga pinulongan",
    "vi": "Ngôn ngữ",
    "id": "Bahasa",
    "fr": "Langues",
    "sw": "Lugha",
    "am": "ቋንቋዎች",
    "ht": "Lang",
    "hi": "भाषाएँ",
    "bn": "ভাষা",
    "ne": "भाषाहरू",
    "ur": "زبانیں",
    "my": "ဘာသာစကား",
    "km": "ភាសា",
    "lo": "ພາສາ",
    "th": "ภาษา",
    "zh-Hans": "语言",
    "zh-Hant": "語言",
    "ja": "言語",
    "ko": "언어",
    "ms": "Bahasa",
    "dz": "སྐད་ཡིག",
    "ar": "اللغات",
    "ru": "Языки",
    "ro": "Limbi",
    "hu": "Nyelvek",
    "mk": "Јазици",
    "de": "Sprachen",
    "sv": "Språk",
}

PATH_LABEL = {
    "fr": "Voir le chemin de mission sur PCG Global Missions",
    "de": "Den Missionsweg auf PCG Global Missions ansehen",
    "sv": "Se missionsvägen på PCG Global Missions",
    "ro": "Vedeți calea de misiune pe PCG Global Missions",
    "hu": "A missziós út a PCG Global Missions oldalán",
    "ru": "Путь миссии на PCG Global Missions",
    "mk": "Патеката на мисијата на PCG Global Missions",
    "ar": "انظروا طريق الإرسالية على PCG Global Missions",
    "ur": "مشن کا راستہ PCG Global Missions پر دیکھیں",
    "sw": "Tazama njia ya utume kwenye PCG Global Missions",
    "am": "የተልእኮ መንገዱን በ PCG Global Missions ይመልከቱ",
    "ht": "Gade chemen misyon an sou PCG Global Missions",
    "hi": "PCG Global Missions पर मिशन का मार्ग देखें",
    "bn": "PCG Global Missions-এ মিশনের পথ দেখুন",
    "ne": "PCG Global Missions मा मिसनको बाटो हेर्नुहोस्",
    "my": "PCG Global Missions တွင် သာသနာလမ်းကို ကြည့်ပါ",
    "km": "មើលផ្លូវបេសកកម្មនៅ PCG Global Missions",
    "lo": "ເບິ່ງເສັ້ນທາງພາລະກິດຢູ່ PCG Global Missions",
    "th": "ดูเส้นทางพันธกิจบน PCG Global Missions",
    "ms": "Lihat laluan misi di PCG Global Missions",
    "zh-Hans": "在 PCG Global Missions 上看宣教之路",
    "zh-Hant": "在 PCG Global Missions 上看宣教之路",
    "ja": "PCG Global Missions で宣教の道を見る",
    "ko": "PCG Global Missions에서 선교의 길을 보다",
    "dz": "PCG Global Missions ནང་འཕྲིན་ལས་ཀྱི་ལམ་ལ་ལྟ།",
}

HOME_DESC = {
    "fr": "Pentecostal Theological Consortium (PTC) sur ptconline.global forme des ouvriers de la moisson avec des cours ouverts, à leur rythme, de Mission One Eleven et de Messenger College.",
    "sw": "Pentecostal Theological Consortium (PTC) kwenye ptconline.global huwafunza wafanyakazi wa mavuno kwa kozi wazi, kwa kasi yao, kutoka Mission One Eleven na Messenger College.",
    "am": "Pentecostal Theological Consortium (PTC) በ ptconline.global የመከር ሠራተኞችን በክፍት ኮርሶች፣ በራሳቸው ፍጥነት፣ ከ Mission One Eleven እና ከ Messenger College ያሠለጥናል።",
    "ht": "Pentecostal Theological Consortium (PTC) sou ptconline.global fòme travayè rekòt ak kou ouvè, nan pwòp ritm yo, soti nan Mission One Eleven ak Messenger College.",
    "hi": "Pentecostal Theological Consortium (PTC) ptconline.global पर कटनी के काम करने वालों को Mission One Eleven और Messenger College के खुले पाठ्यक्रमों से, उनकी अपनी गति पर, तैयार करता है।",
    "bn": "Pentecostal Theological Consortium (PTC) ptconline.global-এ ফসলের কর্মীদের Mission One Eleven ও Messenger College-এর খোলা কোর্সে, তাদের নিজের গতিতে, প্রস্তুত করে।",
    "ne": "Pentecostal Theological Consortium (PTC) ले ptconline.global मा कटनीका कामदारहरूलाई Mission One Eleven र Messenger College का खुला पाठ्यक्रमबाट, आफ्नै गतिमा, तयार पार्छ।",
    "ur": "Pentecostal Theological Consortium (PTC) ptconline.global پر فصل کے کارکنوں کو Mission One Eleven اور Messenger College کے کھلے کورسز سے، ان کی اپنی رفتار پر، تیار کرتا ہے۔",
    "my": "Pentecostal Theological Consortium (PTC) သည် ptconline.global တွင် ရိတ်သိမ်းရေးလုပ်သားများကို Mission One Eleven နှင့် Messenger College ၏ ဖွင့်ထားသော သင်တန်းများဖြင့် မိမိတို့အရှိန်အတိုင်း ပြင်ဆင်ပေးသည်။",
    "km": "Pentecostal Theological Consortium (PTC) នៅ ptconline.global បណ្ដុះបណ្ដាលអ្នកធ្វើការច្រូតកាត់ដោយវគ្គបើកចំហ តាមល្បឿនរបស់ពួកគេ ពី Mission One Eleven និង Messenger College។",
    "lo": "Pentecostal Theological Consortium (PTC) ຢູ່ ptconline.global ຝຶກຄົນງານການເກັບກ່ຽວດ້ວຍຫຼັກສູດເປີດ, ຕາມຈັງຫວະຂອງເຂົາເຈົ້າ, ຈາກ Mission One Eleven ແລະ Messenger College.",
    "th": "Pentecostal Theological Consortium (PTC) ที่ ptconline.global ฝึกคนงานแห่งการเก็บเกี่ยวด้วยหลักสูตรเปิด ตามจังหวะของพวกเขา จาก Mission One Eleven และ Messenger College",
    "zh-Hans": "Pentecostal Theological Consortium (PTC) 在 ptconline.global 用 Mission One Eleven 与 Messenger College 的公开课程，按各人的进度，训练收割的工人。",
    "zh-Hant": "Pentecostal Theological Consortium (PTC) 在 ptconline.global 用 Mission One Eleven 與 Messenger College 的公開課程，按各人的進度，訓練收割的工人。",
    "ja": "Pentecostal Theological Consortium (PTC) は ptconline.global で、Mission One Eleven と Messenger College の公開コースにより、各自のペースで刈り入れの働き人を訓練します。",
    "ko": "Pentecostal Theological Consortium (PTC)는 ptconline.global에서 Mission One Eleven과 Messenger College의 열린 과정으로, 각자의 속도에 맞춰 추수 일꾼을 훈련합니다.",
    "ms": "Pentecostal Theological Consortium (PTC) di ptconline.global melatih pekerja tuaian dengan kursus terbuka, mengikut rentak mereka, dari Mission One Eleven dan Messenger College.",
    "dz": "Pentecostal Theological Consortium (PTC) ཡིས་ ptconline.global ནང་ Mission One Eleven དང་ Messenger College ཡི་སྒོ་ཕྱེ་བའི་སློབ་ཚན་གྱིས་སྟོན་ཐོག་གི་ལས་མི་རྣམས་རང་གི་གོམ་སྟབས་ལྟར་སྦྱོང་བརྡར་བྱེད།",
    "ar": "يُعدّ Pentecostal Theological Consortium (PTC) على ptconline.global عمال الحصاد بدورات وحة، حسب سرعتهم، من Mission One Eleven وMessenger College.",
    "ru": "Pentecostal Theological Consortium (PTC) на ptconline.global готовит работников жатвы открытыми курсами, в их собственном темпе, от Mission One Eleven и Messenger College.",
    "ro": "Pentecostal Theological Consortium (PTC) pe ptconline.global formează lucrători pentru seceriș cu cursuri deschise, în ritmul lor, de la Mission One Eleven și Messenger College.",
    "hu": "A Pentecostal Theological Consortium (PTC) a ptconline.global oldalon aratómunkásokat képez nyílt tanfolyamokkal, a saját tempójukban, a Mission One Eleven és a Messenger College anyagából.",
    "mk": "Pentecostal Theological Consortium (PTC) на ptconline.global подготвува работници на жетвата со отворени курсеви, по нивно темпо, од Mission One Eleven и Messenger College.",
    "de": "Pentecostal Theological Consortium (PTC) auf ptconline.global bildet Erntearbeiter mit offenen Kursen im eigenen Tempo von Mission One Eleven und Messenger College aus.",
    "sv": "Pentecostal Theological Consortium (PTC) på ptconline.global utbildar skördearbetare med öppna kurser, i deras egen takt, från Mission One Eleven och Messenger College.",
}

# Shown on the self-paced player when the lesson itself is still English.
LESSON_NOTE = {
    "fr": "Les leçons de cette page sont en anglais pour le moment.",
    "sw": "Masomo katika ukurasa huu yako kwa Kiingereza kwa sasa.",
    "am": "በዚህ ገጽ ላይ ያሉት ትምህርቶች ለጊዜው በእንግሊዝኛ ናቸው።",
    "ht": "Leson yo sou paj sa a an anglè pou kounye a.",
    "hi": "इस पृष्ठ के पाठ अभी अंग्रेज़ी में हैं।",
    "bn": "এই পৃষ্ঠার পাঠগুলি আপাতত ইংরেজিতে।",
    "ne": "यस पृष्ठका पाठ अहिले अंग्रेजीमा छन्।",
    "ur": "اس صفحے کے سبق فی الحال انگریزی میں ہیں۔",
    "my": "ဤစာမျက်နှာရှိ သင်ခန်းစာများသည် ယာယီ အင်္ဂလိပ်လို ဖြစ်သည်။",
    "km": "មេរៀននៅទំព័រនេះជាភាសាអង់គ្លេសសិន។",
    "lo": "ບົດຮຽນໃນໜ້ານີ້ເປັນພາສາອັງກິດຊົ່ວຄາວ.",
    "th": "บทเรียนในหน้านี้เป็นภาษาอังกฤษชั่วคราว",
    "zh-Hans": "本页的课程暂时是英文。",
    "zh-Hant": "本頁的課程暫時是英文。",
    "ja": "このページのレッスンは、いまは英語です。",
    "ko": "이 페이지의 수업은 지금은 영어입니다.",
    "ms": "Pelajaran di halaman ini masih dalam bahasa Inggeris buat masa ini.",
    "dz": "ཤོག་ངོས་འདིའི་སློབ་ཚན་ད་ལྟ་དབྱིན་ཡིག་ནང་ཡོད།",
    "ar": "دروس هذه الصفحة بالإنجليزية في الوقت الحالي.",
    "ru": "Уроки на этой странице пока на английском.",
    "ro": "Lecțiile de pe această pagină sunt în engleză deocamdată.",
    "hu": "Az ezen az oldalon lévő leckék egyelőre angolul vannak.",
    "mk": "Лекциите на оваа страница засега се на англиски.",
    "de": "Die Lektionen auf dieser Seite sind vorerst auf Englisch.",
    "sv": "Lektionerna på den här sidan är på engelska tills vidare.",
}
# Player link under the published files. The seven original packs have their own line.
OPEN_COURSE = {
    "en": "Open the published Missiology course",
    "es": "Abrir el curso publicado de Misiología",
    "pt": "Abrir o curso publicado de Missiologia",
    "fil": "Buksan ang nailathalang kursong Missiology",
    "ceb": "Ablihi ang gipatik nga kurso sa Missiology",
    "vi": "Mở khóa học Truyền giáo học đã xuất bản",
    "id": "Buka kursus Misiologi yang sudah terbit",
    "fr": "Ouvrir le cours publié de missiologie",
    "sw": "Fungua kozi ya missiolojia iliyochapishwa",
    "am": "የታተመውን የሚስዮሎጂ ኮርስ ክፈት",
    "ht": "Louvri kou missyoloji ki pibliye a",
    "hi": "प्रकाशित मिस्सियोलॉजी पाठ्यक्रम खोलें",
    "bn": "প্রকাশিত মিসিওলজি কোর্সটি খুলুন",
    "ne": "प्रकाशित मिसियोलोजी पाठ्यक्रम खोल्नुहोस्",
    "ur": "شائع شدہ مسولوجی کورس کھولیں",
    "my": "ထုတ်ဝေထားသော မစ်ရှင်ဗေဒ သင်တန်းကို ဖွင့်ပါ",
    "km": "បើកវគ្គសិក្សាពុម្ពផ្សាយស្តីពីបេសកកម្ម",
    "lo": "ເປີດຫຼັກສູດພິມເຜີຍແຜ່ກ່ຽວກັບພາລະກິດ",
    "th": "เปิดหลักสูตรมิชชันวิทยาที่เผยแพร่แล้ว",
    "zh-Hans": "打开已发布的宣教学课程",
    "zh-Hant": "打開已發布的宣教學課程",
    "ja": "公開されている宣教学コースを開く",
    "ko": "게시된 선교학 과정을 열기",
    "ms": "Buka kursus misiologi yang diterbitkan",
    "dz": "པར་སྐྲུན་ཟིན་པའི་འཕྲིན་ལས་སློབ་ཚན་ཁ་ཕྱེ།",
    "ar": "افتح مقرر علم الإرساليات المنشور",
    "ru": "Открыть опубликованный курс миссиологии",
    "ro": "Deschide cursul publicat de misiologie",
    "hu": "A közzétett missziológia kurzus megnyitása",
    "mk": "Отвори го објавениот курс по мисиологија",
    "de": "Den veröffentlichten Missionskundekurs öffnen",
    "sv": "Öppna den publicerade kursen i missiologi",
}

LESSON_BACK = {
    "fr": "Retour à la page du cours",
    "sw": "Rudi kwenye ukurasa wa kozi",
    "am": "ወደ የኮርሱ ገጽ ተመለስ",
    "ht": "Retounen nan paj kou a",
    "hi": "पाठ्यक्रम पृष्ठ पर वापस",
    "bn": "কোর্সের পাতায় ফিরুন",
    "ne": "पाठ्यक्रम पृष्ठमा फर्कनुहोस्",
    "ur": "کورس کے صفحے پر واپس",
    "my": "သင်တန်းစာမျက်နှာသို့ ပြန်သွားရန်",
    "km": "ត្រឡប់ទៅទំព័រវគ្គ",
    "lo": "ກັບໄປໜ້າຫຼັກສູດ",
    "th": "กลับไปหน้าหลักสูตร",
    "zh-Hans": "返回课程页",
    "zh-Hant": "返回課程頁",
    "ja": "コースのページに戻る",
    "ko": "과정 페이지로 돌아가기",
    "ms": "Kembali ke halaman kursus",
    "dz": "སློབ་ཚན་གྱི་ཤོག་ངོས་ལ་ལོག",
    "ar": "العودة إلى صفحة الدورة",
    "ru": "Назад на страницу курса",
    "ro": "Înapoi la pagina cursului",
    "hu": "Vissza a kurzus oldalára",
    "mk": "Назад на страницата на курсот",
    "de": "Zurück zur Kursseite",
    "sv": "Tillbaka till kurssidan",
}

# Native American Ministries. Native names only. Added after the earlier languages.
from tribal import CODES as TRIBAL_CODES, NATIVE_NAME, translate

_HOME_EN = (
    "Pentecostal Theological Consortium (PTC) on ptconline.global trains harvest workers "
    "with open courses, at their own pace, from Mission One Eleven and Messenger College."
)
_NOTE_EN = "The lessons on this page are in English for now."
_PATH_EN = "See the mission path on PCG Global Missions"
_BACK_EN = "Back to the course page"
for _code in TRIBAL_CODES:
    NAMES[_code] = NATIVE_NAME[_code]
    LOCALES[_code] = _code
    CHURCH[_code] = "Pentecostal Church of God"
    SEARCH[_code] = translate(_code, "Search languages")
    LANG_LIST[_code] = translate(_code, "Languages")
    PATH_LABEL[_code] = translate(_code, _PATH_EN)
    HOME_DESC[_code] = translate(_code, _HOME_EN)
    LESSON_NOTE[_code] = translate(_code, _NOTE_EN)
    OPEN_COURSE[_code] = translate(_code, "Open the published Missiology course")
    LESSON_BACK[_code] = translate(_code, _BACK_EN)
