"""Translations for minister-study descriptions and outline titles.

Book titles and author names stay as published. Pentecostal Church of God,
PCG Global Missions, and Pentecostal Theological Consortium stay in English.
"""

import json
import os
import re

from languages import MENU_CODES

_DIR = os.path.dirname(__file__)
_OTHER = [code for code in MENU_CODES if code != "en"]


def _load(name):
    path = os.path.join(_DIR, "data", name)
    if not os.path.isfile(path):
        return {}
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def _desc_table():
    """slug -> lang -> text, from catalog_desc_part lists when present."""
    table = _load("catalog_desc.json")
    try:
        from data import catalog_desc_part as part
    except ImportError:
        try:
            import importlib.util
            path = os.path.join(_DIR, "data", "catalog_desc_part.py")
            spec = importlib.util.spec_from_file_location("catalog_desc_part", path)
            part = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(part)
        except Exception:
            part = None
    if part is not None and hasattr(part, "BY_SLUG"):
        catalog = _load("minister_catalog.json")
        tribal = tuple(code for code in _OTHER if code in ("nv", "cro", "lkt"))
        base_codes = tuple(code for code in _OTHER if code not in tribal)
        for slug, rows in part.BY_SLUG.items():
            if len(rows) == len(base_codes):
                from tribal import translate

                filled = dict(zip(base_codes, rows))
                english = (catalog.get(slug) or {}).get("description") or ""
                for code in tribal:
                    filled[code] = translate(code, english) if english else rows[0]
                table[slug] = filled
                continue
            if len(rows) != len(_OTHER):
                raise SystemExit(f"{slug} descriptions: expected {len(_OTHER)}, got {len(rows)}")
            table[slug] = dict(zip(_OTHER, rows))
    return table


DESCS = None
LINES = _load("catalog_lines.json")

# Frame words. The published book title is never passed through these.
FRAME = {
    "es": ("Unidad", "Capítulo", "Video", "Artículo", "Examen", "Tarea de reflexión", "Reflexión de la Escritura", "Prueba", "Proyecto final", "Introducción", "Video complementario", "Pódcast", "Blog", "Tarea", "Tema", "Parte", "Sección", "Conclusión", "Contenido del curso", "Tarea final"),
    "pt": ("Unidade", "Capítulo", "Vídeo", "Artigo", "Questionário", "Tarefa de reflexão", "Reflexão da Escritura", "Prova", "Projeto final", "Introdução", "Vídeo complementar", "Podcast", "Blog", "Tarefa", "Tópico", "Parte", "Seção", "Conclusão", "Conteúdo do curso", "Tarefa final"),
    "fil": ("Yunit", "Kabanata", "Video", "Artikulo", "Pagsusulit", "Gawaing pagninilay", "Pagninilay sa Kasulatan", "Pagsusulit", "Huling proyekto", "Panimula", "Karagdagang video", "Podcast", "Blog", "Gawain", "Paksa", "Bahagi", "Seksyon", "Wakasan", "Nilalaman ng kurso", "Huling gawain"),
    "ceb": ("Yunit", "Kapitulo", "Video", "Artikulo", "Pasulit", "Buluhaton sa pagpamalandong", "Pagpamalandong sa Kasulatan", "Eksamen", "Kataposang proyekto", "Pasiuna", "Dugang nga video", "Podcast", "Blog", "Buluhaton", "Hilisgutan", "Bahin", "Seksyon", "Kataposan", "Sulod sa kurso", "Kataposang buluhaton"),
    "vi": ("Đơn vị", "Chương", "Video", "Bài viết", "Câu hỏi", "Bài suy ngẫm", "Suy ngẫm Kinh Thánh", "Bài kiểm", "Bài tập cuối", "Dẫn nhập", "Video bổ sung", "Podcast", "Blog", "Bài tập", "Chủ đề", "Phần", "Mục", "Kết luận", "Nội dung khóa", "Bài tập cuối"),
    "id": ("Unit", "Pasal", "Video", "Artikel", "Kuis", "Tugas renungan", "Renungan Kitab", "Tes", "Proyek akhir", "Pengantar", "Video tambahan", "Podcast", "Blog", "Tugas", "Topik", "Bagian", "Bagian", "Kesimpulan", "Isi kursus", "Tugas akhir"),
    "fr": ("Unité", "Chapitre", "Vidéo", "Article", "Questionnaire", "Travail de réflexion", "Réflexion sur l'Écriture", "Contrôle", "Projet final", "Introduction", "Vidéo complémentaire", "Podcast", "Blog", "Travail", "Sujet", "Partie", "Section", "Conclusion", "Contenu du cours", "Travail final"),
    "sw": ("Kitengo", "Sura", "Video", "Makala", "Maswali", "Kazi ya kutafakari", "Tafakari ya Maandiko", "Mtihani", "Mradi wa mwisho", "Utangulizi", "Video ya ziada", "Podcast", "Blogu", "Kazi", "Mada", "Sehemu", "Sehemu", "Hitimisho", "Maudhui ya kozi", "Kazi ya mwisho"),
    "am": ("ክፍል", "ምዕራፍ", "ቪዲዮ", "ጽሑፍ", "ጥያቄ", "የማሰብ ስራ", "የመጽሐፍ ቅዱስ ማሰብ", "ፈተና", "የመጨረሻ ፕሮጀክት", "መግቢያ", "ተጨማሪ ቪዲዮ", "ፖድካስት", "ብሎግ", "ስራ", "ርዕስ", "ክፍል", "ክፍል", "መደምደሚያ", "የትምህርቱ ይዘት", "የመጨረሻ ስራ"),
    "ht": ("Inite", "Chapit", "Videyo", "Atik", "Kesyon", "Travay refleksyon", "Refleksyon sou Ekriti a", "Tès", "Pwojè final", "Entwodiksyon", "Videyo siplemantè", "Podcast", "Blog", "Travay", "Sijè", "Pati", "Seksyon", "Konklizyon", "Kontni kou a", "Travay final"),
    "hi": ("इकाई", "अध्याय", "वीडियो", "लेख", "प्रश्न", "चिंतन कार्य", "पवित्रशास्त्र चिंतन", "परीक्षा", "अंतिम परियोजना", "परिचय", "पूरक वीडियो", "पॉडकास्ट", "ब्लॉग", "कार्य", "विषय", "भाग", "खंड", "निष्कर्ष", "पाठ्यक्रम की सामग्री", "अंतिम कार्य"),
    "bn": ("ইউনিট", "অধ্যায়", "ভিডিও", "প্রবন্ধ", "প্রশ্ন", "ধ্যান কাজ", "শাস্ত্র ধ্যান", "পরীক্ষা", "চূড়ান্ত প্রকল্প", "ভূমিকা", "অতিরিক্ত ভিডিও", "পডকাস্ট", "ব্লগ", "কাজ", "বিষয়", "অংশ", "অনুচ্ছেদ", "উপসংহার", "পাঠ্যক্রমের বিষয়", "চূড়ান্ত কাজ"),
    "ne": ("एकाइ", "अध्याय", "भिडियो", "लेख", "प्रश्न", "मनन कार्य", "धर्मशास्त्र मनन", "परीक्षा", "अन्तिम परियोजना", "परिचय", "पूरक भिडियो", "पडकास्ट", "ब्लग", "कार्य", "विषय", "भाग", "खण्ड", "निष्कर्ष", "पाठ्यक्रमको सामग्री", "अन्तिम कार्य"),
    "ur": ("یونٹ", "باب", "ویڈیو", "مضمون", "سوالات", "غور کا کام", "کلام کا غور", "امتحان", "آخری منصوبہ", "تعارف", "اضافی ویڈیو", "پاڈکاسٹ", "بلاگ", "کام", "موضوع", "حصہ", "سیکشن", "نتیجہ", "کورس کا مواد", "آخری کام"),
    "my": ("ယူနစ်", "အခန်း", "ဗီဒီယို", "ဆောင်းပါး", "မေးခွန်း", "ဆင်ခြင်အလုပ်", "ကျမ်းစာဆင်ခြင်ခြင်း", "စာမေးပွဲ", "နောက်ဆုံးစီမံကိန်း", "နိဒါန်း", "ဖြည့်စွက်ဗီဒီယို", "ပေါ့ဒ်ကာစ်", "ဘလော့ဂ်", "အလုပ်", "ခေါင်းစဉ်", "အပိုင်း", "အပိုင်း", "နိဂုံး", "သင်တန်းအကြောင်းအရာ", "နောက်ဆုံးအလုပ်"),
    "km": ("ឯកតា", "ជំពូក", "វីដេអូ", "អត្ថបទ", "សំណួរ", "ការងារគិត", "ការគិតព្រះគម្ពីរ", "តេស្ត", "គម្រោងចុងក្រោយ", "សេចក្តីផ្តើម", "វីដេអូបន្ថែម", "ផតខាស", "ប្លុក", "ការងារ", "ប្រធានបទ", "ផ្នែក", "ផ្នែក", "សេចក្តីសន្និដ្ឋាន", "ខ្លឹមសារវគ្គ", "ការងារចុងក្រោយ"),
    "lo": ("ຫົວໜ່ວຍ", "ບົດ", "ວິດີໂອ", "ບົດຄວາມ", "ຄຳຖາມ", "ວຽກຄິດ", "ຄິດພຣະຄຳພີ", "ການສອບ", "ໂຄງການສຸດທ້າຍ", "ບົດນຳ", "ວິດີໂອເສີມ", "ພອດແຄສ", "ບລັອກ", "ວຽກ", "ຫົວຂໍ້", "ພາກ", "ພາກ", "ບົດສະຫຼຸບ", "ເນື້ອໃນຫຼັກສູດ", "ວຽກສຸດທ້າຍ"),
    "th": ("หน่วย", "บท", "วิดีโอ", "บทความ", "คำถาม", "งานไตร่ตรอง", "ไตร่ตรองพระคัมภีร์", "แบบทดสอบ", "โครงงานสุดท้าย", "บทนำ", "วิดีโอเสริม", "พอดแคสต์", "บล็อก", "งาน", "หัวข้อ", "ส่วน", "ส่วน", "บทสรุป", "เนื้อหาหลักสูตร", "งานสุดท้าย"),
    "zh-Hans": ("单元", "章", "视频", "文章", "测验", "反思作业", "经文反思", "测试", "期末专题", "导论", "补充视频", "播客", "博客", "作业", "主题", "部分", "节", "结论", "课程内容", "期末作业"),
    "zh-Hant": ("單元", "章", "影片", "文章", "測驗", "反思作業", "經文反思", "測試", "期末專題", "導論", "補充影片", "播客", "部落格", "作業", "主題", "部分", "節", "結論", "課程內容", "期末作業"),
    "ja": ("単元", "章", "動画", "記事", "小テスト", "黙想課題", "聖書の黙想", "試験", "最終課題", "導入", "補足動画", "ポッドキャスト", "ブログ", "課題", "主題", "部", "節", "結び", "講座の内容", "最終課題"),
    "ko": ("단원", "장", "영상", "글", "퀴즈", "묵상 과제", "성경 묵상", "시험", "최종 과제", "도입", "보충 영상", "팟캐스트", "블로그", "과제", "주제", "부", "절", "결론", "과정 내용", "최종 과제"),
    "ms": ("Unit", "Bab", "Video", "Artikel", "Kuiz", "Tugasan renungan", "Renungan Kitab", "Ujian", "Projek akhir", "Pengenalan", "Video tambahan", "Podcast", "Blog", "Tugasan", "Topik", "Bahagian", "Bahagian", "Kesimpulan", "Kandungan kursus", "Tugasan akhir"),
    "dz": ("སྡེ་ཚན", "ལེའུ", "བརྙན", "རྩོམ", "དྲི་བ", "བསམ་གཞིགས་ལས", "གསུང་རབ་བསམ་གཞིགས", "ཚོད་ལྟ", "མཇུག་གི་ལས་འཆར", "ངོ་སྤྲོད", "ཁ་སྐོང་བརྙན", "པོད་ཀསཊ", "བློག", "ལས", "བརྗོད་གཞི", "ཆ་ཤས", "ཆ་ཤས", "མཇུག་བསྡུ", "སློབ་ཚན་ནང་དོན", "མཇུག་ལས"),
    "ar": ("وحدة", "أصحاح", "فيديو", "مقال", "أسئلة", "عمل تأمّل", "تأمّل في الكتاب", "اختبار", "مشروع ختامي", "مقدمة", "فيديو إضافي", "بودكاست", "مدونة", "عمل", "موضوع", "جزء", "قسم", "خاتمة", "محتوى المساق", "عمل ختامي"),
    "ru": ("Раздел", "Глава", "Видео", "Статья", "Вопросы", "Задание на размышление", "Размышление над Писанием", "Проверка", "Итоговый проект", "Введение", "Дополнительное видео", "Подкаст", "Блог", "Задание", "Тема", "Часть", "Раздел", "Заключение", "Содержание курса", "Итоговое задание"),
    "ro": ("Unitate", "Capitol", "Video", "Articol", "Întrebări", "Lucrare de reflecție", "Reflecție asupra Scripturii", "Test", "Proiect final", "Introducere", "Video suplimentar", "Podcast", "Blog", "Lucrare", "Temă", "Parte", "Secțiune", "Concluzie", "Conținutul cursului", "Lucrare finală"),
    "hu": ("Egység", "Fejezet", "Videó", "Cikk", "Kérdések", "Elmélkedő feladat", "Írás-elmélkedés", "Teszt", "Záró projekt", "Bevezetés", "Kiegészítő videó", "Podcast", "Blog", "Feladat", "Téma", "Rész", "Szakasz", "Összegzés", "A kurzus tartalma", "Záró feladat"),
    "mk": ("Единица", "Поглавје", "Видео", "Статија", "Прашања", "Задача за размислување", "Размислување врз Писмото", "Тест", "Завршен проект", "Вовед", "Дополнително видео", "Подкаст", "Блог", "Задача", "Тема", "Дел", "Оддел", "Заклучок", "Содржина на курсот", "Завршна задача"),
    "de": ("Einheit", "Kapitel", "Video", "Artikel", "Fragen", "Aufgabe zur Besinnung", "Besinnung zur Schrift", "Test", "Abschlussprojekt", "Einführung", "Ergänzendes Video", "Podcast", "Blog", "Aufgabe", "Thema", "Teil", "Abschnitt", "Schluss", "Kursinhalt", "Abschlussaufgabe"),
    "sv": ("Enhet", "Kapitel", "Video", "Artikel", "Frågor", "Reflektionsuppgift", "Skriftreflektion", "Prov", "Slutprojekt", "Inledning", "Kompletterande video", "Podcast", "Blogg", "Uppgift", "Ämne", "Del", "Avsnitt", "Avslutning", "Kursinnehåll", "Slutuppgift"),
}

_ORD = {
    "One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5, "Six": 6, "Seven": 7,
    "Eight": 8, "Nine": 9, "Ten": 10, "Eleven": 11, "Twelve": 12, "Thirteen": 13,
}


def _phrase(lang, text):
    row = LINES.get(text) or {}
    return row.get(lang) or ""


def _num(token):
    if token.isdigit():
        return token
    return str(_ORD.get(token, token))


def translate_line(lang, text):
    exact = _phrase(lang, text)
    if exact:
        return exact
    frame = FRAME.get(lang)
    if not frame:
        if lang in ("nv", "cro", "lkt"):
            from tribal import translate

            return translate(lang, text) or ""
        return ""
    unit, chapter, video, article, quiz, reflect, scripture, test, final, intro, extra, podcast, blog, task, topic, part, section, conclusion, course, final_task = frame
    patterns = (
        (r"^Final Project$", final),
        (r"^Final Assignment$", final_task),
        (r"^Introduction$", intro),
        (r"^Course Content$", course),
        (r"^Chapter (\d+) Quiz$", lambda m: f"{quiz} {chapter.lower()} {m.group(1)}"),
        (r"^Chapter (\d+) Reflection Assignment$", lambda m: f"{reflect}, {chapter.lower()} {m.group(1)}"),
        (r"^Chapter (\d+) Scripture Reflection$", lambda m: f"{scripture}, {chapter.lower()} {m.group(1)}"),
        (r"^Chapter (\d+)$", lambda m: f"{chapter} {m.group(1)}"),
        (r"^Unit (\d+) Quiz$", lambda m: f"{quiz} {unit.lower()} {m.group(1)}"),
        (r"^Unit (\d+) Test$", lambda m: f"{test} {unit.lower()} {m.group(1)}"),
        (r"^Unit (\d+) Reflection Assignment$", lambda m: f"{reflect}, {unit.lower()} {m.group(1)}"),
        (r"^Unit (\d+) \| Reflection Assignment$", lambda m: f"{reflect}, {unit.lower()} {m.group(1)}"),
        (r"^Unit (\d+)$", lambda m: f"{unit} {m.group(1)}"),
        (r"^UNIT (\d+)$", lambda m: f"{unit} {m.group(1)}"),
        (r"^Supplemental Video\s*[:\-]\s*(.+)$", lambda m: _join(extra, _rest(lang, m.group(1)))),
        (r"^Video\s*[:\-]\s*(.+)$", lambda m: _join(video, _rest(lang, m.group(1)))),
        (r"^Article\s*[:\-]\s*(.+)$", lambda m: _join(article, _rest(lang, m.group(1)))),
        (r"^Podcast\s*[:\-]\s*(.+)$", lambda m: _join(podcast, _rest(lang, m.group(1)))),
        (r"^Blog\s*[:\-]\s*(.+)$", lambda m: _join(blog, _rest(lang, m.group(1)))),
        (r"^Assignment\s*[:\-]\s*(.+)$", lambda m: _join(task, _rest(lang, m.group(1)))),
        (r"^Chapter (\d+) - (.+)$", lambda m: f"{chapter} {m.group(1)} - {_rest(lang, m.group(2))}"),
        (r"^Unit (\d+) - (.+)$", lambda m: f"{unit} {m.group(1)} - {_rest(lang, m.group(2))}"),
        (r"^Unit (One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten|Eleven|Twelve|Thirteen) - (.+)$", lambda m: f"{unit} {_num(m.group(1))} - {_rest(lang, m.group(2))}"),
        (r"^Part (\d+) - (.+)$", lambda m: f"{part} {m.group(1)} - {_rest(lang, m.group(2))}"),
        (r"^Topic (\d+) (.+)$", lambda m: f"{topic} {m.group(1)} {_rest(lang, m.group(2))}"),
        (r"^Intro - (.+)$", lambda m: f"{intro} - {_rest(lang, m.group(1))}"),
        (r"^Conclusion - (.+)$", lambda m: f"{conclusion} - {_rest(lang, m.group(1))}"),
        (r"^Unit (One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten|Eleven|Twelve|Thirteen) \(Chapters ([^)]+)\)$", lambda m: f"{unit} {_num(m.group(1))} ({chapter} {m.group(2)})"),
    )
    for pattern, repl in patterns:
        match = re.match(pattern, text)
        if not match:
            continue
        if isinstance(repl, str):
            return repl
        rendered = repl(match)
        if rendered and "@@" not in rendered:
            return rendered
        return ""
    if lang in ("nv", "cro", "lkt"):
        from tribal import translate

        rendered = translate(lang, text)
        if rendered:
            return rendered
    return ""


def _rest(lang, text):
    text = text.strip().strip('"')
    found = _phrase(lang, text)
    if found:
        return found
    if lang in ("nv", "cro", "lkt"):
        from tribal import translate

        rendered = translate(lang, text)
        if rendered:
            return rendered
    # Keep a published proper-name tail only when the whole tail is a known name.
    return "@@"


def _join(label, rest):
    if not rest or rest == "@@":
        return "@@"
    return f"{label} - {rest}"


def catalog_packs():
    global DESCS
    if DESCS is None:
        DESCS = _desc_table()
    catalog = _load("minister_catalog.json")
    packs = {}
    for lang in _OTHER:
        desc = {}
        lines = {}
        for slug, row in catalog.items():
            text = (DESCS.get(slug) or {}).get(lang)
            if not text and lang in ("nv", "cro", "lkt"):
                from tribal import translate

                english = row.get("description") or ""
                if english:
                    text = translate(lang, english)
            if text:
                desc[slug] = text
            for lesson in row.get("lessons") or []:
                for source in [lesson["title"], *lesson["activities"]]:
                    if source in lines:
                        continue
                    rendered = translate_line(lang, source)
                    if rendered:
                        lines[source] = rendered
        if desc or lines:
            packs[lang] = {"desc": desc, "lines": lines}
    return packs


def missing(lang):
    """English outline strings with no translation for lang. Used by the check."""
    catalog = _load("minister_catalog.json")
    needed = set()
    for row in catalog.values():
        if row.get("description"):
            needed.add(("desc", row["description"]))
        for lesson in row.get("lessons") or []:
            needed.add(("line", lesson["title"]))
            for activity in lesson["activities"]:
                needed.add(("line", activity))
    gaps = []
    for kind, text in sorted(needed):
        table = DESCS if kind == "desc" else LINES
        # descriptions are keyed by slug, not by English text
        if kind == "line":
            if lang not in (LINES.get(text) or {}):
                gaps.append(text)
    if lang != "en":
        for slug, row in catalog.items():
            if row.get("description") and lang not in (DESCS.get(slug) or {}):
                gaps.append("DESC " + slug)
    return gaps


from tribal import translate as _tribal_translate

for _code in ("nv", "cro", "lkt"):
    FRAME[_code] = tuple(
        _tribal_translate(_code, word)
        for word in (
            "Unit",
            "Chapter",
            "Video",
            "Article",
            "Quiz",
            "Reflection",
            "Scripture reflection",
            "Test",
            "Final project",
            "Introduction",
            "Supplemental video",
            "Podcast",
            "Blog",
            "Assignment",
            "Topic",
            "Part",
            "Section",
            "Conclusion",
            "Course content",
            "Final assignment",
        )
    )
