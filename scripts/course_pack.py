"""Translations for the open-course pages and the apply form.

Numbered labels are composed. The longer lines are written out.
Book titles and personal names stay as they are.
"""

from catalog_extra import CODES

# week, reading, video class, video, chapter, test, chapters, discussion, stories, session
_W = {
    "fil": ("Linggo", "Babasahin", "Recording ng video ng klase", "Recording ng video", "Kabanata", "Pagsusulit", "Mga kabanata", "Talakayan", "Mga kuwento", "Sesyon"),
    "ceb": ("Semana", "Basahon", "Recording sa video sa klase", "Recording sa video", "Kapitulo", "Eksam", "Mga kapitulo", "Diskusyon", "Mga sugilanon", "Sesyon"),
    "vi": ("Tuần", "Bài đọc", "Bản ghi video lớp", "Bản ghi video", "Chương", "Bài kiểm tra", "Các chương", "Thảo luận", "Các câu chuyện", "Buổi"),
    "id": ("Minggu", "Bacaan", "Rekaman video kelas", "Rekaman video", "Pasal", "Tes", "Pasal", "Diskusi", "Cerita", "Sesi"),
    "fr": ("Semaine", "Lecture", "Enregistrement vidéo du cours", "Enregistrement vidéo", "Chapitre", "Test", "Chapitres", "Discussion", "Récits", "Session"),
    "sw": ("Wiki", "Somo", "Rekodi ya video ya darasa", "Rekodi ya video", "Sura", "Mtihani", "Sura", "Majadiliano", "Hadithi", "Kipindi"),
    "am": ("ሳምንት", "ንባብ", "የክፍል ቪዲዮ ቀረጻ", "የቪዲዮ ቀረጻ", "ምዕራፍ", "ፈተና", "ምዕራፎች", "ውይይት", "ታሪኮች", "ክፍለ ጊዜ"),
    "ht": ("Semèn", "Lekti", "Anrejistreman videyo klas la", "Anrejistreman videyo", "Chapit", "Tès", "Chapit", "Diskisyon", "Istwa", "Sesyon"),
    "hi": ("सप्ताह", "पठन", "कक्षा की वीडियो रिकॉर्डिंग", "वीडियो रिकॉर्डिंग", "अध्याय", "परीक्षा", "अध्याय", "चर्चा", "कहानियाँ", "सत्र"),
    "bn": ("সপ্তাহ", "পাঠ", "ক্লাসের ভিডিও রেকর্ড", "ভিডিও রেকর্ড", "অধ্যায়", "পরীক্ষা", "অধ্যায়", "আলোচনা", "গল্প", "সেশন"),
    "ne": ("हप्ता", "पढाइ", "कक्षाको भिडियो रेकर्ड", "भिडियो रेकर्ड", "अध्याय", "परीक्षा", "अध्याय", "छलफल", "कथा", "सत्र"),
    "ur": ("ہفتہ", "مطالعہ", "کلاس کی ویڈیو ریکارڈنگ", "ویڈیو ریکارڈنگ", "باب", "امتحان", "ابواب", "گفتگو", "کہانیاں", "نشست"),
    "my": ("ပတ်", "ဖတ်စာ", "အတန်းဗီဒီယိုမှတ်တမ်း", "ဗီဒီယိုမှတ်တမ်း", "အခန်း", "စာမေးပွဲ", "အခန်း", "ဆွေးနွေးချက်", "ပုံပြင်", "အစည်းအဝေး"),
    "km": ("សប្តាហ៍", "អត្ថបទអាន", "វីដេអូថ្នាក់", "វីដេអូ", "ជំពូក", "តេស្ត", "ជំពូក", "ការពិភាក្សា", "រឿង", "វគ្គ"),
    "lo": ("ອາທິດ", "ບົດອ່ານ", "ວິດີໂອຫ້ອງຮຽນ", "ວິດີໂອ", "ບົດ", "ການທົດສອບ", "ບົດ", "ການສົນທະນາ", "ເລື່ອງ", "ພາກ"),
    "th": ("สัปดาห์", "บทอ่าน", "บันทึกวิดีโอชั้นเรียน", "บันทึกวิดีโอ", "บท", "แบบทดสอบ", "บท", "การสนทนา", "เรื่องราว", "ครั้ง"),
    "zh-Hans": ("周", "阅读", "课堂视频", "视频", "章", "测验", "章", "讨论", "故事", "课"),
    "zh-Hant": ("週", "閱讀", "課堂影片", "影片", "章", "測驗", "章", "討論", "故事", "課"),
    "ja": ("週", "読書", "授業の動画", "動画", "章", "テスト", "章", "話し合い", "物語", "回"),
    "ko": ("주", "읽기", "수업 영상", "영상", "장", "시험", "장", "토론", "이야기", "회"),
    "ms": ("Minggu", "Bacaan", "Rakaman video kelas", "Rakaman video", "Bab", "Ujian", "Bab", "Perbincangan", "Cerita", "Sesi"),
    "dz": ("བདུན་ཕྲག", "ཀློག་ཆ", "སློབ་ཁང་གི་བརྙན", "བརྙན", "ལེའུ", "ཚོད་ལྟ", "ལེའུ", "གྲོས་བསྡུར", "གཏམ་རྒྱུད", "ཚོགས"),
    "ar": ("أسبوع", "قراءة", "تسجيل فيديو للصف", "تسجيل فيديو", "الأصحاح", "اختبار", "الأصحاحات", "حوار", "قصص", "جلسة"),
    "ru": ("Неделя", "Чтение", "Видеозапись занятия", "Видеозапись", "Глава", "Тест", "Главы", "Обсуждение", "Истории", "Занятие"),
    "ro": ("Săptămâna", "Lectură", "Înregistrare video a cursului", "Înregistrare video", "Capitolul", "Test", "Capitolele", "Discuție", "Povestiri", "Sesiune"),
    "hu": ("Hét", "Olvasmány", "Az óra videófelvétele", "Videófelvétel", "Fejezet", "Teszt", "Fejezetek", "Megbeszélés", "Történetek", "Alkalom"),
    "mk": ("Недела", "Читање", "Видеоснимка од часот", "Видеоснимка", "Поглавје", "Тест", "Поглавја", "Разговор", "Приказни", "Сесија"),
    "de": ("Woche", "Lektüre", "Videoaufnahme des Kurses", "Videoaufnahme", "Kapitel", "Test", "Kapitel", "Gespräch", "Geschichten", "Sitzung"),
    "sv": ("Vecka", "Läsning", "Videoinspelning av lektionen", "Videoinspelning", "Kapitel", "Test", "Kapitel", "Samtal", "Berättelser", "Samling"),
}


def _bits(lang):
    return _W[lang]


def _bits(lang):
    return _W[lang]


def _numbered(lang):
    week, reading, vclass, vrec, chapter, test, chapters, discussion, stories, session = _bits(lang)
    out = {}
    cjk = lang in ("zh-Hans", "zh-Hant", "ja", "ko")
    for n in range(1, 7):
        if cjk:
            out[f"Week {n} Reading"] = f"第{n}{week}{reading}" if lang != "ko" else f"{n}{week} {reading}"
            out[f"Week {n} Video Class Recording"] = f"第{n}{week}{vclass}" if lang != "ko" else f"{n}{week} {vclass}"
        else:
            out[f"Week {n} Reading"] = f"{week} {n}: {reading}"
            out[f"Week {n} Video Class Recording"] = f"{week} {n}: {vclass}"
    for n in (2, 3):
        if cjk:
            out[f"Week {n} Video Recording"] = f"第{n}{week}{vrec}" if lang != "ko" else f"{n}{week} {vrec}"
        else:
            out[f"Week {n} Video Recording"] = f"{week} {n}: {vrec}"
    for n in range(1, 14):
        if cjk:
            out[f"Chapter {n} Test"] = f"第{n}{chapter}{test}" if lang != "ko" else f"{n}{chapter} {test}"
        else:
            out[f"Chapter {n} Test"] = f"{chapter} {n}: {test}"
    for pair in ("1–2", "3–4", "5–7", "8–9", "10–11", "12–13"):
        if cjk:
            out[f"Chapters {pair}"] = f"第{pair}{chapters}" if lang != "ko" else f"{pair}{chapters}"
        else:
            out[f"Chapters {pair}"] = f"{chapters} {pair}"
    from catalog_extra import EXTRA
    mentor = EXTRA["Mentoring"][lang]
    for n in range(1, 12):
        if cjk:
            week_label = f"第{n}{week}" if lang != "ko" else f"{n}{week}"
        else:
            week_label = f"{week} {n}"
        out[f"Mentoring Week {n}"] = f"{mentor} — {week_label}"
    disc = _WORD["discipleship"][lang]
    pion = _WORD["pioneer"][lang]
    for n in range(1, 5):
        if cjk:
            label = f"第{n}{session}" if lang != "ko" else f"{n}{session}"
        else:
            label = f"{session} {n}"
        out[f"Discipleship - Session {n}"] = f"{disc} — {label}"
        out[f"Pioneer - Session {n}"] = f"{pion} — {label}"
    for span in ("1-6", "7-12", "13-18", "19-24", "25-30", "31-34"):
        out[f"Stories: {span}"] = f"{stories}: {span}"
    return out, discussion


# Topic after "Discussion: ". Counting the Cost stays, it is a book title.
_TOPIC = {
    "Basis For Faith Part 1": {
        "fil": "Batayan ng pananampalataya, bahagi 1",
        "ceb": "Sukaranan sa pagtuo, bahin 1",
        "vi": "Nền tảng đức tin, phần 1",
        "id": "Dasar iman, bagian 1",
        "de": "Grundlage des Glaubens, Teil 1",
        "fr": "Fondement de la foi, partie 1",
        "sw": "Msingi wa imani, sehemu 1",
        "am": "የእምነት መሠረት፣ ክፍል 1",
        "ht": "Fondman lafwa, pati 1",
        "hi": "विश्वास की नींव, भाग 1",
        "bn": "বিশ্বাসের ভিত, অংশ 1",
        "ne": "विश्वासको जग, भाग 1",
        "ur": "ایمان کی بنیاد، حصہ 1",
        "my": "ယုံကြည်ခြင်းအခြေ၊ အပိုင်း 1",
        "km": "គ្រឹះនៃជំនឿ ផ្នែក 1",
        "lo": "ພື້ນຖານຂອງຄວາມເຊື່ອ, ພາກ 1",
        "th": "รากฐานความเชื่อ ส่วน 1",
        "zh-Hans": "信心的根基，第1部分",
        "zh-Hant": "信心的根基，第1部分",
        "ja": "信仰の土台、第1部",
        "ko": "믿음의 기초, 1부",
        "ms": "Asas iman, bahagian 1",
        "dz": "དད་པའི་རྨང་། ཆ་ 1",
        "ar": "أساس الإيمان، الجزء 1",
        "ru": "Основание веры, часть 1",
        "ro": "Temelia credinței, partea 1",
        "hu": "A hit alapja, 1. rész",
        "mk": "Темел на верата, дел 1",
        "sv": "Trons grund, del 1",
    },
}


def _fill_topics():
    """Build the rest of the discussion topics from the part-1 pattern and short titles."""
    base = _TOPIC["Basis For Faith Part 1"]
    part2 = {}
    firm1 = {}
    firm2 = {}
    follow = {}
    provision = {}
    nehemiah = {}
    responder = {}
    warfare = {}
    story1 = {}
    story2 = {}
    for lang, text in base.items():
        part2[lang] = text.replace("1", "2").replace("partie 1", "partie 2").replace("partea 1", "partea 2").replace("Teil 1", "Teil 2").replace("del 1", "del 2").replace("1. rész", "2. rész")
        # The replace of 1->2 also hits nothing else in these short strings except the part number.
        firm1[lang] = {
            "fil": "Matibay na pundasyon, bahagi 1",
            "ceb": "Lig-on nga pundasyon, bahin 1",
            "vi": "Nền vững, phần 1",
            "id": "Fondasi yang teguh, bagian 1",
            "fr": "Fondations fermes, partie 1",
            "sw": "Misingi imara, sehemu 1",
            "am": "ጽኑ መሠረት፣ ክፍል 1",
            "ht": "Fondasyon fèm, pati 1",
            "hi": "दृढ़ नींव, भाग 1",
            "bn": "দৃঢ় ভিত, অংশ 1",
            "ne": "दृढ जग, भाग 1",
            "ur": "مضبوط بنیاد، حصہ 1",
            "my": "ခိုင်မာသောအခြေ၊ အပိုင်း 1",
            "km": "គ្រឹះរឹងមាំ ផ្នែក 1",
            "lo": "ພື້ນຖານໝັ້ນ, ພາກ 1",
            "th": "รากฐานมั่นคง ส่วน 1",
            "zh-Hans": "坚固的根基，第1部分",
            "zh-Hant": "堅固的根基，第1部分",
            "ja": "堅い土台、第1部",
            "ko": "견고한 기초, 1부",
            "ms": "Asas yang teguh, bahagian 1",
            "dz": "རྨང་བརྟན་པོ། ཆ་ 1",
            "ar": "أساسات ثابتة، الجزء 1",
            "ru": "Твёрдое основание, часть 1",
            "ro": "Temelii tari, partea 1",
            "hu": "Szilárd alap, 1. rész",
            "mk": "Цврст темел, дел 1",
            "de": "Festes Fundament, Teil 1",
            "sv": "Fast grund, del 1",
        }[lang]
        firm2[lang] = firm1[lang].replace("1", "2").replace("partie 1", "partie 2").replace("partea 1", "partea 2").replace("Teil 1", "Teil 2").replace("del 1", "del 2").replace("1. rész", "2. rész")
        follow[lang] = {
            "fil": "Sumunod ka sa akin",
            "ceb": "Sumunod kanako",
            "vi": "Hãy theo ta",
            "id": "Ikutlah Aku",
            "fr": "Suis-moi",
            "sw": "Nifuate",
            "am": "ተከተሉኝ",
            "ht": "Swiv mwen",
            "hi": "मेरे पीछे आओ",
            "bn": "আমার অনুসরণ করো",
            "ne": "मलाई पछ्याऊ",
            "ur": "میرے پیچھے آؤ",
            "my": "ငါ့နောက်လိုက်",
            "km": "តាមខ្ញុំ",
            "lo": "ຕາມເຮົາ",
            "th": "ตามเรามา",
            "zh-Hans": "来跟从我",
            "zh-Hant": "來跟從我",
            "ja": "わたしに従ってきなさい",
            "ko": "나를 따르라",
            "ms": "Ikutlah Aku",
            "dz": "ངའི་རྗེས་སུ་ཤོག",
            "ar": "اتبعني",
            "ru": "Следуй за Мною",
            "ro": "Urmează-mă",
            "hu": "Kövess engem",
            "mk": "Следи ме",
            "de": "Folge mir",
            "sv": "Följ mig",
        }[lang]
        provision[lang] = {
            "fil": "Ang paglalaan ng Diyos",
            "ceb": "Ang paghatag sa Dios",
            "vi": "Sự chu cấp của Đức Chúa Trời",
            "id": "Penyediaan Allah",
            "fr": "La provision de Dieu",
            "sw": "Maandalizi ya Mungu",
            "am": "የእግዚአብሔር አቅርቦት",
            "ht": "Pwovizyon Bondye",
            "hi": "परमेश्वर की आपूर्ति",
            "bn": "ঈশ্বরের যোগান",
            "ne": "परमेश्वरको आपूर्ति",
            "ur": "خدا کی فراہمی",
            "my": "ဘုရားသခင်၏ထောက်ပံ့မှု",
            "km": "ការផ្គត់ផ្គង់របស់ព្រះ",
            "lo": "ການຈັດໃຫ້ຂອງພຣະເຈົ້າ",
            "th": "การจัดเตรียมของพระเจ้า",
            "zh-Hans": "上帝的供应",
            "zh-Hant": "上帝的供應",
            "ja": "神の備え",
            "ko": "하나님의 공급",
            "ms": "Penyediaan Allah",
            "dz": "དཀོན་མཆོག་གི་སྦྱོར་བ",
            "ar": "إعالة الله",
            "ru": "Божье обеспечение",
            "ro": "Purtarea de grijă a lui Dumnezeu",
            "hu": "Isten gondviselése",
            "mk": "Божјето снабдување",
            "de": "Gottes Versorgung",
            "sv": "Guds försörjning",
        }[lang]
        nehemiah[lang] = {
            "fil": "Nehemias",
            "ceb": "Nehemias",
            "vi": "Nê-hê-mi",
            "id": "Nehemia",
            "fr": "Néhémie",
            "sw": "Nehemia",
            "am": "ነህምያ",
            "ht": "Neyemi",
            "hi": "नहेम्याह",
            "bn": "নেহেমিয়া",
            "ne": "नहेम्याह",
            "ur": "نحمیاہ",
            "my": "နေဟမိ",
            "km": "នេហេមា",
            "lo": "ເນເຮມີຢາ",
            "th": "เนหะมีย์",
            "zh-Hans": "尼希米",
            "zh-Hant": "尼希米",
            "ja": "ネヘミヤ",
            "ko": "느헤미야",
            "ms": "Nehemia",
            "dz": "ནེ་ཧེ་མི་ཡ",
            "ar": "نحميا",
            "ru": "Неемия",
            "ro": "Neemia",
            "hu": "Nehémiás",
            "mk": "Неемија",
            "de": "Nehemia",
            "sv": "Nehemja",
        }[lang]
        responder[lang] = {
            "fil": "Ang tumutugon",
            "ceb": "Ang mitubag",
            "vi": "Người đáp lại",
            "id": "Orang yang menanggapi",
            "fr": "Celui qui répond",
            "sw": "Anayejibu",
            "am": "ምላሽ ሰጪ",
            "ht": "Moun ki reponn",
            "hi": "उत्तर देने वाला",
            "bn": "যে সাড়া দেয়",
            "ne": "जवाफ दिने",
            "ur": "جواب دینے والا",
            "my": "တုံ့ပြန်သူ",
            "km": "អ្នកឆ្លើយ",
            "lo": "ຜູ້ຕອບ",
            "th": "ผู้ตอบสนอง",
            "zh-Hans": "回应的人",
            "zh-Hant": "回應的人",
            "ja": "応答する者",
            "ko": "응답하는 사람",
            "ms": "Orang yang menjawab",
            "dz": "ལན་འདེབས་མཁན",
            "ar": "من يجيب",
            "ru": "Откликающийся",
            "ro": "Cel care răspunde",
            "hu": "Aki válaszol",
            "mk": "Оној што одговара",
            "de": "Der Antwortende",
            "sv": "Den som svarar",
        }[lang]
        warfare[lang] = {
            "fil": "Digmaang espirituwal",
            "ceb": "Gubat espirituhanon",
            "vi": "Chiến trận thuộc linh",
            "id": "Peperangan rohani",
            "fr": "Combat spirituel",
            "sw": "Vita vya kiroho",
            "am": "መንፈሳዊ ውጊያ",
            "ht": "Lagè espirityèl",
            "hi": "आत्मिक युद्ध",
            "bn": "আত্মিক যুদ্ধ",
            "ne": "आत्मिक युद्ध",
            "ur": "روحانی جنگ",
            "my": "ဝိညာဉ်တိုက်ပွဲ",
            "km": "សង្គ្រាមខាងវិញ្ញាណ",
            "lo": "ສົງຄາມຝ່າຍວິນຍານ",
            "th": "สงครามฝ่ายวิญญาณ",
            "zh-Hans": "属灵争战",
            "zh-Hant": "屬靈爭戰",
            "ja": "霊の戦い",
            "ko": "영적 전쟁",
            "ms": "Peperangan rohani",
            "dz": "སེམས་ཀྱི་དམག",
            "ar": "حرب روحية",
            "ru": "Духовная брань",
            "ro": "Război duhovnicesc",
            "hu": "Lelki harc",
            "mk": "Духовна борба",
            "de": "Geistlicher Kampf",
            "sv": "Andlig strid",
        }[lang]
        story1[lang] = {
            "fil": "Pagsasalaysay, bahagi 1",
            "ceb": "Pagsugilon, bahin 1",
            "vi": "Kể chuyện, phần 1",
            "id": "Bercerita, bagian 1",
            "fr": "Raconter, partie 1",
            "sw": "Kusimulia, sehemu 1",
            "am": "ታሪክ መናገር፣ ክፍል 1",
            "ht": "Rakonte istwa, pati 1",
            "hi": "कथा सुनाना, भाग 1",
            "bn": "গল্প বলা, অংশ 1",
            "ne": "कथा भन्ने, भाग 1",
            "ur": "کہانی سنانا، حصہ 1",
            "my": "ပုံပြင်ပြောခြင်း၊ အပိုင်း 1",
            "km": "និទានរឿង ផ្នែក 1",
            "lo": "ການເລົ່າເລື່ອງ, ພາກ 1",
            "th": "การเล่าเรื่อง ส่วน 1",
            "zh-Hans": "讲故事，第1部分",
            "zh-Hant": "講故事，第1部分",
            "ja": "物語を語る、第1部",
            "ko": "이야기하기, 1부",
            "ms": "Bercerita, bahagian 1",
            "dz": "གཏམ་རྒྱུད་བཤད་པ། ཆ་ 1",
            "ar": "سرد القصص، الجزء 1",
            "ru": "Рассказ историй, часть 1",
            "ro": "Povestire, partea 1",
            "hu": "Történetmondás, 1. rész",
            "mk": "Раскажување, дел 1",
            "de": "Geschichten erzählen, Teil 1",
            "sv": "Berättande, del 1",
        }[lang]
        story2[lang] = story1[lang].replace("1", "2").replace("partie 1", "partie 2").replace("partea 1", "partea 2").replace("Teil 1", "Teil 2").replace("del 1", "del 2").replace("1. rész", "2. rész")
    _TOPIC["Basis for Faith Part 2"] = part2
    _TOPIC["Firm Foundations Part 1"] = firm1
    _TOPIC["Firm Foundation Part 2"] = firm2
    _TOPIC["Follow Me"] = follow
    _TOPIC["God’s Provision"] = provision
    _TOPIC["Nehemiah"] = nehemiah
    _TOPIC["Responder"] = responder
    _TOPIC["Spiritual Warfare"] = warfare
    _TOPIC["Storytelling Part 1"] = story1
    _TOPIC["Storytelling Part 2"] = story2
    _TOPIC["Counting the Cost"] = {lang: "Counting the Cost" for lang in CODES}


_fill_topics()


def _one(lang, table):
    if lang not in table:
        raise KeyError(lang)
    return table[lang]


def overview_strings(lang):
    """English source -> translation for one edition language."""
    if lang in ("nv", "cro", "lkt"):
        from tribal import translate

        return {english: translate(lang, english) for english in overview_strings("sv")}
    out, discussion = _numbered(lang)
    for topic, table in _TOPIC.items():
        out[f"Discussion: {topic}"] = f"{discussion}: {_one(lang, table)}"
    out.update(_titles(lang))
    out.update(_apply(lang))
    heading = out.get("Resources Mentioned in Session 2")
    for key in list(out):
        if key.startswith("Resources Mentioned in Session 2 \n") and heading:
            rest = out[key].split("\n", 1)[1]
            out[key] = heading + "\n" + rest
    from catalog_extra import EXTRA
    for english, row in EXTRA.items():
        if lang in row:
            out.setdefault(english, row[lang])
    return out


def _titles(lang):
    """Short page and item titles. Names and book titles stay."""
    return {key: table[lang] for key, table in _TITLES.items()}


def _apply(lang):
    return {key: table[lang] for key, table in _APPLY.items()}


def _r(**kwargs):
    missing = [code for code in CODES if code not in kwargs]
    if missing:
        raise SystemExit("course pack missing " + ", ".join(missing))
    return {code: kwargs[code] for code in CODES}


from course_pack_data import APPLY as _APPLY, TITLES as _TITLES  # noqa: E402

_WORD = {
    "discipleship": _r(
        fil="Pagiging alagad", ceb="Pagkatun-an", vi="Môn đồ hóa", id="Pemuridan",
        fr="Formation de disciples", sw="Uanafunzi", am="ደቀመዝሙርነት", ht="Fè disip",
        hi="चेला बनाना", bn="শিষ্যত্ব", ne="चेला बनाउने", ur="شاگردی",
        my="တပည့်ပြုခြင်း", km="ការធ្វើជាសិស្ស", lo="ການເຮັດສານຸສິດ", th="การเป็นสาวก",
        **{"zh-Hans": "门徒训练", "zh-Hant": "門徒訓練", "ja": "弟子訓練", "ko": "제자훈련"},
        ms="Pemuridan", dz="སློབ་མ་བཟོ་བ", ar="التلمذة", ru="Ученичество",
        ro="Ucenicie", hu="Tanítványság", mk="Учеништво", de="Jüngerschaft", sv="Lärjungaskap",
    ),
    "pioneer": _r(
        fil="Tagapanguna", ceb="Pioneer", vi="Tiên phong", id="Pelopor",
        fr="Pionnier", sw="Paionia", am="አቅኚ", ht="Pyonye",
        hi="अग्रदूत", bn="অগ্রদূত", ne="अग्रगामी", ur="پیشرو",
        my="ရှေ့ဆောင်", km="អ្នកត្រួសត្រាយ", lo="ຜູ້ບຸກເບີກ", th="ผู้บุกเบิก",
        **{"zh-Hans": "开拓", "zh-Hant": "開拓", "ja": "開拓", "ko": "개척"},
        ms="Perintis", dz="སྔོན་འགྲོ", ar="رائد", ru="Первопроходец",
        ro="Pionier", hu="Úttörő", mk="Пионер", de="Pionier", sv="Pionjär",
    ),
}
