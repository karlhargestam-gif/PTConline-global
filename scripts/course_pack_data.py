"""Title and apply-form lines for the 29 edition languages."""

from catalog_extra import CODES


def row(**kwargs):
    missing = [code for code in CODES if code not in kwargs]
    if missing:
        raise SystemExit("course pack data missing " + ", ".join(missing))
    extra = [code for code in kwargs if code not in CODES]
    if extra:
        raise SystemExit("course pack data unknown " + ", ".join(extra))
    return {code: kwargs[code] for code in CODES}


def R(fil, ceb, vi, id, fr, sw, am, ht, hi, bn, ne, ur, my, km, lo, th, zhHans, zhHant, ja, ko, ms, dz, ar, ru, ro, hu, mk, de, sv):
    return row(**{
        "fil": fil, "ceb": ceb, "vi": vi, "id": id, "fr": fr, "sw": sw, "am": am, "ht": ht,
        "hi": hi, "bn": bn, "ne": ne, "ur": ur, "my": my, "km": km, "lo": lo, "th": th,
        "zh-Hans": zhHans, "zh-Hant": zhHant, "ja": ja, "ko": ko, "ms": ms, "dz": dz,
        "ar": ar, "ru": ru, "ro": ro, "hu": hu, "mk": mk, "de": de, "sv": sv,
    })


TITLES = {}
APPLY = {}

TITLES["Introduction"] = R(
"Panimula","Pasiuna","Giới thiệu","Pengantar","Introduction","Utangulizi","መግቢያ","Entwodiksyon",
"परिचय","ভূমিকা","परिचय","تعارف","မိတ်ဆက်","សេចក្តីផ្តើម","ບົດນຳ","บทนำ",
"介绍","介紹","紹介","소개","Pengenalan","ངོ་སྤྲོད","مقدمة","Введение",
"Introducere","Bevezetés","Вовед","Einführung","Inledning")
TITLES["Welcome!"] = R(
"Maligayang pagdating!","Maayong pag-abot!","Chào mừng!","Selamat datang!","Bienvenue !","Karibu!","እንኳን ደህና መጡ!","Byenveni!",
"स्वागत है!","স্বাগতম!","स्वागत छ!","خوش آمدید!","ကြိုဆိုပါသည်!","សូមស្វាគមន៍!","ຍິນດີຕ້ອນຮັບ!","ยินดีต้อนรับ!",
"欢迎！","歡迎！","ようこそ！","환영합니다!","Selamat datang!","དགའ་བསུ་ཞུ།","أهلاً وسهلاً!","Добро пожаловать!",
"Bine ați venit!","Isten hozta!","Добре дојдовте!","Willkommen!","Välkommen!")
TITLES["Pioneer"] = R(
"Tagapanguna","Pioneer","Tiên phong","Pelopor","Pionnier","Paionia","አቅኚ","Pyonye",
"अग्रदूत","অগ্রদূত","अग्रगामी","پیشرو","ရှေ့ဆောင်","អ្នកត្រួសត្រាយ","ຜູ້ບຸກເບີກ","ผู้บุกเบิก",
"开拓","開拓","開拓","개척","Perintis","སྔོན་འགྲོ","رائد","Первопроходец",
"Pionier","Úttörő","Пионер","Pionier","Pionjär")
TITLES["Nehemiah"] = R(
"Nehemias","Nehemias","Nê-hê-mi","Nehemia","Néhémie","Nehemia","ነህምያ","Neyemi",
"नहेम्याह","নেহেমিয়া","नहेम्याह","نحمیاہ","နေဟမိ","នេហេមា","ເນເຮມີຢາ","เนหะมีย์",
"尼希米","尼希米","ネヘミヤ","느헤미야","Nehemia","ནེ་ཧེ་མི་ཡ","نحميا","Неемия",
"Neemia","Nehémiás","Неемија","Nehemia","Nehemja")
TITLES["Passport"] = R(
"Pasaporte","Pasaporte","Hộ chiếu","Paspor","Passeport","Pasipoti","ፓስፖርት","Paspò",
"पासपोर्ट","পাসপোর্ট","राहदानी","پاسپورٹ","နိုင်ငံကူးလက်မှတ်","លិខិតឆ្លងដែន","ໜັງສືຜ່ານແດນ","หนังสือเดินทาง",
"护照","護照","旅券","여권","Pasport","ལག་ཁྱེར","جواز سفر","Паспорт",
"Pașaport","Útlevél","Пасош","Reisepass","Pass")
TITLES["Visa"] = R(
"Visa","Visa","Thị thực","Visa","Visa","Viza","ቪዛ","Viza",
"वीज़ा","ভিসা","भिसा","ویزا","ဗီဇာ","ទិដ្ឋាការ","ວີຊາ","วีซ่า",
"签证","簽證","査証","비자","Visa","འཛུལ་ཁྱེར","تأشيرة","Виза",
"Viză","Vízum","Виза","Visum","Visum")
TITLES["Vaccinations"] = R(
"Mga bakuna","Mga bakuna","Tiêm chủng","Vaksinasi","Vaccinations","Chanjo","ክትባቶች","Vaksen",
"टीकाकरण","টিকা","खोप","ٹیکے","ကာကွယ်ဆေး","ការចាក់វ៉ាក់សាំង","ການສັກວັກຊີນ","การฉีดวัคซีน",
"疫苗接种","疫苗接種","予防接種","예방접종","Vaksinasi","འགོག་སྨན","التطعيمات","Прививки",
"Vaccinări","Oltások","Вакцини","Impfungen","Vaccinationer")

TITLES["A Responder"] = R(
"Ang tumutugon","Ang mitubag","Người đáp lại","Orang yang menanggapi","Celui qui répond","Anayejibu","ምላሽ ሰጪ","Moun ki reponn",
"उत्तर देने वाला","যে সাড়া দেয়","जवाफ दिने","جواب دینے والا","တုံ့ပြန်သူ","អ្នកឆ្លើយ","ຜູ້ຕອບ","ผู้ตอบสนอง",
"回应的人","回應的人","応答する者","응답하는 사람","Orang yang menjawab","ལན་འདེབས་མཁན","من يجيب","Откликающийся",
"Cel care răspunde","Aki válaszol","Оној што одговара","Der Antwortende","Den som svarar")
TITLES["Acts of the Holy Spirit"] = R(
"Mga Gawa ng Espiritu Santo","Mga Buhat sa Espiritu Santo","Công vụ của Đức Thánh Linh","Kisah Roh Kudus","Actes du Saint-Esprit","Matendo ya Roho Mtakatifu","የመንፈስ ቅዱስ ሥራ","Travay Lespri Sen an",
"पवित्र आत्मा के काम","পবিত্র আত্মার কাজ","पवित्र आत्माका काम","روح القدس کے اعمال","သန့်ရှင်းသောဝိညာဉ်တော်၏လုပ်ရပ်","កិច្ចការនៃព្រះវិញ្ញាណបរិសុទ្ធ","ກິດຈະກຳຂອງພຣະວິນຍານບໍລິສຸດ","กิจการของพระวิญญาณบริสุทธิ์",
"圣灵行传","聖靈行傳","聖霊の働き","성령의 사도행전","Kisah Roh Kudus","དམ་པའི་ཐུགས་ཉིད་ཀྱི་མཛད་པ","أعمال الروح القدس","Деяния Святого Духа",
"Faptele Duhului Sfânt","A Szentlélek cselekedetei","Дела на Светиот Дух","Taten des Heiligen Geistes","Den helige Andes gärningar")
TITLES["Are people groups the same as language groups?"] = R(
"Pareho ba ang mga pangkat ng tao at ang mga pangkat ng wika?","Pareho ba ang mga grupo sa tawo ug ang mga grupo sa pinulongan?","Các nhóm dân có phải là các nhóm ngôn ngữ không?","Apakah kelompok suku sama dengan kelompok bahasa?","Les groupes de peuples sont-ils les mêmes que les groupes de langues ?","Je, makundi ya watu ni sawa na makundi ya lugha?","የሕዝብ ቡድኖች ከቋንቋ ቡድኖች ጋር አንድ ናቸው?","Èske gwoup moun se menm ak gwoup lang?",
"क्या जनसमूह भाषा समूह के समान हैं?","জনগোষ্ঠী কি ভাষাগোষ্ঠীর সমান?","जनसमूह भाषा समूह जस्तै हुन्?","کیا لوگوں کے گروہ زبان کے گروہوں جیسے ہیں؟","လူမျိုးစုများသည် ဘာသာစကားအုပ်စုများနှင့် တူသလား။","ក្រុមប្រជាជនដូចគ្នានឹងក្រុមភាសាទេ?","ກຸ່ມຊົນເຜົ່າຄືກັນກັບກຸ່ມພາສາບໍ?","กลุ่มชนเหมือนกลุ่มภาษาหรือไม่",
"族群和语言群体是一回事吗？","族群和語言群體是一回事嗎？","民族集団は言語集団と同じですか。","종족 집단은 언어 집단과 같습니까?","Adakah kumpulan suku sama dengan kumpulan bahasa?","མི་ཚོགས་དང་སྐད་ཡིག་ཚོགས་གཅིག་པ་ཡིན་ནམ།","هل مجموعات الشعوب هي مجموعات اللغات؟","Народы и языковые группы — это одно и то же?",
"Grupurile de oameni sunt aceleași cu grupurile de limbi?","A népcsoportok ugyanazok, mint a nyelvcsoportok?","Дали народните групи се исти со јазичните групи?","Sind Volksgruppen dasselbe wie Sprachgruppen?","Är folkgrupper samma sak som språkgrupper?")
TITLES["Basis for Faith"] = R(
"Batayan ng pananampalataya","Sukaranan sa pagtuo","Nền tảng đức tin","Dasar iman","Fondement de la foi","Msingi wa imani","የእምነት መሠረት","Fondman lafwa",
"विश्वास की नींव","বিশ্বাসের ভিত","विश्वासको जग","ایمان کی بنیاد","ယုံကြည်ခြင်းအခြေ","គ្រឹះនៃជំនឿ","ພື້ນຖານຂອງຄວາມເຊື່ອ","รากฐานความเชื่อ",
"信心的根基","信心的根基","信仰の土台","믿음의 기초","Asas iman","དད་པའི་རྨང","أساس الإيمان","Основание веры",
"Temelia credinței","A hit alapja","Темел на верата","Grundlage des Glaubens","Trons grund")
TITLES["Church Circle Tool"] = R(
"Gamit na bilog ng iglesya","Himanan nga lingin sa iglesya","Công cụ vòng tròn hội thánh","Alat lingkaran gereja","Outil du cercle d'église","Zana ya duara la kanisa","የቤተ ክርስቲያን ክብ መሣሪያ","Zouti sèk legliz",
"कलीसिया वृत्त उपकरण","মণ্ডলী বৃত্তের সরঞ্জাম","मण्डली वृत्त औजार","کلیسیا کے دائرے کا آلہ","အသင်းတော်စက်ဝိုင်းကိရိယာ","ឧបករណ៍រង្វង់ព្រះវិហារ","ເຄື່ອງມືວົງກົມຄຣິສຕະຈັກ","เครื่องมือวงกลมคริสตจักร",
"教会圈工具","教會圈工具","教会サークルの道具","교회 원 도구","Alat bulatan gereja","ཆོས་ཚོགས་སྒོར་ཐིག་ལག་ཆ","أداة دائرة الكنيسة","Инструмент церковного круга",
"Instrumentul cercului bisericii","Gyülekezeti kör eszköz","Алатка за црковен круг","Werkzeug des Gemeindekreises","Verktyg för församlingscirkeln")
TITLES["Cultural Intelligence"] = R(
"Katalinuhan sa kultura","Kaalam sa kultura","Hiểu biết văn hóa","Kecerdasan budaya","Intelligence culturelle","Akili ya kitamaduni","የባህል ማስተዋል","Entèlijans kiltirèl",
"सांस्कृतिक समझ","সাংস্কৃতিক বোধ","सांस्कृतिक बुझाइ","ثقافتی سمجھ","ယဉ်ကျေးမှုနားလည်မှု","បញ្ញាវប្បធម៌","ຄວາມເຂົ້າໃຈວັດທະນະທຳ","ความเข้าใจวัฒนธรรม",
"文化智力","文化智力","文化の理解","문화 이해","Kecerdasan budaya","རིག་གནས་ཤེས་རིག","الذكاء الثقافي","Культурный интеллект",
"Inteligență culturală","Kulturális intelligencia","Културна интелигенција","Kulturelle Intelligenz","Kulturell intelligens")
TITLES["Cultural Training"] = R(
"Pagsasanay sa kultura","Pagbansay sa kultura","Đào tạo văn hóa","Pelatihan budaya","Formation culturelle","Mafunzo ya kitamaduni","የባህል ሥልጠና","Fòmasyon kiltirèl",
"सांस्कृतिक प्रशिक्षण","সাংস্কৃতিক প্রশিক্ষণ","सांस्कृतिक तालिम","ثقافتی تربیت","ယဉ်ကျေးမှုလေ့ကျင့်မှု","ការបណ្តុះបណ្តាលវប្បធម៌","ການຝຶກວັດທະນະທຳ","การฝึกวัฒนธรรม",
"文化培训","文化培訓","文化の訓練","문화 훈련","Latihan budaya","རིག་གནས་སྦྱོང་བརྡར","تدريب ثقافي","Культурная подготовка",
"Pregătire culturală","Kulturális képzés","Културна обука","Kulturelles Training","Kulturträning")

TITLES["Example: Christianity"] = R(
"Halimbawa: Kristiyanismo","Pananglitan: Kristiyanismo","Ví dụ: Cơ Đốc giáo","Contoh: Kekristenan","Exemple : le christianisme","Mfano: Ukristo","ምሳሌ፦ ክርስትና","Egzanp: Krisyanis",
"उदाहरण: मसीही विश्वास","উদাহরণ: খ্রিষ্টবিশ্বাস","उदाहरण: ख्रीष्टिय विश्वास","مثال: مسیحی ایمان","ဥပမာ: ခရစ်ယာန်ယုံကြည်ခြင်း","ឧទាហរណ៍៖ គ្រិស្តសាសនា","ຕົວຢ່າງ: ຄຣິສຕະຈັກ","ตัวอย่าง: ความเชื่อคริสเตียน",
"例子：基督教","例子：基督教","例：キリスト教","예: 기독교","Contoh: Kekristenan","དཔེ། ཡེ་ཤུའི་ཆོས","مثال: المسيحية","Пример: христианство",
"Exemplu: creștinismul","Példa: a kereszténység","Пример: христијанството","Beispiel: das Christentum","Exempel: kristen tro")
TITLES["Firm Foundations"] = R(
"Matibay na pundasyon","Lig-on nga pundasyon","Nền vững","Fondasi yang teguh","Fondations fermes","Misingi imara","ጽኑ መሠረት","Fondasyon fèm",
"दृढ़ नींव","দৃঢ় ভিত","दृढ जग","مضبوط بنیاد","ခိုင်မာသောအခြေ","គ្រឹះរឹងមាំ","ພື້ນຖານໝັ້ນ","รากฐานมั่นคง",
"坚固的根基","堅固的根基","堅い土台","견고한 기초","Asas yang teguh","རྨང་བརྟན་པོ","أساسات ثابتة","Твёрдое основание",
"Temelii tari","Szilárd alap","Цврст темел","Festes Fundament","Fast grund")
TITLES["First Aid Training"] = R(
"Pagsasanay sa pangunang lunas","Pagbansay sa first aid","Đào tạo sơ cứu","Pelatihan pertolongan pertama","Formation aux premiers secours","Mafunzo ya huduma ya kwanza","የመጀመሪያ እርዳታ ሥልጠና","Fòmasyon premye swen",
"प्राथमिक चिकित्सा प्रशिक्षण","প্রাথমিক চিকিৎসা প্রশিক্ষণ","प्राथमिक उपचार तालिम","ابتدائی طبی امداد کی تربیت","ရှေးဦးသူနာပြုလေ့ကျင့်မှု","ការបណ្តុះបណ្តាលសង្គ្រោះបឋម","ການຝຶກການປະຖົມພະຍາບານ","การฝึกปฐมพยาบาล",
"急救培训","急救培訓","応急手当の訓練","응급처치 훈련","Latihan pertolongan cemas","ཐོག་མའི་རོགས","تدريب الإسعاف الأولي","Обучение первой помощи",
"Pregătire de prim ajutor","Elsősegély-képzés","Обука за прва помош","Erste-Hilfe-Training","Första hjälpen-träning")
TITLES["Follow Me: The Call"] = R(
"Sumunod ka sa akin: ang tawag","Sumunod kanako: ang tawag","Hãy theo ta: lời gọi","Ikutlah Aku: panggilan","Suis-moi : l'appel","Nifuate: wito","ተከተሉኝ፦ ጥሪው","Swiv mwen: apèl la",
"मेरे पीछे आओ: बुलाहट","আমার অনুসরণ করো: আহ্বান","मलाई पछ्याऊ: बोलावट","میرے پیچھے آؤ: بلاہٹ","ငါ့နောက်လိုက်: ခေါ်သံ","តាមខ្ញុំ៖ ការហៅ","ຕາມເຮົາ: ການເອີ້ນ","ตามเรามา: การทรงเรียก",
"来跟从我：呼召","來跟從我：呼召","わたしに従ってきなさい：召命","나를 따르라: 부르심","Ikutlah Aku: panggilan","ངའི་རྗེས་སུ་ཤོག འབོད་སྐུལ","اتبعني: الدعوة","Следуй за Мною: призвание",
"Urmează-mă: chemarea","Kövess engem: az elhívás","Следи ме: повик","Folge mir: der Ruf","Följ mig: kallelsen")
TITLES["Glossary of terms"] = R(
"Talaan ng mga salita","Lista sa mga pulong","Bảng thuật ngữ","Daftar istilah","Glossaire","Kamusi ya maneno","የቃላት ዝርዝር","Lis mo kle",
"शब्द सूची","শব্দতালিকা","शब्दसूची","اصطلاحات کی فہرست","ဝေါဟာရစာရင်း","បញ្ជីពាក្យ","ບັນຊີຄຳສັບ","รายการคำ",
"术语表","術語表","用語集","용어집","Glosari","ཐ་སྙད་ཐོ","مسرد المصطلحات","Словарь терминов",
"Glosar","Szójegyzék","Поимник","Glossar","Ordlista")
TITLES["God's Provision"] = R(
"Ang paglalaan ng Diyos","Ang paghatag sa Dios","Sự chu cấp của Đức Chúa Trời","Penyediaan Allah","La provision de Dieu","Maandalizi ya Mungu","የእግዚአብሔር አቅርቦት","Pwovizyon Bondye",
"परमेश्वर की आपूर्ति","ঈশ্বরের যোগান","परमेश्वरको आपूर्ति","خدا کی فراہمی","ဘုရားသခင်၏ထောက်ပံ့မှု","ការផ្គត់ផ្គង់របស់ព្រះ","ການຈັດໃຫ້ຂອງພຣະເຈົ້າ","การจัดเตรียมของพระเจ้า",
"上帝的供应","上帝的供應","神の備え","하나님의 공급","Penyediaan Allah","དཀོན་མཆོག་གི་སྦྱོར་བ","إعالة الله","Божье обеспечение",
"Purtarea de grijă a lui Dumnezeu","Isten gondviselése","Божјето снабдување","Gottes Versorgung","Guds försörjning")
TITLES["Great World Religions"] = R(
"Mga malalaking relihiyon ng mundo","Mga dagkong relihiyon sa kalibutan","Các tôn giáo lớn của thế giới","Agama-agama besar dunia","Les grandes religions du monde","Dini kubwa za dunia","የዓለም ታላላቅ ሃይማኖቶች","Gwo relijyon nan mond lan",
"संसार के बड़े धर्म","বিশ্বের বড় ধর্ম","संसारका ठूला धर्म","دنیا کے بڑے مذہب","ကမ္ဘာ့ကြီးမားသောဘာသာများ","សាសនាធំៗនៃពិភពលោក","ສາສະໜາໃຫຍ່ຂອງໂລກ","ศาสนาใหญ่ของโลก",
"世界主要宗教","世界主要宗教","世界の大きな宗教","세계의 큰 종교","Agama besar dunia","འཛམ་གླིང་གི་ཆོས་ཆེན","أديان العالم الكبرى","Великие религии мира",
"Marile religii ale lumii","A világ nagy vallásai","Големите религии на светот","Die großen Weltreligionen","Världens stora religioner")
TITLES["Great World Religions Project"] = R(
"Proyekto sa mga malalaking relihiyon ng mundo","Proyekto sa mga dagkong relihiyon sa kalibutan","Dự án các tôn giáo lớn của thế giới","Proyek agama-agama besar dunia","Projet sur les grandes religions du monde","Mradi wa dini kubwa za dunia","የዓለም ታላላቅ ሃይማኖቶች ፕሮጀክት","Pwojè gwo relijyon nan mond lan",
"संसार के बड़े धर्मों की परियोजना","বিশ্বের বড় ধর্মের প্রকল্প","संसारका ठूला धर्मको आयोजना","دنیا کے بڑے مذہبوں کا منصوبہ","ကမ္ဘာ့ကြီးမားသောဘာသာများ စီမံကိန်း","គម្រោងសាសនាធំៗនៃពិភពលោក","ໂຄງການສາສະໜາໃຫຍ່ຂອງໂລກ","โครงงานศาสนาใหญ่ของโลก",
"世界主要宗教课题","世界主要宗教課題","世界の大きな宗教の課題","세계 큰 종교 과제","Projek agama besar dunia","འཛམ་གླིང་གི་ཆོས་ཆེན་གྱི་ལས་གཞི","مشروع أديان العالم الكبرى","Проект о великих религиях мира",
"Proiectul marilor religii ale lumii","A világ nagy vallásainak feladata","Проект за големите религии на светот","Projekt zu den großen Weltreligionen","Projekt om världens stora religioner")

TITLES["Humility in Leadership - Marie Vanderwal"] = R(
"Kapakumbabaan sa pamumuno - Marie Vanderwal","Pagpaubos sa pagpangulo - Marie Vanderwal","Khiêm nhường trong lãnh đạo - Marie Vanderwal","Kerendahan hati dalam kepemimpinan - Marie Vanderwal","L'humilité dans la direction - Marie Vanderwal","Unyenyekevu katika uongozi - Marie Vanderwal","ትሕትና በአመራር - Marie Vanderwal","Imilite nan lidèchip - Marie Vanderwal",
"अगुवाई में दीनता - Marie Vanderwal","নেতৃত্বে নম্রতা - Marie Vanderwal","अगुवाइमा नम्रता - Marie Vanderwal","قیادت میں عاجزی - Marie Vanderwal","ခေါင်းဆောင်မှုတွင် နှိမ့်ချမှု - Marie Vanderwal","ភាពរាបទាបក្នុងការដឹកនាំ - Marie Vanderwal","ຄວາມຖ່ອມຕົວໃນການນຳ - Marie Vanderwal","ความถ่อมใจในการนำ - Marie Vanderwal",
"领导中的谦卑 - Marie Vanderwal","領導中的謙卑 - Marie Vanderwal","指導における謙遜 - Marie Vanderwal","인도에서의 겸손 - Marie Vanderwal","Kerendahan hati dalam kepimpinan - Marie Vanderwal","འགོ་ཁྲིད་ནང་ཁེངས་སྐྱུང - Marie Vanderwal","التواضع في القيادة - Marie Vanderwal","Смирение в руководстве - Marie Vanderwal",
"Smerenie în conducere - Marie Vanderwal","Alázat a vezetésben - Marie Vanderwal","Смирение во водството - Marie Vanderwal","Demut in der Leitung - Marie Vanderwal","Ödmjukhet i ledarskap - Marie Vanderwal")
TITLES["Josefsson, Understanding Unreached"] = R(
"Josefsson, Pag-unawa sa hindi pa naaabot","Josefsson, Pagsabot sa wala pa maabot","Josefsson, Hiểu về những dân chưa được tiếp cận","Josefsson, Memahami yang belum terjangkau","Josefsson, Comprendre les peuples non atteints","Josefsson, Kuelewa wasiofikiwa","Josefsson, ያልተደረሰባቸውን መረዳት","Josefsson, Konprann moun yo poko rive jwenn",
"Josefsson, अनपहुँचे लोगों को समझना","Josefsson, অনাগতদের বোঝা","Josefsson, नपुगेकाहरूलाई बुझ्ने","Josefsson, نہ پہنچے ہوئے لوگوں کو سمجھنا","Josefsson, မရောက်ရသေးသူများကို နားလည်ခြင်း","Josefsson, ការយល់ពីអ្នកមិនទាន់បានទៅដល់","Josefsson, ເຂົ້າໃຈຜູ້ທີ່ຍັງບໍ່ທັນໄປເຖິງ","Josefsson, เข้าใจผู้ที่ยังไม่ถูกเข้าถึง",
"Josefsson，认识未得之民","Josefsson，認識未得之民","Josefsson、未到達の人々を理解する","Josefsson, 미전도 종족 이해하기","Josefsson, Memahami yang belum dijangkau","Josefsson, མ་འབྱོར་བ་རྣམས་ཤེས་པ","Josefsson، فهم غير الموصولين","Josefsson, Понимание недостигнутых",
"Josefsson, Înțelegerea celor neatinși","Josefsson, Az el nem értek megértése","Josefsson, Разбирање на недостигнатите","Josefsson, Die Unerreichten verstehen","Josefsson, Att förstå de onådda")
TITLES["Leadership Development"] = R(
"Paglinang ng pamumuno","Paglambo sa pagpangulo","Phát triển lãnh đạo","Pengembangan kepemimpinan","Développement du leadership","Maendeleo ya uongozi","የአመራር እድገት","Devlopman lidèchip",
"अगुवाई का विकास","নেতৃত্বের বিকাশ","अगुवाइको विकास","قیادت کی نشوونما","ခေါင်းဆောင်မှုဖွံ့ဖြိုးရေး","ការអភិវឌ្ឍការដឹកនាំ","ການພັດທະນາການນຳ","การพัฒนาภาวะผู้นำ",
"领袖培养","領袖培養","指導者の育成","지도력 개발","Pembangunan kepimpinan","འགོ་ཁྲིད་ཀྱི་འཕེལ་བ","تنمية القيادة","Развитие лидерства",
"Dezvoltarea conducerii","Vezetésfejlesztés","Развој на водството","Entwicklung von Leitung","Ledarutveckling")
TITLES["Leading A School"] = R(
"Pamumuno sa isang paaralan","Pagpangulo sa usa ka eskwelahan","Dẫn một trường","Memimpin sebuah sekolah","Diriger une école","Kuongoza shule","ትምህርት ቤት መምራት","Dirije yon lekòl",
"एक स्कूल की अगुवाई","একটি স্কুল পরিচালনা","एउटा स्कूलको अगुवाइ","ایک اسکول کی قیادت","ကျောင်းတစ်ကျောင်းကို ဦးဆောင်ခြင်း","ដឹកនាំសាលារៀនមួយ","ນຳໂຮງຮຽນໜຶ່ງ","การนำโรงเรียน",
"带领一所学校","帶領一所學校","学校を導く","학교를 인도하기","Memimpin sebuah sekolah","སློབ་གྲྭ་ཞིག་འགོ་འདྲེན","قيادة مدرسة","Руководство школой",
"Conducerea unei școli","Egy iskola vezetése","Водење училиште","Eine Schule leiten","Att leda en skola")
TITLES["Leading Those Around You - Eman Hernandez"] = R(
"Pamumuno sa mga nasa paligid mo - Eman Hernandez","Pagpangulo sa mga anaa sa imong palibot - Eman Hernandez","Dẫn những người quanh bạn - Eman Hernandez","Memimpin orang di sekitarmu - Eman Hernandez","Conduire ceux qui sont autour de toi - Eman Hernandez","Kuongoza waliokuzunguka - Eman Hernandez","በዙሪያህ ያሉትን መምራት - Eman Hernandez","Dirije moun ki ozalantou ou - Eman Hernandez",
"अपने आसपास के लोगों की अगुवाई - Eman Hernandez","তোমার চারপাশের লোকদের নেতৃত্ব - Eman Hernandez","वरिपरिका मानिसको अगुवाइ - Eman Hernandez","اپنے اردگرد کے لوگوں کی قیادت - Eman Hernandez","သင့်ပတ်ဝန်းကျင်ရှိသူများကို ဦးဆောင်ခြင်း - Eman Hernandez","ដឹកនាំអ្នកនៅជុំវិញអ្នក - Eman Hernandez","ນຳຄົນອ້ອມຂ້າງເຈົ້າ - Eman Hernandez","การนำคนรอบตัว - Eman Hernandez",
"带领你身边的人 - Eman Hernandez","帶領你身邊的人 - Eman Hernandez","周囲の人を導く - Eman Hernandez","주변 사람을 인도하기 - Eman Hernandez","Memimpin orang di sekeliling anda - Eman Hernandez","ཁྱེད་ཀྱི་མཐའ་འཁོར་གྱི་མི་འགོ་འདྲེན - Eman Hernandez","قيادة من حولك - Eman Hernandez","Вести тех, кто рядом - Eman Hernandez",
"Conducerea celor din jurul tău - Eman Hernandez","A körülötted lévők vezetése - Eman Hernandez","Водење на оние околу тебе - Eman Hernandez","Die Menschen um dich leiten - Eman Hernandez","Att leda dem som finns runt dig - Eman Hernandez")
TITLES["Leading Yourself and Others - Mikael Boman"] = R(
"Pamumuno sa sarili at sa iba - Mikael Boman","Pagpangulo sa kaugalingon ug sa uban - Mikael Boman","Dẫn chính mình và người khác - Mikael Boman","Memimpin diri sendiri dan orang lain - Mikael Boman","Se conduire soi-même et conduire les autres - Mikael Boman","Kujiongoza na kuongoza wengine - Mikael Boman","ራስንና ሌሎችን መምራት - Mikael Boman","Dirije tèt ou ak lòt moun - Mikael Boman",
"अपनी और दूसरों की अगुवाई - Mikael Boman","নিজেকে ও অন্যদের নেতৃত্ব - Mikael Boman","आफू र अरूको अगुवाइ - Mikael Boman","اپنی اور دوسروں کی قیادت - Mikael Boman","ကိုယ့်ကိုယ်ကိုနှင့် အခြားသူများကို ဦးဆောင်ခြင်း - Mikael Boman","ដឹកនាំខ្លួនឯងនិងអ្នកដទៃ - Mikael Boman","ນຳຕົນເອງແລະຄົນອື່ນ - Mikael Boman","การนำตนเองและผู้อื่น - Mikael Boman",
"带领自己与他人 - Mikael Boman","帶領自己與他人 - Mikael Boman","自分と他者を導く - Mikael Boman","자신과 다른 사람을 인도하기 - Mikael Boman","Memimpin diri dan orang lain - Mikael Boman","རང་དང་གཞན་འགོ་འདྲེན - Mikael Boman","قيادة نفسك والآخرين - Mikael Boman","Вести себя и других - Mikael Boman",
"Să te conduci pe tine și pe alții - Mikael Boman","Magad és másokat vezetni - Mikael Boman","Водење на себеси и на другите - Mikael Boman","Dich selbst und andere leiten - Mikael Boman","Att leda dig själv och andra - Mikael Boman")
TITLES["Leading and Loving Like Jesus - Tamara Gutel"] = R(
"Pamumuno at pag-ibig na gaya ni Jesus - Tamara Gutel","Pagpangulo ug paghigugma sama kang Jesus - Tamara Gutel","Dẫn dắt và yêu như Chúa Jêsus - Tamara Gutel","Memimpin dan mengasihi seperti Yesus - Tamara Gutel","Conduire et aimer comme Jésus - Tamara Gutel","Kuongoza na kupenda kama Yesu - Tamara Gutel","እንደ ኢየሱስ መምራትና መውደድ - Tamara Gutel","Dirije ak renmen tankou Jezi - Tamara Gutel",
"यीशु की तरह अगुवाई और प्रेम - Tamara Gutel","যীশুর মতো নেতৃত্ব ও ভালোবাসা - Tamara Gutel","येशूजस्तै अगुवाइ र प्रेम - Tamara Gutel","یسوع کی مانند قیادت اور محبت - Tamara Gutel","ယေရှုကဲ့သို့ ဦးဆောင်ခြင်းနှင့် ချစ်ခြင်း - Tamara Gutel","ដឹកនាំនិងស្រឡាញ់ដូចព្រះយេស៊ូ - Tamara Gutel","ນຳແລະຮັກຄືພຣະເຢຊູ - Tamara Gutel","การนำและรักอย่างพระเยซู - Tamara Gutel",
"像耶稣那样带领与爱 - Tamara Gutel","像耶穌那樣帶領與愛 - Tamara Gutel","イエスのように導き、愛する - Tamara Gutel","예수처럼 인도하고 사랑하기 - Tamara Gutel","Memimpin dan mengasihi seperti Yesus - Tamara Gutel","ཡེ་ཤུ་ལྟར་འགོ་འདྲེན་དང་བྱམས་པ - Tamara Gutel","القيادة والمحبة مثل يسوع - Tamara Gutel","Вести и любить, как Иисус - Tamara Gutel",
"A conduce și a iubi ca Isus - Tamara Gutel","Vezetni és szeretni, mint Jézus - Tamara Gutel","Водење и љубов како Исус - Tamara Gutel","Leiten und lieben wie Jesus - Tamara Gutel","Att leda och älska som Jesus - Tamara Gutel")

TITLES["Least Reached Peoples (Lausanne Movement)"] = R(
"Mga taong hindi gaanong naaabot (Lausanne Movement)","Mga tawo nga dili kaayo naabot (Lausanne Movement)","Những dân ít được tiếp cận (Lausanne Movement)","Suku yang paling sedikit dijangkau (Lausanne Movement)","Peuples les moins atteints (Lausanne Movement)","Watu waliofikiwa kidogo (Lausanne Movement)","በጣም ያልተደረሰባቸው ሕዝቦች (Lausanne Movement)","Moun yo mwens rive jwenn (Lausanne Movement)",
"सबसे कम पहुँचे जनसमूह (Lausanne Movement)","সবচেয়ে কম পৌঁছানো জনগোষ্ঠী (Lausanne Movement)","सबैभन्दा कम पुगेका जनसमूह (Lausanne Movement)","سب سے کم پہنچے ہوئے لوگ (Lausanne Movement)","အနည်းဆုံးရောက်ရှိသောလူမျိုးများ (Lausanne Movement)","ប្រជាជនដែលទៅដល់តិចបំផុត (Lausanne Movement)","ຊົນເຜົ່າທີ່ໄປເຖິງໜ້ອຍທີ່ສຸດ (Lausanne Movement)","ผู้คนที่ถูกเข้าถึงน้อยที่สุด (Lausanne Movement)",
"最少接触的族群 (Lausanne Movement)","最少接觸的族群 (Lausanne Movement)","最も届いていない民 (Lausanne Movement)","가장 적게 닿은 종족 (Lausanne Movement)","Suku yang paling kurang dijangkau (Lausanne Movement)","ཐུག་ཉུང་ཤོས་ཀྱི་མི (Lausanne Movement)","الشعوب الأقل وصولاً (Lausanne Movement)","Наименее достигнутые народы (Lausanne Movement)",
"Popoarele cel mai puțin atinse (Lausanne Movement)","A legkevésbé elért népek (Lausanne Movement)","Најмалку достигнатите народи (Lausanne Movement)","Die am wenigsten erreichten Völker (Lausanne Movement)","De minst nådda folken (Lausanne Movement)")
TITLES["The Whole World and the Unreached (Lausanne Movement)"] = R(
"Ang buong mundo at ang hindi pa naaabot (Lausanne Movement)","Ang tibuok kalibutan ug ang wala pa maabot (Lausanne Movement)","Cả thế giới và những dân chưa được tiếp cận (Lausanne Movement)","Seluruh dunia dan yang belum terjangkau (Lausanne Movement)","Le monde entier et les non-atteints (Lausanne Movement)","Dunia nzima na wasiofikiwa (Lausanne Movement)","መላው ዓለምና ያልተደረሰባቸው (Lausanne Movement)","Tout mond lan ak moun yo poko rive jwenn (Lausanne Movement)",
"सारा संसार और अनपहुँचे लोग (Lausanne Movement)","সমগ্র বিশ্ব ও অনাগতরা (Lausanne Movement)","सारा संसार र नपुगेकाहरू (Lausanne Movement)","ساری دنیا اور نہ پہنچے ہوئے (Lausanne Movement)","ကမ္ဘာတစ်ခုလုံးနှင့် မရောက်ရသေးသူများ (Lausanne Movement)","ពិភពលោកទាំងមូល និងអ្នកមិនទាន់បានទៅដល់ (Lausanne Movement)","ໂລກທັງໝົດ ແລະ ຜູ້ທີ່ຍັງບໍ່ທັນໄປເຖິງ (Lausanne Movement)","ทั้งโลกและผู้ที่ยังไม่ถูกเข้าถึง (Lausanne Movement)",
"全世界与未得之民 (Lausanne Movement)","全世界與未得之民 (Lausanne Movement)","全世界と未到達の人々 (Lausanne Movement)","온 세상과 미전도 종족 (Lausanne Movement)","Seluruh dunia dan yang belum dijangkau (Lausanne Movement)","འཛམ་གླིང་ཧྲིལ་པོ་དང་མ་འབྱོར་བ (Lausanne Movement)","العالم كله وغير الموصولين (Lausanne Movement)","Весь мир и недостигнутые (Lausanne Movement)",
"Lumea întreagă și cei neatinși (Lausanne Movement)","Az egész világ és az el nem értek (Lausanne Movement)","Целиот свет и недостигнатите (Lausanne Movement)","Die ganze Welt und die Unerreichten (Lausanne Movement)","Hela världen och de onådda (Lausanne Movement)")
TITLES["MOE Gospel Stories"] = R(
"Mga kuwento ng ebanghelyo ng Mission One Eleven","Mga sugilanon sa ebanghelyo sa Mission One Eleven","Các câu chuyện Phúc Âm của Mission One Eleven","Kisah Injil Mission One Eleven","Récits de l'Évangile de Mission One Eleven","Hadithi za injili za Mission One Eleven","የ Mission One Eleven ወንጌል ታሪኮች","Istwa levanjil Mission One Eleven",
"Mission One Eleven की सुसमाचार कथाएँ","Mission One Eleven-এর সুসমাচারের গল্প","Mission One Eleven का सुसमाचार कथा","Mission One Eleven کی خوشخبری کی کہانیاں","Mission One Eleven ဧဝံဂေလိပုံပြင်များ","រឿងដំណឹងល្អរបស់ Mission One Eleven","ເລື່ອງພຣະກິດຕິຄຸນ Mission One Eleven","เรื่องข่าวประเสริฐของ Mission One Eleven",
"Mission One Eleven 福音故事","Mission One Eleven 福音故事","Mission One Eleven の福音物語","Mission One Eleven 복음 이야기","Kisah Injil Mission One Eleven","Mission One Eleven གྱི་འཕྲིན་བཟང་གཏམ་རྒྱུད","قصص الإنجيل لـ Mission One Eleven","Евангельские истории Mission One Eleven",
"Povestirile Evangheliei Mission One Eleven","A Mission One Eleven evangéliumi történetei","Евангелски приказни на Mission One Eleven","Evangeliumsgeschichten von Mission One Eleven","Evangelieberättelser från Mission One Eleven")
TITLES["Mission One Eleven overseas practicum syllabus"] = R(
"Syllabus ng overseas practicum ng Mission One Eleven","Syllabus sa overseas practicum sa Mission One Eleven","Đề cương thực tập hải ngoại của Mission One Eleven","Silabus praktikum luar negeri Mission One Eleven","Syllabus du stage à l'étranger de Mission One Eleven","Muhtasari wa mafunzo ya ng'ambo ya Mission One Eleven","የ Mission One Eleven የውጭ ሀገር ልምምድ ሥርዓተ ትምህርት","Pwogram pratik aletranje Mission One Eleven",
"Mission One Eleven विदेश अभ्यास पाठ्यक्रम","Mission One Eleven বিদেশি প্র্যাকটিকাম পাঠ্যক্রম","Mission One Eleven विदेश अभ्यास पाठ्यक्रम","Mission One Eleven بیرون ملک پریکٹیکم نصاب","Mission One Eleven နိုင်ငံရပ်ခြားလေ့ကျင့်မှု သင်ရိုး","កម្មវិធីអនុវត្តក្រៅប្រទេស Mission One Eleven","ຫຼັກສູດຝຶກຕ່າງປະເທດ Mission One Eleven","หลักสูตรฝึกภาคสนามต่างประเทศของ Mission One Eleven",
"Mission One Eleven 海外实习大纲","Mission One Eleven 海外實習大綱","Mission One Eleven 海外実習シラバス","Mission One Eleven 해외 실습 강의계획","Sukatan praktikum luar negara Mission One Eleven","Mission One Eleven ཕྱི་རྒྱལ་ལག་ལེན་སློབ་ཚན","منهج التدريب الخارجي لـ Mission One Eleven","Программа зарубежной практики Mission One Eleven",
"Programa practicii în străinătate Mission One Eleven","A Mission One Eleven külföldi gyakorlati terve","Програма за пракса во странство на Mission One Eleven","Lehrplan des Auslandspraktikums von Mission One Eleven","Kursplan för Mission One Elevens utlandspraktik")
TITLES["Missionary Practicality"] = R(
"Praktikal na misyonero","Praktikal nga misyonero","Tính thực tế của nhà truyền giáo","Kepraktisan misionaris","Le sens pratique du missionnaire","Utendaji wa wamisionari","የሚስዮናዊ ተግባራዊነት","Pratik misyonè","मिशनरी व्यावहारिकता","মিশনারির বাস্তবতা","मिसनरी व्यावहारिकता","مشنری عملی پن","သာသနာပြုလက်တွေ့","ភាពជាក់ស្តែងនៃអ្នកផ្សាយ","ຄວາມເປັນຈິງຂອງຜູ້ປະກາດ","ความเป็นจริงของมิชชันนารี",
"宣教士的实际","宣教士的實際","宣教師の実際","선교사의 실제","Kepraktisan mubaligh","འཕྲིན་བསྒྲགས་པའི་ལག་ལེན","واقعية المرسل","Практичность миссионера",
"Practicitatea misionarului","Misszionáriusi gyakorlatiasság","Практичност на мисионерот","Praktisches für Missionare","Missionärens praktiska sida")
TITLES["Missionary Report"] = R(
"Ulat ng misyonero","Report sa misyonero","Báo cáo của nhà truyền giáo","Laporan misionaris","Rapport du missionnaire","Ripoti ya mmisionari","የሚስዮናዊ ሪፖርት","Rapò misyonè",
"मिशनरी रिपोर्ट","মিশনারি প্রতিবেদন","मिसनरी प्रतिवेदन","مشنری رپورٹ","သာသနာပြုအစီရင်ခံစာ","របាយការណ៍អ្នកផ្សាយ","ບົດລາຍງານຜູ້ປະກາດ","รายงานมิชชันนารี",
"宣教士报告","宣教士報告","宣教師の報告","선교사 보고","Laporan mubaligh","འཕྲིན་བསྒྲགས་པའི་སྙན་ཞུ","تقرير المرسل","Отчёт миссионера",
"Raport misionar","Misszionáriusi jelentés","Извештај на мисионерот","Missionsbericht","Missionsrapport")

TITLES["Personality Tests"] = R(
"Mga pagsusuri ng pagkatao","Mga pagsusi sa personalidad","Bài đánh giá tính cách","Tes kepribadian","Tests de personnalité","Mitihani ya utu","የባሕርይ ፈተናዎች","Tès pèsonalite",
"व्यक्तित्व परीक्षण","ব্যক্তিত্ব পরীক্ষা","व्यक्तित्व परीक्षा","شخصیت کے امتحان","ကိုယ်ရည်ကိုယ်သွေးစမ်းသပ်မှု","តេស្តបុគ្គលិកលក្ខណៈ","ການທົດສອບບຸກຄະລິກ","แบบทดสอบบุคลิกภาพ",
"性格测验","性格測驗","性格検査","성격 검사","Ujian personaliti","གཤིས་རྒྱུད་ཚོད་ལྟ","اختبارات الشخصية","Тесты личности",
"Teste de personalitate","Személyiségtesztek","Тестови на личноста","Persönlichkeitstests","Personlighetstest")
TITLES["Policies and Procedures"] = R(
"Mga patakaran at pamamaraan","Mga palisiya ug pamaagi","Chính sách và thủ tục","Kebijakan dan prosedur","Politiques et procédures","Sera na taratibu","ፖሊሲዎችና ሂደቶች","Règleman ak pwosedi",
"नीतियाँ और प्रक्रियाएँ","নীতি ও পদ্ধতি","नीति र प्रक्रिया","پالیسیاں اور طریقے","မူဝါဒနှင့်လုပ်ထုံးလုပ်နည်း","គោលនយោបាយនិងនីតិវិធី","ນະໂຍບາຍແລະຂັ້ນຕອນ","นโยบายและขั้นตอน",
"政策与程序","政策與程序","方針と手順","정책과 절차","Dasar dan tatacara","སྲིད་ཇུས་དང་བྱ་རིམ","السياسات والإجراءات","Правила и процедуры",
"Politici și proceduri","Szabályzat és eljárások","Политики и постапки","Richtlinien und Verfahren","Policyer och rutiner")
TITLES["Pre-Overseas Trip"] = R(
"Bago ang biyahe sa ibang bansa","Sa dili pa ang biyahe sa laing nasud","Trước chuyến đi nước ngoài","Sebelum perjalanan ke luar negeri","Avant le voyage à l'étranger","Kabla ya safari ya ng'ambo","ከውጭ ሀገር ጉዞ በፊት","Anvan vwayaj aletranje a",
"विदेश यात्रा से पहले","বিদেশ যাত্রার আগে","विदेश यात्राअघि","بیرون ملک سفر سے پہلے","နိုင်ငံရပ်ခြားခရီးမတိုင်မီ","មុនដំណើរក្រៅប្រទេស","ກ່ອນການເດີນທາງຕ່າງປະເທດ","ก่อนเดินทางต่างประเทศ",
"出国前","出國前","海外渡航の前","해외 여행 전","Sebelum perjalanan luar negara","ཕྱི་རྒྱལ་འགྲོ་བའི་སྔོན","قبل الرحلة الخارجية","До зарубежной поездки",
"Înainte de călătoria în străinătate","A külföldi út előtt","Пред патувањето во странство","Vor der Auslandsreise","Före utlandsresan")
TITLES["Post-Overseas Trip"] = R(
"Pagkatapos ng biyahe sa ibang bansa","Human sa biyahe sa laing nasud","Sau chuyến đi nước ngoài","Setelah perjalanan ke luar negeri","Après le voyage à l'étranger","Baada ya safari ya ng'ambo","ከውጭ ሀገር ጉዞ በኋላ","Apre vwayaj aletranje a",
"विदेश यात्रा के बाद","বিদেশ যাত্রার পরে","विदेश यात्रापछि","بیرون ملک سفر کے بعد","နိုင်ငံရပ်ခြားခရီးပြီးနောက်","ក្រោយដំណើរក្រៅប្រទេស","ຫຼັງການເດີນທາງຕ່າງປະເທດ","หลังเดินทางต่างประเทศ",
"出国后","出國後","海外渡航の後","해외 여행 후","Selepas perjalanan luar negara","ཕྱི་རྒྱལ་འགྲོ་བའི་རྗེས","بعد الرحلة الخارجية","После зарубежной поездки",
"După călătoria în străinătate","A külföldi út után","По патувањето во странство","Nach der Auslandsreise","Efter utlandsresan")
TITLES["Remaining Faithful to What God Has Called Us To - Karl Hargestam"] = R(
"Pananatiling tapat sa tinawag ng Diyos - Karl Hargestam","Pagpabiling matinud-anon sa gitawag sa Dios - Karl Hargestam","Giữ trung tín với điều Đức Chúa Trời đã gọi - Karl Hargestam","Tetap setia pada panggilan Allah - Karl Hargestam","Rester fidèle à l'appel de Dieu - Karl Hargestam","Kudumu kuwa waaminifu kwa wito wa Mungu - Karl Hargestam","እግዚአብሔር ለጠራንበት ታማኝ መሆን - Karl Hargestam","Rete fidèl ak sa Bondye rele nou pou fè - Karl Hargestam",
"जिसके लिए परमेश्वर ने बुलाया है उसमें विश्वासयोग्य रहना - Karl Hargestam","ঈশ্বর যে ডাকে ডেকেছেন তাতে বিশ্বস্ত থাকা - Karl Hargestam","परमेश्वरले बोलाउनुभएको कुरामा विश्वासयोग्य रहनु - Karl Hargestam","جس کے لیے خدا نے بلایا ہے اس پر وفادار رہنا - Karl Hargestam","ဘုရားသခင်ခေါ်ထားသောအရာ၌ သစ္စာရှိခြင်း - Karl Hargestam","នៅស្មោះត្រង់នឹងអ្វីដែលព្រះបានហៅ - Karl Hargestam","ຊື່ສັດຕໍ່ສິ່ງທີ່ພຣະເຈົ້າເອີ້ນ - Karl Hargestam","ซื่อสัตย์ต่อสิ่งที่พระเจ้าทรงเรียก - Karl Hargestam",
"对上帝呼召忠心 - Karl Hargestam","對上帝呼召忠心 - Karl Hargestam","神の召しに忠実であり続ける - Karl Hargestam","하나님의 부르심에 신실히 남기 - Karl Hargestam","Tetap setia pada panggilan Allah - Karl Hargestam","དཀོན་མཆོག་གི་འབོད་སྐུལ་ལ་ཁས་ལེན - Karl Hargestam","البقاء أمناء لما دعانا الله إليه - Karl Hargestam","Оставаться верными тому, к чему призвал Бог - Karl Hargestam",
"A rămâne credincioși chemării lui Dumnezeu - Karl Hargestam","Hűségesen maradni ahhoz, amire Isten hívott - Karl Hargestam","Останување верни на она на што Бог нè повика - Karl Hargestam","Treu bleiben zu dem, wozu Gott uns berufen hat - Karl Hargestam","Att förbli trogen det Gud har kallat oss till - Karl Hargestam")
TITLES["Resources Mentioned in Session 2"] = R(
"Mga sanggunian sa Sesyon 2","Mga kapanguhaan sa Sesyon 2","Tài liệu được nêu ở buổi 2","Sumber yang disebut di Sesi 2","Ressources citées à la session 2","Rasilimali zilizotajwa katika kipindi cha 2","በክፍለ ጊዜ 2 የተጠቀሱ ምንጮች","Resous yo site nan sesyon 2",
"सत्र 2 में बताए गए संसाधन","সেশন 2-এ উল্লিখিত সম্পদ","सत्र 2 मा उल्लेखित स्रोत","نشست 2 میں بتائے گئے وسائل","အစည်းအဝေး 2 တွင် ဖော်ပြသောအရင်းအမြစ်","ធនធានដែលបានលើកឡើងក្នុងវគ្គ 2","ແຫຼ່ງທີ່ກ່າວໃນພາກ 2","แหล่งที่กล่าวในครั้งที่ 2",
"第2课提到的资源","第2課提到的資源","第2回で挙げた資料","2회에서 언급한 자료","Sumber yang disebut dalam Sesi 2","ཚོགས་ 2 ནང་བཤད་པའི་ཐོན་ཁུངས","موارد ذُكرت في الجلسة 2","Материалы, названные на занятии 2",
"Resurse menționate în sesiunea 2","A 2. alkalmon említett források","Извори споменати на сесија 2","In Sitzung 2 genannte Quellen","Resurser som nämns i samling 2")
TITLES["Shorthand Gospel"] = R(
"Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel",
"Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel",
"Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel",
"Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel","Short-hand Gospel")
TITLES["Spiritual Warfare"] = R(
"Digmaang espirituwal","Gubat espirituhanon","Chiến trận thuộc linh","Peperangan rohani","Combat spirituel","Vita vya kiroho","መንፈሳዊ ውጊያ","Lagè espirityèl",
"आत्मिक युद्ध","আত্মিক যুদ্ধ","आत्मिक युद्ध","روحانی جنگ","ဝိညာဉ်တိုက်ပွဲ","សង្គ្រាមខាងវិញ្ញាណ","ສົງຄາມຝ່າຍວິນຍານ","สงครามฝ่ายวิญญาณ",
"属灵争战","屬靈爭戰","霊の戦い","영적 전쟁","Peperangan rohani","སེམས་ཀྱི་དམག","حرب روحية","Духовная брань",
"Război duhovnicesc","Lelki harc","Духовна борба","Geistlicher Kampf","Andlig strid")
TITLES["Storytelling"] = R(
"Pagsasalaysay","Pagsugilon","Kể chuyện","Bercerita","Raconter","Kusimulia","ታሪክ መናገር","Rakonte istwa",
"कथा सुनाना","গল্প বলা","कथा भन्ने","کہانی سنانا","ပုံပြင်ပြောခြင်း","និទានរឿង","ການເລົ່າເລື່ອງ","การเล่าเรื่อง",
"讲故事","講故事","物語を語る","이야기하기","Bercerita","གཏམ་རྒྱུད་བཤད་པ","سرد القصص","Рассказ историй",
"Povestire","Történetmondás","Раскажување","Geschichten erzählen","Berättande")
TITLES['Resources Mentioned in Session 2 \nHere are some of the resources that Oliver mentioned in Session 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - An application that has different Bible study topics that you can go through by yourself or a group of people'] = R(
"Resources Mentioned in Session 2 \nNarito ang ilang sanggunian na binanggit ni Oliver sa Sesyon 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - isang app na may iba't ibang paksa sa pag-aaral ng Bibliya na puwedeng tahakin nang mag-isa o kasama ng grupo",
'Resources Mentioned in Session 2 \nAnia ang pipila ka kapanguhaan nga gihisgotan ni Oliver sa Sesyon 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - usa ka app nga adunay lainlaing hilisgutan sa pagtuon sa Bibliya nga mahimo nimo nga sugdan nga mag-inusara o uban sa grupo',
'Resources Mentioned in Session 2 \nĐây là một số tài liệu Oliver nêu ở buổi 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - một ứng dụng có nhiều chủ đề học Kinh Thánh, một mình hoặc với một nhóm',
'Resources Mentioned in Session 2 \nInilah beberapa sumber yang Oliver sebut di Sesi 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - aplikasi dengan berbagai topik belajar Alkitab, sendiri atau bersama kelompok',
"Resources Mentioned in Session 2 \nVoici quelques ressources qu'Oliver a citées à la session 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - une application avec divers sujets d'étude biblique, seul ou en groupe",
'Resources Mentioned in Session 2 \nHizi ni baadhi ya rasilimali Oliver alizotaja katika kipindi cha 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - programu yenye mada mbalimbali za kujifunza Biblia, peke yako au na kundi',
'Resources Mentioned in Session 2 \nእነዚህ ኦሊቨር በክፍለ ጊዜ 2 የጠቀሳቸው አንዳንድ ምንጮች ናቸው። \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - የተለያዩ የመጽሐፍ ቅዱስ የትምህርት ርዕሶች ያሉት መተግበሪያ፣ ለብቻ ወይም ከቡድን ጋር',
'Resources Mentioned in Session 2 \nMen kèk resous Oliver te site nan sesyon 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - yon aplikasyon ki gen plizyè sijè etid Bib, pou kont ou oswa ak yon gwoup',
'Resources Mentioned in Session 2 \nये कुछ संसाधन हैं जिनका उल्लेख Oliver ने सत्र 2 में किया। \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - एक ऐप जिसमें बाइबल अध्ययन के कई विषय हैं, अकेले या समूह के साथ',
'Resources Mentioned in Session 2 \nএগুলো কিছু সম্পদ যা Oliver সেশন 2-এ উল্লেখ করেছেন। \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - একটি অ্যাপ যাতে বাইবেল অধ্যয়নের নানা বিষয় আছে, একা বা দলের সঙ্গে',
'Resources Mentioned in Session 2 \nयी केही स्रोत हुन् जुन Oliver ले सत्र 2 मा उल्लेख गरे। \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - बाइबल अध्ययनका विभिन्न विषय भएको एप, एक्लै वा समूहसँग',
'Resources Mentioned in Session 2 \nیہ کچھ وسائل ہیں جن کا ذکر Oliver نے نشست 2 میں کیا۔ \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - ایک ایپ جس میں بائبل کے مطالعے کے مختلف موضوع ہیں، اکیلے یا گروپ کے ساتھ',
'Resources Mentioned in Session 2 \nဤအရာများသည် Oliver က အစည်းအဝေး 2 တွင် ဖော်ပြသော အရင်းအမြစ်အချို့ဖြစ်သည်။ \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - သမ္မာကျမ်းစာလေ့လာရန် ခေါင်းစဉ်မျိုးစုံပါသော အက်ပ်၊ တစ်ယောက်တည်း သို့မဟုတ် အုပ်စုနှင့်',
'Resources Mentioned in Session 2 \nនេះជាធនធានមួយចំនួនដែល Oliver បានលើកឡើងក្នុងវគ្គ 2។ \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - កម្មវិធីមានប្រធានបទសិក្សាព្រះគម្ពីរច្រើន សម្រាប់ម្នាក់ឯង ឬជាក្រុម',
'Resources Mentioned in Session 2 \nນີ້ແມ່ນແຫຼ່ງບາງຢ່າງທີ່ Oliver ກ່າວໃນພາກ 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - ແອັບທີ່ມີຫົວຂໍ້ສຶກສາພຣະຄຳພີ ຄົນດຽວ ຫຼື ກັບກຸ່ມ',
'Resources Mentioned in Session 2 \nนี่คือแหล่งบางส่วนที่ Oliver กล่าวในครั้งที่ 2 \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - แอปที่มีหัวข้อเรียนพระคัมภีร์หลายเรื่อง คนเดียวหรือกับกลุ่ม',
'Resources Mentioned in Session 2 \n这些是 Oliver 在第2课提到的一些资源。 \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - 有多种圣经学习题目的应用，可独自或与小组一起使用',
'Resources Mentioned in Session 2 \n這些是 Oliver 在第2課提到的一些資源。 \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - 有多種聖經學習題目的應用，可獨自或與小組一起使用',
'Resources Mentioned in Session 2 \nこれらは Oliver が第2回で挙げた資料の一部です。 \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - 聖書の学びの題がいくつもあるアプリ。一人でもグループでも',
'Resources Mentioned in Session 2 \n이것은 Oliver가 2회에서 언급한 자료 가운데 일부입니다. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - 성경 공부 주제가 여럿 있는 앱. 혼자 또는 그룹으로',
'Resources Mentioned in Session 2 \nInilah beberapa sumber yang Oliver sebut dalam Sesi 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - aplikasi dengan pelbagai topik belajar Alkitab, sendiri atau bersama kumpulan',
'Resources Mentioned in Session 2 \nའདི་དག་ནི Oliver ཡིས་ཚོགས་ 2 ནང་བཤད་པའི་ཐོན་ཁུངས་འགའ་ཡིན། \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - དཔེ་ཆ་ཆོས་ཀྱི་སློབ་སྦྱོང་གི་བརྗོད་གཞི་མང་པོ་ཡོད་པའི་ཨེཔ། གཅིག་པུའམ་ཚོགས་དང',
'Resources Mentioned in Session 2 \nهذه بعض الموارد التي ذكرها Oliver في الجلسة 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - تطبيق فيه موضوعات متعددة لدراسة الكتاب المقدس، وحدك أو مع مجموعة',
'Resources Mentioned in Session 2 \nВот некоторые материалы, которые Oliver назвал на занятии 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - приложение с разными темами изучения Библии, одному или с группой',
'Resources Mentioned in Session 2 \nIată câteva resurse pe care Oliver le-a menționat în sesiunea 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - o aplicație cu teme de studiu biblic, singur sau cu un grup',
'Resources Mentioned in Session 2 \nÍme néhány forrás, amelyet Oliver a 2. alkalmon említett. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - alkalmazás több bibliai tanulási témával, egyedül vagy csoportban',
'Resources Mentioned in Session 2 \nЕве некои извори што Oliver ги спомна на сесија 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - апликација со различни теми за библиско учење, сам или со група',
'Resources Mentioned in Session 2 \nHier sind einige Quellen, die Oliver in Sitzung 2 genannt hat. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - eine Anwendung mit verschiedenen Bibelstudienthemen, allein oder in einer Gruppe',
'Resources Mentioned in Session 2 \nHär är några resurser som Oliver nämnde i samling 2. \nThe Bible - Youtube Playlist \nPrayer - Youtube Playlist \nAre You A Follower of Jesus - Video \nWaha App - en app med olika ämnen för bibelstudium, ensam eller med en grupp')

TITLES["Syllabus Methods of Orality"] = R(
"Syllabus: Methods of Orality","Syllabus: Methods of Orality","Đề cương: Methods of Orality","Silabus: Methods of Orality","Syllabus : Methods of Orality","Muhtasari: Methods of Orality","ሥርዓተ ትምህርት፦ Methods of Orality","Pwogram: Methods of Orality",
"पाठ्यक्रम: Methods of Orality","পাঠ্যক্রম: Methods of Orality","पाठ्यक्रम: Methods of Orality","نصاب: Methods of Orality","သင်ရိုး: Methods of Orality","កម្មវិធីសិក្សា៖ Methods of Orality","ຫຼັກສູດ: Methods of Orality","หลักสูตร: Methods of Orality",
"教学大纲：Methods of Orality","教學大綱：Methods of Orality","シラバス：Methods of Orality","강의계획: Methods of Orality","Sukatan: Methods of Orality","སློབ་ཚན་རེའུ་མིག Methods of Orality","منهج: Methods of Orality","Программа: Methods of Orality",
"Program: Methods of Orality","Tanterv: Methods of Orality","Програма: Methods of Orality","Lehrplan: Methods of Orality","Kursplan: Methods of Orality")
TITLES["Syllabus Spiritual Formation in a Missional Context"] = R(
"Syllabus: Spiritual Formation in a Missional Context","Syllabus: Spiritual Formation in a Missional Context","Đề cương: Spiritual Formation in a Missional Context","Silabus: Spiritual Formation in a Missional Context","Syllabus : Spiritual Formation in a Missional Context","Muhtasari: Spiritual Formation in a Missional Context","ሥርዓተ ትምህርት፦ Spiritual Formation in a Missional Context","Pwogram: Spiritual Formation in a Missional Context",
"पाठ्यक्रम: Spiritual Formation in a Missional Context","পাঠ্যক্রম: Spiritual Formation in a Missional Context","पाठ्यक्रम: Spiritual Formation in a Missional Context","نصاب: Spiritual Formation in a Missional Context","သင်ရိုး: Spiritual Formation in a Missional Context","កម្មវិធីសិក្សា៖ Spiritual Formation in a Missional Context","ຫຼັກສູດ: Spiritual Formation in a Missional Context","หลักสูตร: Spiritual Formation in a Missional Context",
"教学大纲：Spiritual Formation in a Missional Context","教學大綱：Spiritual Formation in a Missional Context","シラバス：Spiritual Formation in a Missional Context","강의계획: Spiritual Formation in a Missional Context","Sukatan: Spiritual Formation in a Missional Context","སློབ་ཚན་རེའུ་མིག Spiritual Formation in a Missional Context","منهج: Spiritual Formation in a Missional Context","Программа: Spiritual Formation in a Missional Context",
"Program: Spiritual Formation in a Missional Context","Tanterv: Spiritual Formation in a Missional Context","Програма: Spiritual Formation in a Missional Context","Lehrplan: Spiritual Formation in a Missional Context","Kursplan: Spiritual Formation in a Missional Context")
TITLES["Textbook: Building on Firm Foundations"] = R(
"Aklat-teksto: Building on Firm Foundations","Basahon-teksto: Building on Firm Foundations","Sách giáo khoa: Building on Firm Foundations","Buku teks: Building on Firm Foundations","Manuel : Building on Firm Foundations","Kitabu: Building on Firm Foundations","የመማሪያ መጽሐፍ፦ Building on Firm Foundations","Liv: Building on Firm Foundations",
"पाठ्यपुस्तक: Building on Firm Foundations","পাঠ্যবই: Building on Firm Foundations","पाठ्यपुस्तक: Building on Firm Foundations","درسی کتاب: Building on Firm Foundations","ဖတ်စာအုပ်: Building on Firm Foundations","សៀវភៅ៖ Building on Firm Foundations","ປຶ້ມແບບຮຽນ: Building on Firm Foundations","ตำรา: Building on Firm Foundations",
"课本：Building on Firm Foundations","課本：Building on Firm Foundations","教科書：Building on Firm Foundations","교재: Building on Firm Foundations","Buku teks: Building on Firm Foundations","སློབ་དེབ Building on Firm Foundations","كتاب: Building on Firm Foundations","Учебник: Building on Firm Foundations",
"Manual: Building on Firm Foundations","Tankönyv: Building on Firm Foundations","Учебник: Building on Firm Foundations","Lehrbuch: Building on Firm Foundations","Lärobok: Building on Firm Foundations")
TITLES["Textbook: Following Jesus"] = R(
"Aklat-teksto: Following Jesus","Basahon-teksto: Following Jesus","Sách giáo khoa: Following Jesus","Buku teks: Following Jesus","Manuel : Following Jesus","Kitabu: Following Jesus","የመማሪያ መጽሐፍ፦ Following Jesus","Liv: Following Jesus",
"पाठ्यपुस्तक: Following Jesus","পাঠ্যবই: Following Jesus","पाठ्यपुस्तक: Following Jesus","درسی کتاب: Following Jesus","ဖတ်စာအုပ်: Following Jesus","សៀវភៅ៖ Following Jesus","ປຶ້ມແບບຮຽນ: Following Jesus","ตำรา: Following Jesus",
"课本：Following Jesus","課本：Following Jesus","教科書：Following Jesus","교재: Following Jesus","Buku teks: Following Jesus","སློབ་དེབ Following Jesus","كتاب: Following Jesus","Учебник: Following Jesus",
"Manual: Following Jesus","Tankönyv: Following Jesus","Учебник: Following Jesus","Lehrbuch: Following Jesus","Lärobok: Following Jesus")
TITLES["The Power of Multiplication"] = R(
"Ang kapangyarihan ng pagpaparami","Ang gahum sa pagpadaghan","Sức mạnh của sự nhân lên","Kuasa pelipatgandaan","La puissance de la multiplication","Nguvu ya kuzidisha","የመባዛት ኃይል","Pouvwa miltiplikasyon an",
"गुणन की शक्ति","গুণনের শক্তি","गुणनको शक्ति","ضرب کی طاقت","များပြားခြင်း၏တန်ခိုး","អានុភាពនៃការគុណ","ພະລັງຂອງການຄູນ","พลังของการทวีคูณ",
"倍增的能力","倍增的能力","増殖の力","배가의 능력","Kuasa penggandaan","འཕེལ་བའི་ནུས","قوة التكاثر","Сила умножения",
"Puterea înmulțirii","A sokasodás ereje","Силата на умножувањето","Die Kraft der Vermehrung","Multiplikationens kraft")
TITLES["Theoretical and Missiology"] = R(
"Teoretikal at missiology","Teoretikal ug missiology","Lý thuyết và missiology","Teoretis dan misiologi","Théorie et missiologie","Nadharia na missiolojia","ንድፈ ሐሳብና ሚሲዮሎጂ","Teyori ak misiyoloji",
"सिद्धांत और मिस्सियोलॉजी","তত্ত্ব ও মিসিওলজি","सिद्धान्त र मिस्सियोलोजी","نظریہ اور مشنولوجی","သီအိုရီနှင့် မစ်ဆီယိုလောဂျီ","ទ្រឹស្តីនិងបេសកកម្មវិទ្យា","ທິດສະດີແລະມິສຊີໂອໂລຈີ","ทฤษฎีและมิสสิโอโลจี",
"理论与宣教学","理論與宣教學","理論と宣教学","이론과 선교학","Teori dan misiologi","རྣམ་གཞག་དང་འཕྲིན་ལས་རིག་པ","النظرية وعلم الإرسالية","Теория и миссиология",
"Teorie și misiologie","Elmélet és missziológia","Теорија и мисиологија","Theorie und Missiologie","Teori och missiologi")
TITLES["Unreached Presentation - Karl Hargestam"] = R(
"Presentasyon tungkol sa hindi pa naaabot - Karl Hargestam","Presentasyon bahin sa wala pa maabot - Karl Hargestam","Bài trình bày về những dân chưa được tiếp cận - Karl Hargestam","Presentasi tentang yang belum terjangkau - Karl Hargestam","Présentation sur les non-atteints - Karl Hargestam","Wasilisho kuhusu wasiofikiwa - Karl Hargestam","ስለ ያልተደረሰባቸው አቀራረብ - Karl Hargestam","Prezantasyon sou moun yo poko rive jwenn - Karl Hargestam",
"अनपहुँचे लोगों पर प्रस्तुति - Karl Hargestam","অনাগতদের উপর উপস্থাপনা - Karl Hargestam","नपुगेकाहरूमा प्रस्तुति - Karl Hargestam","نہ پہنچے ہوئے لوگوں پر پیشکش - Karl Hargestam","မရောက်ရသေးသူများတင်ပြချက် - Karl Hargestam","បទបង្ហាញអំពីអ្នកមិនទាន់បានទៅដល់ - Karl Hargestam","ການນຳສະເໜີກ່ຽວກັບຜູ້ທີ່ຍັງບໍ່ທັນໄປເຖິງ - Karl Hargestam","การนำเสนอเรื่องผู้ที่ยังไม่ถูกเข้าถึง - Karl Hargestam",
"未得之民的介绍 - Karl Hargestam","未得之民的介紹 - Karl Hargestam","未到達の人々の発表 - Karl Hargestam","미전도 종족 발표 - Karl Hargestam","Pembentangan tentang yang belum dijangkau - Karl Hargestam","མ་འབྱོར་བའི་ངོ་སྤྲོད - Karl Hargestam","عرض عن غير الموصولين - Karl Hargestam","Презентация о недостигнутых - Karl Hargestam",
"Prezentare despre cei neatinși - Karl Hargestam","Előadás az el nem értekről - Karl Hargestam","Презентација за недостигнатите - Karl Hargestam","Vortrag über die Unerreichten - Karl Hargestam","Presentation om de onådda - Karl Hargestam")
TITLES["Video: EE Tow"] = R(
"Video: EE Tow","Video: EE Tow","Video: EE Tow","Video: EE Tow","Vidéo : EE Tow","Video: EE Tow","ቪዲዮ፦ EE Tow","Videyo: EE Tow",
"वीडियो: EE Tow","ভিডিও: EE Tow","भिडियो: EE Tow","ویڈیو: EE Tow","ဗီဒီယို: EE Tow","វីដេអូ៖ EE Tow","ວິດີໂອ: EE Tow","วิดีโอ: EE Tow",
"视频：EE Tow","影片：EE Tow","動画：EE Tow","영상: EE Tow","Video: EE Tow","བརྙན། EE Tow","فيديو: EE Tow","Видео: EE Tow",
"Video: EE Tow","Videó: EE Tow","Видео: EE Tow","Video: EE Tow","Video: EE Tow")
TITLES["Vocabulary Exam"] = R(
"Pagsusulit sa bokabularyo","Eksam sa bokabularyo","Bài thi từ vựng","Ujian kosakata","Examen de vocabulaire","Mtihani wa msamiati","የቃላት ፈተና","Egzamen vokabilè",
"शब्दावली परीक्षा","শব্দভাণ্ডার পরীক্ষা","शब्दावली परीक्षा","ذخیرہ الفاظ کا امتحان","ဝေါဟာရစာမေးပွဲ","ប្រឡងវាក្យសព្ទ","ການສອບເສັງຄຳສັບ","สอบคำศัพท์",
"词汇考试","詞彙考試","語彙試験","어휘 시험","Peperiksaan kosa kata","ཐ་སྙད་ཚོད་ལྟ","امتحان المفردات","Экзамен по лексике",
"Examen de vocabular","Szókincsvizsga","Испит по вокабулар","Vokabelprüfung","Ordförrådsprov")
TITLES["Why include religion when defining South Asia peoples"] = R(
"Bakit isama ang relihiyon sa pagtukoy ng mga tao sa Timog Asya","Nganong iapil ang relihiyon sa pagtino sa mga tawo sa Habagatang Asya","Vì sao gồm tôn giáo khi xác định các dân Nam Á","Mengapa memasukkan agama saat menentukan suku Asia Selatan","Pourquoi inclure la religion en définissant les peuples d'Asie du Sud","Kwa nini kujumuisha dini katika kufafanua watu wa Asia Kusini","የደቡብ እስያ ሕዝቦችን ሲገልጹ ሃይማኖትን ለምን ያካትታሉ","Poukisa mete relijyon lè w ap defini pèp Azi di Sid yo",
"दक्षिण एशिया के लोगों को परिभाषित करते समय धर्म क्यों शामिल करें","দক্ষিণ এশিয়ার জনগণ নির্ধারণে ধর্ম কেন","दक्षिण एसियाका मानिस परिभाषित गर्दा धर्म किन","جنوبی ایشیا کے لوگوں کی تعریف میں مذہب کیوں","တောင်အာရှလူမျိုးများကို သတ်မှတ်ရာတွင် ဘာသာကို အဘယ်ကြောင့် ထည့်သွင်းသနည်း","ហេតុអ្វីរួមបញ្ចូលសាសនាពេលកំណត់ប្រជាជនអាស៊ីខាងត្បូង","ເປັນຫຍັງຈຶ່ງລວມສາສະໜາເວລາກຳນົດຊົນເຜົ່າອາຊີໃຕ້","ทำไมจึงรวมศาสนาเมื่อนิยามผู้คนในเอเชียใต้",
"界定南亚族群时为何纳入宗教","界定南亞族群時為何納入宗教","南アジアの民を定義するとき、なぜ宗教を含めるのか","남아시아 종족을 정의할 때 종교를 넣는 이유","Mengapa masukkan agama apabila mentakrif suku Asia Selatan","ལྷོ་ཨེ་ཤི་ཡའི་མི་ངོས་འཛིན་སྐབས་ཆོས་ཅིའི་ཕྱིར་འཇུག","لماذا يُدرج الدين عند تعريف شعوب جنوب آسيا","Почему включать религию, определяя народы Южной Азии",
"De ce să incluzi religia când definești popoarele din Asia de Sud","Miért vegyük bele a vallást Dél-Ázsia népeinek meghatározásakor","Зошто да се вклучи религијата при дефинирање на народите на Јужна Азија","Warum Religion einbeziehen, wenn Völker Südasiens bestimmt werden","Varför ta med religion när folken i Sydasien beskrivs")
TITLES["Leadership development sessions with Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman and Marie Vanderwal. Discipleship, multiplication and the church circle tool."] = R(
"Mga sesyon sa paglinang ng pamumuno kasama sina Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman at Marie Vanderwal. Pagiging alagad, pagpaparami, at ang gamit na bilog ng iglesya.",
"Mga sesyon sa paglambo sa pagpangulo uban nila Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman ug Marie Vanderwal. Pagkatun-an, pagpadaghan, ug ang himanan nga lingin sa iglesya.",
"Các buổi phát triển lãnh đạo với Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman và Marie Vanderwal. Môn đồ hóa, sự nhân lên, và công cụ vòng tròn hội thánh.",
"Sesi pengembangan kepemimpinan bersama Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman, dan Marie Vanderwal. Pemuridan, pelipatgandaan, dan alat lingkaran gereja.",
"Sessions de développement du leadership avec Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman et Marie Vanderwal. Formation de disciples, multiplication et l'outil du cercle d'église.",
"Vipindi vya maendeleo ya uongozi pamoja na Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman na Marie Vanderwal. Uanafunzi, kuzidisha, na zana ya duara la kanisa.",
"የአመራር እድገት ክፍለ ጊዜዎች ከ Karl Hargestam፣ Tamara Gutel፣ Eman Hernandez፣ Mikael Boman እና Marie Vanderwal ጋር። ደቀመዝሙርነት፣ መባዛት፣ እና የቤተ ክርስቲያን ክብ መሣሪያ።",
"Sesyon devlopman lidèchip ak Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman ak Marie Vanderwal. Fè disip, miltiplikasyon, ak zouti sèk legliz la.",
"Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman और Marie Vanderwal के साथ अगुवाई विकास के सत्र। चेला बनाना, गुणन, और कलीसिया वृत्त उपकरण।",
"Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman এবং Marie Vanderwal-এর সঙ্গে নেতৃত্ব বিকাশের সেশন। শিষ্যত্ব, গুণন, এবং মণ্ডলী বৃত্তের সরঞ্জাম।",
"Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman र Marie Vanderwal सँग अगुवाइ विकासका सत्र। चेला बनाउने, गुणन, र मण्डली वृत्त औजार।",
"Karl Hargestam، Tamara Gutel، Eman Hernandez، Mikael Boman اور Marie Vanderwal کے ساتھ قیادت کی نشستیں۔ شاگردی، ضرب، اور کلیسیا کے دائرے کا آلہ۔",
"Karl Hargestam၊ Tamara Gutel၊ Eman Hernandez၊ Mikael Boman နှင့် Marie Vanderwal တို့နှင့် ခေါင်းဆောင်မှုဖွံ့ဖြိုးရေး အစည်းအဝေးများ။ တပည့်ပြုခြင်း၊ များပြားခြင်း၊ နှင့် အသင်းတော်စက်ဝိုင်းကိရိယာ။",
"វគ្គអភិវឌ្ឍការដឹកនាំជាមួយ Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman និង Marie Vanderwal។ ការធ្វើជាសិស្ស ការគុណ និងឧបករណ៍រង្វង់ព្រះវិហារ។",
"ພາກພັດທະນາການນຳກັບ Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman ແລະ Marie Vanderwal. ການເຮັດສານຸສິດ, ການຄູນ, ແລະເຄື່ອງມືວົງກົມຄຣິສຕະຈັກ.",
"ครั้งพัฒนาภาวะผู้นำกับ Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman และ Marie Vanderwal การเป็นสาวก การทวีคูณ และเครื่องมือวงกลมคริสตจักร",
"与 Karl Hargestam、Tamara Gutel、Eman Hernandez、Mikael Boman 和 Marie Vanderwal 的领袖培养课。门徒训练、倍增，以及教会圈工具。",
"與 Karl Hargestam、Tamara Gutel、Eman Hernandez、Mikael Boman 和 Marie Vanderwal 的領袖培養課。門徒訓練、倍增，以及教會圈工具。",
"Karl Hargestam、Tamara Gutel、Eman Hernandez、Mikael Boman、Marie Vanderwal との指導者育成の回。弟子訓練、増殖、教会サークルの道具。",
"Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman, Marie Vanderwal과 함께하는 지도력 개발. 제자훈련, 배가, 교회 원 도구.",
"Sesi pembangunan kepimpinan bersama Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman dan Marie Vanderwal. Pemuridan, penggandaan, dan alat bulatan gereja.",
"Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman, Marie Vanderwal དང་མཉམ་དུ་འགོ་ཁྲིད་ཀྱི་ཚོགས། སློབ་མ་བཟོ་བ། འཕེལ་བ། ཆོས་ཚོགས་སྒོར་ཐིག་ལག་ཆ།",
"جلسات تنمية القيادة مع Karl Hargestam وTamara Gutel وEman Hernandez وMikael Boman وMarie Vanderwal. التلمذة، والتكاثر، وأداة دائرة الكنيسة.",
"Занятия по развитию лидерства с Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman и Marie Vanderwal. Ученичество, умножение и инструмент церковного круга.",
"Sesiuni de dezvoltare a conducerii cu Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman și Marie Vanderwal. Ucenicie, înmulțire și instrumentul cercului bisericii.",
"Vezetésfejlesztő alkalmak Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman és Marie Vanderwal részvételével. Tanítványság, sokasodás és a gyülekezeti kör eszköze.",
"Сесии за развој на водството со Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman и Marie Vanderwal. Учеништво, умножување и алатката за црковен круг.",
"Sitzungen zur Entwicklung von Leitung mit Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman und Marie Vanderwal. Jüngerschaft, Vermehrung und das Werkzeug des Gemeindekreises.",
"Samlingar för ledarutveckling med Karl Hargestam, Tamara Gutel, Eman Hernandez, Mikael Boman och Marie Vanderwal. Lärjungaskap, multiplikation och verktyget för församlingscirkeln.")

APPLY["PTC is a global training portal for pastors, countries, and schools. Apply as a college, a country, a school, or a student."] = R(
"Ang PTC ay isang pandaigdigang portal ng pagsasanay para sa mga pastor, bansa, at paaralan. Mag-apply bilang kolehiyo, bansa, paaralan, o estudyante.",
"Ang PTC usa ka global nga portal sa pagbansay alang sa mga pastor, nasud, ug eskwelahan. Pag-aplay isip kolehiyo, nasud, eskwelahan, o estudyante.",
"PTC là cổng đào tạo toàn cầu cho mục sư, các nước và các trường. Nộp đơn với tư cách trường, quốc gia, lớp học, hoặc học viên.",
"PTC adalah portal pelatihan global bagi pendeta, negara, dan sekolah. Daftar sebagai kampus, negara, sekolah, atau siswa.",
"PTC est un portail mondial de formation pour les pasteurs, les pays et les écoles. Postulez comme établissement, pays, école ou étudiant.",
"PTC ni lango la mafunzo ya dunia kwa wachungaji, nchi, na shule. Omba kama chuo, nchi, shule, au mwanafunzi.",
"PTC የፓስተሮች፣ የአገሮችና የትምህርት ቤቶች ዓለም አቀፍ የሥልጠና በር ነው። እንደ ኮሌጅ፣ አገር፣ ትምህርት ቤት ወይም ተማሪ ያመልክቱ።",
"PTC se yon pòtay fòmasyon mondyal pou pastè, peyi, ak lekòl. Aplike kòm kolèj, peyi, lekòl, oswa etidyan.",
"PTC पादरियों, देशों और स्कूलों के लिए एक वैश्विक प्रशिक्षण द्वार है। कॉलेज, देश, स्कूल या छात्र के रूप में आवेदन करें।",
"PTC পাস্টর, দেশ ও স্কুলের জন্য একটি বৈশ্বিক প্রশিক্ষণ দ্বার। কলেজ, দেশ, স্কুল বা ছাত্র হিসেবে আবেদন করুন।",
"PTC पास्टर, देश र स्कूलका लागि विश्वव्यापी तालिमको ढोका हो। कलेज, देश, स्कूल वा विद्यार्थीका रूपमा आवेदन दिनुहोस्।",
"PTC پادریوں، ملکوں اور اسکولوں کے لیے عالمی تربیت کا دروازہ ہے۔ کالج، ملک، اسکول یا طالب علم کے طور پر درخواست دیں۔",
"PTC သည် သင်းအုပ်များ၊ နိုင်ငံများနှင့် ကျောင်းများအတွက် ကမ္ဘာလုံးဆိုင်ရာ လေ့ကျင့်ရေးတံခါးဖြစ်သည်။ ကောလိပ်၊ နိုင်ငံ၊ ကျောင်း သို့မဟုတ် ကျောင်းသားအဖြစ် လျှောက်ထားပါ။",
"PTC ជាទ្វារបណ្តុះបណ្តាលសកលសម្រាប់គ្រូគង្វាល ប្រទេស និងសាលា។ ដាក់ពាក្យជាមហាវិទ្យាល័យ ប្រទេស សាលា ឬសិស្ស។",
"PTC ແມ່ນປະຕູຝຶກອົບຮົມໂລກສຳລັບສິດຍາພິບານ, ປະເທດ, ແລະໂຮງຮຽນ. ສະໝັກເປັນວິທະຍາໄລ, ປະເທດ, ໂຮງຮຽນ, ຫຼືນັກຮຽນ.",
"PTC เป็นประตูฝึกอบรมทั่วโลกสำหรับศิษยาภิบาล ประเทศ และโรงเรียน สมัครในฐานะวิทยาลัย ประเทศ โรงเรียน หรือนักเรียน",
"PTC 是面向牧师、国家和学校的全球培训门户。以学院、国家、学校或学生的身份申请。",
"PTC 是面向牧師、國家和學校的全球培訓門戶。以學院、國家、學校或學生的身份申請。",
"PTC は牧師、国、学校のための世界的な訓練の入口です。カレッジ、国、学校、または学生として申し込んでください。",
"PTC는 목회자, 나라, 학교를 위한 세계 훈련 문입니다. 대학, 나라, 학교 또는 학생으로 신청하십시오.",
"PTC ialah portal latihan global untuk pastor, negara dan sekolah. Mohon sebagai kolej, negara, sekolah atau pelajar.",
"PTC ནི་དགེ་རྒན། རྒྱལ་ཁབ། སློབ་གྲྭའི་འཛམ་གླིང་སྦྱོང་བརྡར་གྱི་སྒོ་ཡིན། མཐོ་སློབ། རྒྱལ་ཁབ། སློབ་གྲྭ། ཡང་ན་སློབ་ཕྲུག་གི་ཚུལ་དུ་ཞུ་བ་ཕུལ།",
"PTC بوابة تدريب عالمية للرعاة والبلدان والمدارس. قدّموا ككلية أو بلد أو مدرسة أو طالب.",
"PTC — всемирный портал подготовки для пасторов, стран и школ. Подайте заявку как колледж, страна, школа или студент.",
"PTC este un portal mondial de formare pentru păstori, țări și școli. Înscrieți-vă ca facultate, țară, școală sau student.",
"A PTC lelkészek, országok és iskolák világméretű képzési kapuja. Jelentkezzen főiskolaként, országként, iskolaként vagy hallgatóként.",
"PTC е светски портал за обука за пастири, земји и училишта. Пријавете се како колеџ, земја, училиште или студент.",
"PTC ist ein weltweites Ausbildungsportal für Pastoren, Länder und Schulen. Bewerben Sie sich als Hochschule, Land, Schule oder Studierender.",
"PTC är en världsvid utbildningsport för pastorer, länder och skolor. Ansök som högskola, land, skola eller student.")
APPLY["I am applying as"] = R(
"Nag-a-apply ako bilang","Nag-aplay ko isip","Tôi nộp đơn với tư cách","Saya mendaftar sebagai","Je postule comme","Ninaomba kama","እንደዚህ አድርጌ አመለከታለሁ","M ap aplike kòm",
"मैं इस रूप में आवेदन कर रहा हूँ","আমি এই পরিচয়ে আবেদন করছি","म यस रूपमा आवेदन दिँदै छु","میں اس حیثیت سے درخواست دے رہا ہوں","ဤအဖြစ် လျှောက်ထားပါသည်","ខ្ញុំដាក់ពាក្យជា","ຂ້ອຍສະໝັກເປັນ","ฉันสมัครในฐานะ",
"我以这个身份申请","我以這個身份申請","私は次の立場で申し込みます","나는 다음으로 신청합니다","Saya memohon sebagai","ངས་འདི་ལྟར་ཞུ་བ་ཕུལ","أتقدم بصفتي","Я подаю заявку как",
"Mă înscriu ca","Így jelentkezem","Се пријавувам како","Ich bewerbe mich als","Jag ansöker som")
APPLY["College"] = R(
"Kolehiyo","Kolehiyo","Trường","Kampus","Établissement","Chuo","ኮሌጅ","Kolèj",
"कॉलेज","কলেজ","कलेज","کالج","ကောလိပ်","មហាវិទ្យាល័យ","ວິທະຍາໄລ","วิทยาลัย",
"学院","學院","カレッジ","대학","Kolej","མཐོ་སློབ","كلية","Колледж",
"Facultate","Főiskola","Колеџ","Hochschule","Högskola")
APPLY["Church"] = R(
"Iglesya","Iglesya","Hội thánh","Gereja","Église","Kanisa","ቤተ ክርስቲያን","Legliz",
"कलीसिया","মণ্ডলী","मण्डली","کلیسیا","အသင်းတော်","ព្រះវិហារ","ຄຣິສຕະຈັກ","คริสตจักร",
"教会","教會","教会","교회","Gereja","ཆོས་ཚོགས","كنيسة","Церковь",
"Biserică","Gyülekezet","Црква","Gemeinde","Församling")
APPLY["Country"] = R(
"Bansa","Nasud","Quốc gia","Negara","Pays","Nchi","አገር","Peyi",
"देश","দেশ","देश","ملک","နိုင်ငံ","ប្រទេស","ປະເທດ","ประเทศ",
"国家","國家","国","나라","Negara","རྒྱལ་ཁབ","بلد","Страна",
"Țară","Ország","Земја","Land","Land")
APPLY["School"] = R(
"Paaralan","Eskwelahan","Trường học","Sekolah","École","Shule","ትምህርት ቤት","Lekòl",
"स्कूल","স্কুল","स्कूल","اسکول","ကျောင်း","សាលា","ໂຮງຮຽນ","โรงเรียน",
"学校","學校","学校","학교","Sekolah","སློབ་གྲྭ","مدرسة","Школа",
"Școală","Iskola","Училиште","Schule","Skola")
APPLY["Student"] = R(
"Estudyante","Estudyante","Học viên","Siswa","Étudiant","Mwanafunzi","ተማሪ","Etidyan",
"छात्र","ছাত্র","विद्यार्थी","طالب علم","ကျောင်းသား","សិស្ស","ນັກຮຽນ","นักเรียน",
"学生","學生","学生","학생","Pelajar","སློབ་ཕྲິག","طالب","Студент",
"Student","Hallgató","Студент","Studierender","Student")

APPLY["College, church or institution name"] = R(
"Pangalan ng kolehiyo, iglesya, o institusyon","Ngalan sa kolehiyo, iglesya, o institusyon","Tên trường, hội thánh hoặc tổ chức","Nama kampus, gereja, atau lembaga","Nom de l'établissement, de l'église ou de l'institution","Jina la chuo, kanisa, au taasisi","የኮሌጅ፣ የቤተ ክርስቲያን ወይም የተቋም ስም","Non kolèj, legliz, oswa enstitisyon",
"कॉलेज, कलीसिया या संस्था का नाम","কলেজ, মণ্ডলী বা প্রতিষ্ঠানের নাম","कलेज, मण्डली वा संस्थाको नाम","کالج، کلیسیا یا ادارے کا نام","ကောလိပ်၊ အသင်းတော် သို့မဟုတ် အဖွဲ့အစည်းအမည်","ឈ្មោះមហាវិទ្យាល័យ ព្រះវិហារ ឬស្ថាប័ន","ຊື່ວິທະຍາໄລ, ຄຣິສຕະຈັກ, ຫຼືອົງການ","ชื่อวิทยาลัย คริสตจักร หรือสถาบัน",
"学院、教会或机构名称","學院、教會或機構名稱","カレッジ、教会、または機関の名","대학, 교회 또는 기관 이름","Nama kolej, gereja atau institusi","མཐོ་སློབ། ཆོས་ཚོགས། ཡང་ན་ལས་ཁུངས་ཀྱི་མིང","اسم الكلية أو الكنيسة أو المؤسسة","Название колледжа, церкви или учреждения",
"Numele facultății, bisericii sau instituției","Főiskola, gyülekezet vagy intézmény neve","Име на колеџ, црква или установа","Name der Hochschule, Gemeinde oder Einrichtung","Namn på högskola, församling eller institution")
APPLY["National church or movement"] = R(
"Pambansang iglesya o samahan","Nasudnon nga iglesya o panag-uban","Hội thánh quốc gia hoặc hiệp hội","Gereja nasional atau persekutuan","Église nationale ou communion","Kanisa la taifa au ushirika","ብሔራዊ ቤተ ክርስቲያን ወይም ኅብረት","Legliz nasyonal oswa kominyon",
"राष्ट्रीय कलीसिया या संगति","জাতীয় মণ্ডলী বা সহভাগিতা","राष्ट्रिय मण्डली वा सङ्गति","قومی کلیسیا یا رفاقت","အမျိုးသားအသင်းတော် သို့မဟုတ် မိတ်သဟာယ","ព្រះវិហារជាតិ ឬសហគមន៍","ຄຣິສຕະຈັກແຫ່ງຊາດ ຫຼືສາມັກຄີ","คริสตจักรแห่งชาติหรือสามัคคีธรรม",
"全国教会或团契","全國教會或團契","全国教会または交わり","전국 교회 또는 교제","Gereja kebangsaan atau persekutuan","རྒྱལ་ཡོངས་ཆོས་ཚོགས་སམ་མཉམ་འབྲེལ","كنيسة وطنية أو شركة","Национальная церковь или общение",
"Biserică națională sau părtășie","Országos gyülekezet vagy közösség","Национална црква или заедништво","Nationale Gemeinde oder Gemeinschaft","Nationell församling eller gemenskap")
APPLY["School name"] = R(
"Pangalan ng paaralan","Ngalan sa eskwelahan","Tên trường","Nama sekolah","Nom de l'école","Jina la shule","የትምህርት ቤት ስም","Non lekòl la",
"स्कूल का नाम","স্কুলের নাম","स्कूलको नाम","اسکول کا نام","ကျောင်းအမည်","ឈ្មោះសាលា","ຊື່ໂຮງຮຽນ","ชื่อโรงเรียน",
"学校名称","學校名稱","学校名","학교 이름","Nama sekolah","སློབ་གྲྭའི་མིང","اسم المدرسة","Название школы",
"Numele școlii","Az iskola neve","Име на училиштето","Name der Schule","Skolans namn")
APPLY["School or church, if any"] = R(
"Paaralan o iglesya, kung mayroon","Eskwelahan o iglesya, kung duna","Trường hoặc hội thánh, nếu có","Sekolah atau gereja, jika ada","École ou église, s'il y en a une","Shule au kanisa, ikiwa kuna","ትምህርት ቤት ወይም ቤተ ክርስቲያን፣ ካለ","Lekòl oswa legliz, si genyen",
"स्कूल या कलीसिया, यदि हो","স্কুল বা মণ্ডলী, থাকলে","स्कूल वा मण्डली, भएमा","اسکول یا کلیسیا، اگر ہو","ကျောင်း သို့မဟုတ် အသင်းတော်၊ ရှိလျှင်","សាលា ឬព្រះវិហារ បើមាន","ໂຮງຮຽນ ຫຼືຄຣິສຕະຈັກ, ຖ້າມີ","โรงเรียนหรือคริสตจักร ถ้ามี",
"学校或教会，如有","學校或教會，如有","学校または教会、あれば","학교 또는 교회, 있으면","Sekolah atau gereja, jika ada","སློབ་གྲྭའམ་ཆོས་ཚོགས། ཡོད་ན","مدرسة أو كنيسة، إن وُجدت","Школа или церковь, если есть",
"Școală sau biserică, dacă există","Iskola vagy gyülekezet, ha van","Училиште или црква, ако има","Schule oder Gemeinde, falls vorhanden","Skola eller församling, om det finns")
APPLY["Contact name"] = R(
"Pangalan ng contact","Ngalan sa kontak","Tên người liên hệ","Nama kontak","Nom du contact","Jina la mawasiliano","የእውቂያ ስም","Non kontak",
"संपर्क नाम","যোগাযোগের নাম","सम्पर्क नाम","رابطے کا نام","ဆက်သွယ်ရန်အမည်","ឈ្មោះទំនាក់ទំនង","ຊື່ຜູ້ຕິດຕໍ່","ชื่อผู้ติดต่อ",
"联系人姓名","聯繫人姓名","連絡先の名","연락 이름","Nama hubungan","འབྲེལ་གཏུག་མིང","اسم جهة الاتصال","Имя для связи",
"Nume de contact","Kapcsolattartó neve","Име за контакт","Name der Kontaktperson","Kontaktnamn")
APPLY["Role"] = R(
"Tungkulin","Papel","Vai trò","Peran","Rôle","Jukumu","ሚና","Wòl",
"भूमिका","ভূমিকা","भूमिका","کردار","အခန်းကဏ္ဍ","តួនាទី","ບົດບາດ","บทบาท",
"职责","職責","役割","역할","Peranan","འགན","الدور","Роль",
"Rol","Szerep","Улога","Rolle","Roll")
APPLY["Phone or WhatsApp"] = R(
"Telepono o WhatsApp","Telepono o WhatsApp","Điện thoại hoặc WhatsApp","Telepon atau WhatsApp","Téléphone ou WhatsApp","Simu au WhatsApp","ስልክ ወይም WhatsApp","Telefòn oswa WhatsApp",
"फ़ोन या WhatsApp","ফোন বা WhatsApp","फोन वा WhatsApp","فون یا WhatsApp","ဖုန်း သို့မဟုတ် WhatsApp","ទូរស័ព្ទ ឬ WhatsApp","ໂທລະສັບ ຫຼື WhatsApp","โทรศัพท์หรือ WhatsApp",
"电话或 WhatsApp","電話或 WhatsApp","電話または WhatsApp","전화 또는 WhatsApp","Telefon atau WhatsApp","ཁ་པར་རམ་ WhatsApp","هاتف أو WhatsApp","Телефон или WhatsApp",
"Telefon sau WhatsApp","Telefon vagy WhatsApp","Телефон или WhatsApp","Telefon oder WhatsApp","Telefon eller WhatsApp")
APPLY["Language"] = R(
"Wika","Pinulongan","Ngôn ngữ","Bahasa","Langue","Lugha","ቋንቋ","Lang",
"भाषा","ভাষা","भाषा","زبان","ဘာသာစကား","ភាសា","ພາສາ","ภาษา",
"语言","語言","言語","언어","Bahasa","སྐད་ཡིག","اللغة","Язык",
"Limbă","Nyelv","Јазик","Sprache","Språk")
APPLY["How did you hear about PTC?"] = R(
"Paano ninyo nalaman ang PTC?","Giunsa ninyo pagkahibalo sa PTC?","Bạn biết PTC bằng cách nào?","Bagaimana Anda mendengar tentang PTC?","Comment avez-vous connu PTC ?","Ulisikiaje kuhusu PTC?","ስለ PTC እንዴት ሰሙ?","Kijan ou te tande pale de PTC?",
"आपको PTC के बारे में कैसे पता चला?","আপনি PTC-এর কথা কীভাবে শুনলেন?","तपाईंले PTC बारे कसरी सुन्नुभयो?","آپ نے PTC کے بارے میں کیسے سنا؟","PTC အကြောင်း ဘယ်လိုကြားသိပါသလဲ။","តើអ្នកឮអំពី PTC យ៉ាងដូចម្តេច?","ເຈົ້າໄດ້ຍິນກ່ຽວກັບ PTC ແນວໃດ?","คุณได้ยินเกี่ยวกับ PTC อย่างไร",
"你如何得知 PTC？","你如何得知 PTC？","PTC をどのように知りましたか。","PTC를 어떻게 알게 되셨습니까?","Bagaimana anda mendengar tentang PTC?","PTC སྐོར་ཇི་ལྟར་ཐོས།","كيف سمعتم عن PTC؟","Как вы узнали о PTC?",
"Cum ați auzit de PTC?","Hogyan hallott a PTC-ről?","Како слушнавте за PTC?","Wie haben Sie von PTC gehört?","Hur hörde du om PTC?")
APPLY["A church or pastor"] = R(
"Isang iglesya o pastor","Usa ka iglesya o pastor","Một hội thánh hoặc mục sư","Sebuah gereja atau pendeta","Une église ou un pasteur","Kanisa au mchungaji","ቤተ ክርስቲያን ወይም ፓስተር","Yon legliz oswa yon pastè",
"एक कलीसिया या पादरी","একটি মণ্ডলী বা পাস্টর","एउटा मण्डली वा पास्टर","ایک کلیسیا یا پادری","အသင်းတော် သို့မဟုတ် သင်းအုပ်","ព្រះវិហារ ឬគ្រូគង្វាល","ຄຣິສຕະຈັກ ຫຼືສິດຍາພິບານ","คริสตจักรหรือศิษยาภิบาล",
"一间教会或一位牧师","一間教會或一位牧師","教会または牧師","교회 또는 목회자","Sebuah gereja atau pastor","ཆོས་ཚོགས་སམ་དགེ་རྒན","كنيسة أو راعٍ","Церковь или пастор",
"O biserică sau un păstor","Egy gyülekezet vagy lelkész","Црква или пастир","Eine Gemeinde oder ein Pastor","En församling eller en pastor")
APPLY["The PTC website"] = R(
"Ang website ng PTC","Ang website sa PTC","Trang web PTC","Situs PTC","Le site de PTC","Tovuti ya PTC","የ PTC ድረ ገጽ","Sitwèb PTC a",
"PTC की वेबसाइट","PTC-এর ওয়েবসাইট","PTC को वेबसाइट","PTC کی ویب سائٹ","PTC ဝက်ဘ်ဆိုက်","វេបសាយ PTC","ເວັບໄຊ PTC","เว็บไซต์ PTC",
"PTC 网站","PTC 網站","PTC のサイト","PTC 웹사이트","Laman PTC","PTC ཡི་དྲ་ཚིགས","موقع PTC","Сайт PTC",
"Site-ul PTC","A PTC weboldala","Веб-страницата на PTC","Die Website von PTC","PTC:s webbplats")
APPLY["Another person"] = R(
"Ibang tao","Lahi nga tawo","Một người khác","Orang lain","Une autre personne","Mtu mwingine","ሌላ ሰው","Yon lòt moun",
"कोई और व्यक्ति","অন্য একজন","अर्को व्यक्ति","کوئی اور شخص","အခြားသူ","មនុស្សម្នាក់ទៀត","ບຸກຄົນອື່ນ","อีกคนหนึ่ง",
"另一个人","另一個人","別の人","다른 사람","Orang lain","མི་གཞན","شخص آخر","Другой человек",
"O altă persoană","Egy másik személy","Друг човек","Eine andere Person","En annan person")
APPLY["Other"] = R(
"Iba pa","Lain pa","Khác","Lainnya","Autre","Nyingine","ሌላ","Lòt",
"अन्य","অন্যান্য","अन्य","دیگر","အခြား","ផ្សេងទៀត","ອື່ນໆ","อื่น ๆ",
"其他","其他","その他","기타","Lain-lain","གཞན","أخرى","Другое",
"Altceva","Egyéb","Друго","Sonstiges","Annat")

APPLY["What training do you want?"] = R(
"Anong pagsasanay ang gusto ninyo?","Unsa nga pagbansay ang gusto ninyo?","Bạn muốn đào tạo nào?","Pelatihan apa yang Anda inginkan?","Quelle formation voulez-vous ?","Unataka mafunzo gani?","ምን ሥልጠና ይፈልጋሉ?","Ki fòmasyon ou vle?",
"आप कौन सी प्रशिक्षण चाहते हैं?","আপনি কোন প্রশিক্ষণ চান?","तपाईं कुन तालिम चाहनुहुन्छ?","آپ کون سی تربیت چاہتے ہیں؟","ဘယ်လေ့ကျင့်မှုကို လိုချင်ပါသလဲ။","តើអ្នកចង់បានការបណ្តុះបណ្តាលអ្វី?","ເຈົ້າຕ້ອງການການຝຶກອົບຮົມໃດ?","คุณต้องการการฝึกอบรมใด",
"你想要什么培训？","你想要什麼培訓？","どの訓練を望みますか。","어떤 훈련을 원하십니까?","Latihan apa yang anda mahu?","སྦྱོང་བརྡར་གང་འདོད།","أي تدريب تريدون؟","Какую подготовку вы хотите?",
"Ce pregătire doriți?","Milyen képzést szeretne?","Каква обука сакате?","Welche Ausbildung möchten Sie?","Vilken utbildning vill du ha?")
APPLY["Message"] = R(
"Mensahe","Mensahe","Lời nhắn","Pesan","Message","Ujumbe","መልእክት","Mesaj",
"संदेश","বার্তা","सन्देश","پیغام","စာတို","សារ","ຂໍ້ຄວາມ","ข้อความ",
"留言","留言","メッセージ","메시지","Mesej","འཕྲིན","رسالة","Сообщение",
"Mesaj","Üzenet","Порака","Nachricht","Meddelande")
APPLY["I agree that PTC may email me about this application and keep this record for review."] = R(
"Sumasang-ayon ako na maaaring mag-email sa akin ang PTC tungkol sa aplikasyong ito at itago ang tala para sa pagsusuri.",
"Miuyon ko nga ang PTC mahimong mag-email kanako bahin niini nga aplikasyon ug tipigan ang rekord alang sa pagsusi.",
"Tôi đồng ý để PTC gửi thư về đơn này và giữ hồ sơ để xem xét.",
"Saya setuju PTC boleh mengirim surel tentang lamaran ini dan menyimpan catatan untuk ditinjau.",
"J'accepte que PTC m'écrive au sujet de cette demande et conserve ce dossier pour examen.",
"Nakubali PTC iweze kuniandikia barua pepe kuhusu ombi hili na kuhifadhi rekodi kwa ukaguzi.",
"PTC ስለዚህ ማመልከቻ ኢሜይል እንዲልክልኝ እና መዝገቡን ለግምገማ እንዲያቆይ እስማማለሁ።",
"Mwen dakò pou PTC voye imèl sou aplikasyon sa a epi kenbe dosye a pou revizyon.",
"मैं सहमत हूँ कि PTC इस आवेदन के बारे में मुझे ईमेल करे और समीक्षा के लिए यह रिकॉर्ड रखे।",
"আমি সম্মত যে PTC এই আবেদন নিয়ে আমাকে ইমেল করতে পারে এবং পর্যালোচনার জন্য রেকর্ড রাখতে পারে।",
"म सहमत छु कि PTC ले यो आवेदनबारे मलाई इमेल गर्न र समीक्षाका लागि यो रेकर्ड राख्न सक्छ।",
"میں متفق ہوں کہ PTC اس درخواست کے بارے میں مجھے ای میل کرے اور جائزے کے لیے یہ ریکارڈ رکھے۔",
"ဤလျှောက်လွှာအကြောင်း PTC က အီးမေးလ်ပို့နိုင်ပြီး ပြန်လည်သုံးသပ်ရန် မှတ်တမ်းထားနိုင်ကြောင်း သဘောတူပါသည်။",
"ខ្ញុំយល់ព្រមឱ្យ PTC ផ្ញើអ៊ីមែលអំពីពាក្យស្នើនេះ ហើយរក្សាកំណត់ត្រាសម្រាប់ពិនិត្យ។",
"ຂ້ອຍຍອມໃຫ້ PTC ສົ່ງອີເມວກ່ຽວກັບການສະໝັກນີ້ ແລະເກັບບັນທຶກໄວ້ເພື່ອກວດກາ.",
"ฉันยอมให้ PTC ส่งอีเมลเกี่ยวกับใบสมัครนี้และเก็บบันทึกไว้เพื่อตรวจ",
"我同意 PTC 就本申请给我发电子邮件，并保留此记录以供审阅。",
"我同意 PTC 就本申請給我發電子郵件，並保留此記錄以供審閱。",
"この申し込みについて PTC がメールし、審査のため記録を保管することに同意します。",
"이 신청에 대해 PTC가 이메일을 보내고 검토를 위해 기록을 보관하는 데 동의합니다.",
"Saya bersetuju PTC boleh e-mel saya tentang permohonan ini dan menyimpan rekod untuk semakan.",
"ཞུ་བ་འདིའི་སྐོར PTC ཡིས་ཡིག་འཕྲིན་གཏོང་བ་དང་ཞིབ་བཤེར་གྱི་ཆེད་དུ་ཐོ་འགོད་འཇོག་པར་ངས་ཁས་ལེན།",
"أوافق أن يراسلني PTC عن هذا الطلب وأن يحتفظ بهذا السجل للمراجعة.",
"Я согласен, что PTC может написать мне об этой заявке и хранить запись для рассмотрения.",
"Sunt de acord ca PTC să îmi scrie despre această cerere și să păstreze înregistrarea pentru examinare.",
"Elfogadom, hogy a PTC e jelentkezésről e-mailt küldhet, és a nyilvántartást áttekintésre megőrzi.",
"Се согласувам PTC да ми пише за оваа пријава и да го чува записот за преглед.",
"Ich bin einverstanden, dass PTC mir zu dieser Bewerbung schreibt und den Eintrag zur Prüfung aufbewahrt.",
"Jag samtycker till att PTC mejlar mig om denna ansökan och sparar posten för granskning.")
APPLY["Thank you"] = R(
"Salamat","Salamat","Cảm ơn","Terima kasih","Merci","Asante","አመሰግናለሁ","Mèsi",
"धन्यवाद","ধন্যবাদ","धन्यवाद","شکریہ","ကျေးဇူးတင်ပါသည်","អរគុណ","ຂອບໃຈ","ขอบคุณ",
"谢谢","謝謝","ありがとう","감사합니다","Terima kasih","ཐུགས་རྗེ་ཆེ","شكراً","Спасибо",
"Mulțumim","Köszönjük","Благодариме","Danke","Tack")
APPLY["Your application is in. The PTC team will review it."] = R(
"Nasa amin na ang aplikasyon ninyo. Susuriin ito ng pangkat ng PTC.",
"Anaa na kanamo ang inyong aplikasyon. Susihon kini sa grupo sa PTC.",
"Đơn của bạn đã tới. Nhóm PTC sẽ xem xét.",
"Lamaran Anda sudah masuk. Tim PTC akan meninjaunya.",
"Votre demande est arrivée. L'équipe de PTC va l'examiner.",
"Ombi lako limefika. Timu ya PTC itaikagua.",
"ማመልከቻዎ ደርሷል። የ PTC ቡድን ይገመግመዋል።",
"Aplikasyon ou rive. Ekip PTC a pral revize li.",
"आपका आवेदन आ गया है। PTC की टीम इसकी समीक्षा करेगी।",
"আপনার আবেদন এসেছে। PTC দল এটি পর্যালোচনা করবে।",
"तपाईंको आवेदन आइपुग्यो। PTC टोलीले यसलाई समीक्षा गर्नेछ।",
"آپ کی درخواست آ گئی ہے۔ PTC کی ٹیم اس کا جائزہ لے گی۔",
"သင့်လျှောက်လွှာရောက်ပါပြီ။ PTC အဖွဲ့က ပြန်လည်သုံးသပ်ပါမည်။",
"ពាក្យស្នើរបស់អ្នកបានមកដល់។ ក្រុម PTC នឹងពិនិត្យ។",
"ການສະໝັກຂອງເຈົ້າມາຮອດແລ້ວ. ທີມ PTC ຈະກວດກາ.",
"ใบสมัครของคุณมาถึงแล้ว ทีม PTC จะตรวจ",
"你的申请已收到。PTC 团队将审阅。",
"你的申請已收到。PTC 團隊將審閱。",
"申し込みは届きました。PTC のチームが審査します。",
"신청이 도착했습니다. PTC 팀이 검토합니다.",
"Permohonan anda telah sampai. Pasukan PTC akan menyemaknya.",
"ཞུ་བ་འབྱོར་སོང། PTC ཡི་ཚོགས་པས་ཞིབ་བཤེར་བྱེད།",
"وصل طلبكم. سيراجعه فريق PTC.",
"Заявка получена. Команда PTC её рассмотрит.",
"Cererea a ajuns. Echipa PTC o va examina.",
"A jelentkezés megérkezett. A PTC csapata átnézi.",
"Пријавата стигна. Тимот на PTC ќе ја прегледа.",
"Ihre Bewerbung ist da. Das PTC-Team prüft sie.",
"Din ansökan har kommit in. PTC-teamet granskar den.")
APPLY["Application not sent"] = R(
"Hindi naipadala ang aplikasyon","Wala napadala ang aplikasyon","Đơn chưa gửi được","Lamaran tidak terkirim","Demande non envoyée","Ombi halikutumwa","ማመልከቻው አልተላከም","Aplikasyon an pa voye",
"आवेदन नहीं भेजा गया","আবেদন পাঠানো হয়নি","आवेदन पठाइएन","درخواست نہیں بھیجی گئی","လျှောက်လွှာ မပို့ရသေးပါ","ពាក្យស្នើមិនបានផ្ញើ","ການສະໝັກບໍ່ໄດ້ສົ່ງ","ใบสมัครไม่ได้ส่ง",
"申请未发送","申請未發送","申し込みは送られませんでした","신청이 보내지지 않았습니다","Permohonan tidak dihantar","ཞུ་བ་མ་བཏང","الطلب لم يُرسل","Заявка не отправлена",
"Cererea nu a fost trimisă","A jelentkezés nem ment el","Пријавата не е испратена","Bewerbung nicht gesendet","Ansökan skickades inte")
APPLY["Email my application"] = R(
"I-email ang aplikasyon ko","I-email ang akong aplikasyon","Gửi đơn của tôi qua thư","Kirim lamaran saya lewat surel","Envoyer ma demande par courriel","Tuma ombi langu kwa barua pepe","ማመልከቻዬን በኢሜይል ላክ","Voye aplikasyon mwen nan imèl",
"मेरा आवेदन ईमेल करें","আমার আবেদন ইমেল করুন","मेरो आवेदन इमेल गर्नुहोस्","میری درخواست ای میل کریں","ကျွန်ုပ်၏လျှောက်လွှာကို အီးမေးလ်ပို့ပါ","ផ្ញើពាក្យស្នើរបស់ខ្ញុំតាមអ៊ីមែល","ສົ່ງການສະໝັກຂອງຂ້ອຍທາງອີເມວ","ส่งใบสมัครของฉันทางอีเมล",
"用电子邮件发送我的申请","用電子郵件發送我的申請","申し込みをメールで送る","내 신청을 이메일로 보내기","E-mel permohonan saya","ཞུ་བ་ངའི་ཡིག་འཕྲིན་གྱིས་གཏོང","أرسل طلبي بالبريد","Отправить заявку по почте",
"Trimite cererea mea prin e-mail","A jelentkezésem elküldése e-mailben","Испрати ја пријавата по е-пошта","Meine Bewerbung per E-Mail senden","Mejla min ansökan")
APPLY["Select"] = R(
"Pumili","Pilia","Chọn","Pilih","Choisir","Chagua","ምረጥ","Chwazi",
"चुनें","নির্বাচন করুন","छान्नुहोस्","منتخب کریں","ရွေးချယ်ပါ","ជ្រើស","ເລືອກ","เลือก",
"选择","選擇","選ぶ","선택","Pilih","འདེམས","اختر","Выбрать",
"Alegeți","Válasszon","Изберете","Wählen","Välj")

APPLY["Check the fields marked * and the consent box."] = R(
"Suriin ang mga patlang na may * at ang kahon ng pagsang-ayon.","Susiha ang mga natad nga adunay * ug ang kahon sa pagtugot.","Hãy kiểm tra các ô có dấu * và hộp đồng ý.","Periksa kolom bertanda * dan kotak persetujuan.","Vérifiez les champs marqués * et la case de consentement.","Kagua sehemu zenye * na kisanduku cha idhini.","* ያላቸውን ቦታዎች እና የስምምነት ሳጥኑን ይመልከቱ።","Tcheke chan ki make * ak bwat konsantman an.",
"* वाले स्थान और सहमति बॉक्स जाँचें।","* চিহ্নিত ঘর এবং সম্মতির বাক্স দেখুন।","* भएका ठाउँ र सहमति बाकस जाँच गर्नुहोस्।","* والے خانے اور رضامندی کا خانہ دیکھیں۔","* ပါသောနေရာနှင့် သဘောတူချက်အကွက်ကို စစ်ပါ။","ពិនិត្យប្រអប់មាន * និងប្រអប់យល់ព្រម។","ກວດຊ່ອງທີ່ມີ * ແລະກ່ອງຍອມຮັບ.","ตรวจช่องที่มี * และช่องยินยอม",
"请检查标有 * 的栏和同意框。","請檢查標有 * 的欄和同意框。","* の欄と同意の枠を確認してください。","* 표시된 칸과 동의 상자를 확인하십시오.","Semak medan bertanda * dan kotak persetujuan.","* ཡོད་པའི་ས་དང་ཁས་ལེན་གྱི་སྒྲོམ་ཞིབ།","راجعوا الحقول ذات * وصندوق الموافقة.","Проверьте поля со * и поле согласия.",
"Verificați câmpurile cu * și caseta de consimțământ.","Ellenőrizze a * mezőket és a hozzájárulás négyzetét.","Проверете ги полињата со * и полето за согласност.","Prüfen Sie die mit * markierten Felder und das Zustimmungsfeld.","Kontrollera fälten med * och samtyckesrutan.")
APPLY["Too many applications from this connection. Please wait a few minutes and try again."] = R(
"Masyadong maraming aplikasyon mula sa koneksyong ito. Maghintay ng ilang minuto at subukan muli.","Daghan kaayo ang aplikasyon gikan niini nga koneksyon. Paghulat ug pipila ka minuto ug sulayi pag-usab.","Quá nhiều đơn từ kết nối này. Hãy đợi vài phút rồi thử lại.","Terlalu banyak lamaran dari koneksi ini. Tunggu beberapa menit dan coba lagi.","Trop de demandes depuis cette connexion. Attendez quelques minutes et réessayez.","Maombi mengi sana kutoka muunganisho huu. Subiri dakika chache kisha jaribu tena.","ከዚህ ግንኙነት በጣም ብዙ ማመልከቻዎች። ጥቂት ደቂቃዎች ይጠብቁ እና እንደገና ይሞክሩ።","Twòp aplikasyon soti nan koneksyon sa a. Tann kèk minit epi eseye ankò.",
"इस कनेक्शन से बहुत अधिक आवेदन। कुछ मिनट रुककर फिर कोशिश करें।","এই সংযোগ থেকে অনেক বেশি আবেদন। কয়েক মিনিট অপেক্ষা করে আবার চেষ্টা করুন।","यो जडानबाट धेरै आवेदन। केही मिनेट पर्खेर फेरि प्रयास गर्नुहोस्।","اس رابطے سے بہت زیادہ درخواستیں۔ چند منٹ رک کر دوبارہ کوشش کریں۔","ဤချိတ်ဆက်မှုမှ လျှောက်လွှာအလွန်များသည်။ မိနစ်အနည်းငယ်စောင့်ပြီး ထပ်ကြိုးစားပါ။","មានពាក្យស្នើច្រើនពេកពីការតភ្ជាប់នេះ។ សូមរង់ចាំប៉ុន្មាននាទី ហើយព្យាយាមម្តងទៀត។","ມີການສະໝັກຫຼາຍເກີນໄປຈາກການເຊື່ອມນີ້. ລໍຖ້າສອງສາມນາທີແລ້ວລອງໃໝ່.",
"คำขอจากจุดเชื่อมนี้มากเกินไป รอสักครู่แล้วลองอีกครั้ง",
"此连接的申请过多。请等几分钟再试。","此連接的申請過多。請等幾分鐘再試。","この接続からの申し込みが多すぎます。数分待ってからもう一度。","이 연결에서 신청이 너무 많습니다. 몇 분 기다린 뒤 다시 시도하십시오.","Terlalu banyak permohonan dari sambungan ini. Tunggu beberapa minit dan cuba lagi.","འབྲེལ་མཐུད་འདི་ནས་ཞུ་བ་མང་དྲགས། སྐར་མ་ཁ་ཤས་སྒུག་ནས་བསྐྱར་དུ་ཚོད་ལྟ།","طلبات كثيرة من هذا الاتصال. انتظروا دقائق ثم أعيدوا المحاولة.","Слишком много заявок с этого соединения. Подождите несколько минут и попробуйте снова.",
"Prea multe cereri de pe această conexiune. Așteptați câteva minute și încercați din nou.","Túl sok jelentkezés erről a kapcsolatról. Várjon néhány percet, majd próbálja újra.","Премногу пријави од оваа врска. Почекајте неколку минути и обидете се повторно.","Zu viele Bewerbungen von dieser Verbindung. Warten Sie einige Minuten und versuchen Sie es erneut.","För många ansökningar från den här anslutningen. Vänta några minuter och försök igen.")
APPLY["The application could not be delivered. Please try again later."] = R(
"Hindi naihatid ang aplikasyon. Subukan muli mamaya.","Wala nadeliver ang aplikasyon. Sulayi pag-usab unya.","Không gửi được đơn. Hãy thử lại sau.","Lamaran tidak terkirim. Coba lagi nanti.","La demande n'a pas pu être remise. Réessayez plus tard.","Ombi halikuwasilishwa. Jaribu tena baadaye.","ማመልከቻው አልደረሰም። ቆይተው እንደገና ይሞክሩ።","Aplikasyon an pa rive. Eseye ankò pita.",
"आवेदन पहुँचाया नहीं जा सका। बाद में फिर कोशिश करें।","আবেদন পৌঁছানো যায়নি। পরে আবার চেষ্টা করুন।","आवेदन पुर्‍याउन सकिएन। पछि फेरि प्रयास गर्नुहोस्।","درخواست نہیں پہنچی۔ بعد میں دوبارہ کوشش کریں۔","လျှောက်လွှာ မရောက်နိုင်ပါ။ နောက်မှ ထပ်ကြိုးစားပါ။","ពាក្យស្នើមិនអាចបញ្ជូនបានទេ។ សូមព្យាយាមម្តងទៀតពេលក្រោយ។","ການສະໝັກສົ່ງບໍ່ຮອດ. ລອງໃໝ່ພາຍຫຼັງ.",
"ส่งใบสมัครไม่ถึง ลองอีกครั้งภายหลัง",
"申请未能送达。请稍后再试。","申請未能送達。請稍後再試。","申し込みを届けられませんでした。あとでもう一度。","신청을 전달하지 못했습니다. 나중에 다시 시도하십시오.","Permohonan tidak dapat dihantar. Cuba lagi kemudian.","ཞུ་བ་འབྱོར་མ་ཐུབ། ཅུང་ཙམ་ནས་བསྐྱར་དུ་ཚོད་ལྟ།","تعذر تسليم الطلب. حاولوا لاحقاً.","Заявку не удалось доставить. Попробуйте позже.",
"Cererea nu a putut fi livrată. Încercați mai târziu.","A jelentkezést nem sikerült kézbesíteni. Próbálja meg később.","Пријавата не можеше да се достави. Обидете се подоцна.","Die Bewerbung konnte nicht zugestellt werden. Versuchen Sie es später erneut.","Ansökan kunde inte levereras. Försök igen senare.")
APPLY["Thank you. Email is not turned on yet, so nothing was sent to PCG. Use Email my application to send the same copy from your email app."] = R(
"Salamat. Hindi pa naka-on ang email, kaya walang naipadala sa PCG. Gamitin ang I-email ang aplikasyon ko upang ipadala ang parehong kopya mula sa email app ninyo.",
"Salamat. Wala pa ma-on ang email, busa walay napadala sa PCG. Gamita ang I-email ang akong aplikasyon aron ipadala ang sama nga kopya gikan sa email app ninyo.",
"Cảm ơn. Thư chưa được bật, nên chưa gửi gì tới PCG. Dùng Gửi đơn của tôi qua thư để gửi cùng bản từ ứng dụng thư của bạn.",
"Terima kasih. Surel belum diaktifkan, jadi tidak ada yang terkirim ke PCG. Pakai Kirim lamaran saya lewat surel untuk mengirim salinan yang sama dari aplikasi surel Anda.",
"Merci. Le courriel n'est pas encore activé, donc rien n'a été envoyé à PCG. Utilisez Envoyer ma demande par courriel pour envoyer la même copie depuis votre application de courriel.",
"Asante. Barua pepe bado haijawashwa, kwa hiyo hakuna kilichotumwa kwa PCG. Tumia Tuma ombi langu kwa barua pepe kutuma nakala ile ile kutoka programu yako ya barua.",
"አመሰግናለሁ። ኢሜይል ገና አልበራም፣ ስለዚህ ወደ PCG ምንም አልተላከም። ተመሳሳዩን ቅጂ ከኢሜይል መተግበሪያዎ ለመላክ ማመልከቻዬን በኢሜይል ላክ ይጠቀሙ።",
"Mèsi. Imèl poko limen, kidonk pa gen anyen ki ale nan PCG. Sèvi ak Voye aplikasyon mwen nan imèl pou voye menm kopi a soti nan aplikasyon imèl ou.",
"धन्यवाद। ईमेल अभी चालू नहीं है, इसलिए PCG को कुछ नहीं गया। वही प्रति अपने ईमेल ऐप से भेजने के लिए मेरा आवेदन ईमेल करें का उपयोग करें।",
"ধন্যবাদ। ইমেল এখনও চালু নয়, তাই PCG-তে কিছু যায়নি। একই কপি আপনার ইমেল অ্যাপ থেকে পাঠাতে আমার আবেদন ইমেল করুন ব্যবহার করুন।",
"धन्यवाद। इमेल अझै खुलेको छैन, त्यसैले PCG मा केही पठाइएन। उही प्रति आफ्नो इमेल एपबाट पठाउन मेरो आवेदन इमेल गर्नुहोस् प्रयोग गर्नुहोस्।",
"شکریہ۔ ای میل ابھی چالو نہیں، اس لیے PCG کو کچھ نہیں گیا۔ وہی نقل اپنی ای میل ایپ سے بھیجنے کے لیے میری درخواست ای میل کریں استعمال کریں۔",
"ကျေးဇူးတင်ပါသည်။ အီးမေးလ် မဖွင့်ရသေးသဖြင့် PCG သို့ ဘာမှ မပို့ရပါ။ တူညီသောမိတ္တူကို သင့်အီးမေးလ်အက်ပ်မှ ပို့ရန် ကျွန်ုပ်၏လျှောက်လွှာကို အီးမေးလ်ပို့ပါ ကို သုံးပါ။",
"អរគុណ។ អ៊ីមែលមិនទាន់បើកទេ ដូច្នេះគ្មានអ្វីផ្ញើទៅ PCG ទេ។ ប្រើ ផ្ញើពាក្យស្នើរបស់ខ្ញុំតាមអ៊ីមែល ដើម្បីផ្ញើច្បាប់ដូចគ្នាពីកម្មវិធីអ៊ីមែលរបស់អ្នក។",
"ຂອບໃຈ. ອີເມວຍັງບໍ່ເປີດ, ສະນັ້ນບໍ່ມີຫຍັງສົ່ງໄປ PCG. ໃຊ້ ສົ່ງການສະໝັກຂອງຂ້ອຍທາງອີເມວ ເພື່ອສົ່ງສຳເນົາດຽວກັນຈາກແອັບອີເມວຂອງເຈົ້າ.",
"ขอบคุณ อีเมลยังไม่เปิด จึงไม่มีอะไรส่งไป PCG ใช้ ส่งใบสมัครของฉันทางอีเมล เพื่อส่งสำเนาเดียวกันจากแอปอีเมลของคุณ",
"谢谢。电子邮件尚未开启，所以没有发给 PCG。请用「用电子邮件发送我的申请」从你的邮件应用发送同一份。",
"謝謝。電子郵件尚未開啟，所以沒有發給 PCG。請用「用電子郵件發送我的申請」從你的郵件應用發送同一份。",
"ありがとうございます。メールはまだ有効ではないので、PCG には何も送られていません。同じ写しを自分のメールアプリから送るには「申し込みをメールで送る」を使ってください。",
"감사합니다. 이메일이 아직 켜지지 않아 PCG에 아무것도 보내지지 않았습니다. 같은 사본을 메일 앱에서 보내려면 내 신청을 이메일로 보내기를 사용하십시오.",
"Terima kasih. E-mel belum dihidupkan, jadi tiada apa dihantar kepada PCG. Guna E-mel permohonan saya untuk menghantar salinan yang sama dari aplikasi e-mel anda.",
"ཐུགས་རྗེ་ཆེ། ཡིག་འཕྲིན་ད་དུང་མ་ཕྱེ། དེས་ན PCG ལ་གང་ཡང་མ་བཏང། ཡིག་འཕྲིན་ཨེཔ་ནས་འདྲ་བ་གཏོང་བར ཞུ་བ་ངའི་ཡིག་འཕྲིན་གྱིས་གཏོང་སྤྱོད།",
"شكراً. البريد غير مفعّل بعد، فلم يُرسل شيء إلى PCG. استخدم أرسل طلبي بالبريد لإرسال النسخة نفسها من تطبيق بريدك.",
"Спасибо. Почта ещё не включена, поэтому в PCG ничего не ушло. Используйте «Отправить заявку по почте», чтобы послать ту же копию из почтового приложения.",
"Mulțumim. E-mailul nu este încă pornit, așa că nu s-a trimis nimic către PCG. Folosiți Trimite cererea mea prin e-mail pentru a trimite aceeași copie din aplicația de e-mail.",
"Köszönjük. Az e-mail még nincs bekapcsolva, ezért semmi nem ment a PCG-hez. Használja A jelentkezésem elküldése e-mailben lehetőséget, hogy ugyanazt a másolatot a levelezőjéből küldje.",
"Благодариме. Е-поштата сè уште не е вклучена, па ништо не е испратено до PCG. Користете Испрати ја пријавата по е-пошта за да ја испратите истата копија од вашата е-пошта.",
"Danke. E-Mail ist noch nicht eingeschaltet, daher ging nichts an PCG. Nutzen Sie Meine Bewerbung per E-Mail senden, um dieselbe Kopie aus Ihrer E-Mail-App zu senden.",
"Tack. E-post är inte påslagen ännu, så inget skickades till PCG. Använd Mejla min ansökan för att skicka samma kopia från din e-postapp.")
APPLY["Thank you. This was a test copy only. It did not go to the office. Use Email my application to send the same copy from your email app."] = R(
"Salamat. Kopya lamang ito para sa pagsubok. Hindi ito napunta sa opisina. Gamitin ang I-email ang aplikasyon ko upang ipadala ang parehong kopya mula sa email app ninyo.",
"Salamat. Kopya lamang kini sa pagsulay. Wala kini miabot sa opisina. Gamita ang I-email ang akong aplikasyon aron ipadala ang sama nga kopya gikan sa email app ninyo.",
"Cảm ơn. Đây chỉ là bản thử. Nó không tới văn phòng. Dùng Gửi đơn của tôi qua thư để gửi cùng bản từ ứng dụng thư của bạn.",
"Terima kasih. Ini hanya salinan uji. Tidak sampai ke kantor. Pakai Kirim lamaran saya lewat surel untuk mengirim salinan yang sama dari aplikasi surel Anda.",
"Merci. C'était seulement une copie d'essai. Elle n'est pas allée au bureau. Utilisez Envoyer ma demande par courriel pour envoyer la même copie depuis votre application de courriel.",
"Asante. Hii ilikuwa nakala ya majaribio tu. Haikufika ofisini. Tumia Tuma ombi langu kwa barua pepe kutuma nakala ile ile kutoka programu yako ya barua.",
"አመሰግናለሁ። ይህ የሙከራ ቅጂ ብቻ ነበር። ወደ ቢሮ አልሄደም። ተመሳሳዩን ቅጂ ከኢሜይል መተግበሪያዎ ለመላክ ማመልከቻዬን በኢሜይል ላክ ይጠቀሙ።",
"Mèsi. Sa a te yon kopi tès sèlman. Li pa ale nan biwo a. Sèvi ak Voye aplikasyon mwen nan imèl pou voye menm kopi a soti nan aplikasyon imèl ou.",
"धन्यवाद। यह केवल एक परीक्षण प्रति थी। यह कार्यालय नहीं पहुँची। वही प्रति अपने ईमेल ऐप से भेजने के लिए मेरा आवेदन ईमेल करें का उपयोग करें।",
"ধন্যবাদ। এটি শুধু একটি পরীক্ষার কপি ছিল। অফিসে যায়নি। একই কপি আপনার ইমেল অ্যাপ থেকে পাঠাতে আমার আবেদন ইমেল করুন ব্যবহার করুন।",
"धन्यवाद। यो केवल परीक्षण प्रति थियो। कार्यालयमा पुगेन। उही प्रति आफ्नो इमेल एपबाट पठाउन मेरो आवेदन इमेल गर्नुहोस् प्रयोग गर्नुहोस्।",
"شکریہ۔ یہ صرف آزمائشی نقل تھی۔ دفتر نہیں گئی۔ وہی نقل اپنی ای میل ایپ سے بھیجنے کے لیے میری درخواست ای میل کریں استعمال کریں۔",
"ကျေးဇူးတင်ပါသည်။ ဤသည် စမ်းသပ်မိတ္တူသာဖြစ်သည်။ ရုံးသို့ မရောက်ပါ။ တူညီသောမိတ္တူကို သင့်အီးမေးလ်အက်ပ်မှ ပို့ရန် ကျွန်ုပ်၏လျှောက်လွှာကို အီးမေးလ်ပို့ပါ ကို သုံးပါ။",
"អរគុណ។ នេះគ្រាន់តែជាច្បាប់សាកល្បង។ វាមិនទៅការិយាល័យទេ។ ប្រើ ផ្ញើពាក្យស្នើរបស់ខ្ញុំតាមអ៊ីមែល ដើម្បីផ្ញើច្បាប់ដូចគ្នាពីកម្មវិធីអ៊ីមែលរបស់អ្នក។",
"ຂອບໃຈ. ນີ້ແມ່ນສຳເນົາທົດສອບເທົ່ານັ້ນ. ມັນບໍ່ໄປຫ້ອງການ. ໃຊ້ ສົ່ງການສະໝັກຂອງຂ້ອຍທາງອີເມວ ເພື່ອສົ່ງສຳເນົາດຽວກັນຈາກແອັບອີເມວຂອງເຈົ້າ.",
"ขอบคุณ นี่เป็นสำเนาทดสอบเท่านั้น ไม่ได้ไปที่สำนักงาน ใช้ ส่งใบสมัครของฉันทางอีเมล เพื่อส่งสำเนาเดียวกันจากแอปอีเมลของคุณ",
"谢谢。这只是一份测试副本。它没有送到办公室。请用「用电子邮件发送我的申请」从你的邮件应用发送同一份。",
"謝謝。這只是一份測試副本。它沒有送到辦公室。請用「用電子郵件發送我的申請」從你的郵件應用發送同一份。",
"ありがとうございます。これは試験の写しだけで、事務所には届いていません。同じ写しを自分のメールアプリから送るには「申し込みをメールで送る」を使ってください。",
"감사합니다. 이것은 시험 사본일 뿐이며 사무실로 가지 않았습니다. 같은 사본을 메일 앱에서 보내려면 내 신청을 이메일로 보내기를 사용하십시오.",
"Terima kasih. Ini hanya salinan ujian. Ia tidak ke pejabat. Guna E-mel permohonan saya untuk menghantar salinan yang sama dari aplikasi e-mel anda.",
"ཐུགས་རྗེ་ཆེ། འདི་ཚོད་ལྟའི་འདྲ་བ་ཙམ་ཡིན། ཡིག་ཚང་ལ་མ་འབྱོར། ཡིག་འཕྲིན་ཨེཔ་ནས་འདྲ་བ་གཏོང་བར ཞུ་བ་ངའི་ཡིག་འཕྲིན་གྱིས་གཏོང་སྤྱོད།",
"شكراً. كانت هذه نسخة اختبار فقط. لم تصل إلى المكتب. استخدم أرسل طلبي بالبريد لإرسال النسخة نفسها من تطبيق بريدك.",
"Спасибо. Это была только пробная копия. Она не ушла в офис. Используйте «Отправить заявку по почте», чтобы послать ту же копию из почтового приложения.",
"Mulțumim. Aceasta a fost doar o copie de test. Nu a ajuns la birou. Folosiți Trimite cererea mea prin e-mail pentru a trimite aceeași copie din aplicația de e-mail.",
"Köszönjük. Ez csak egy próbamásolat volt. Nem jutott el az irodába. Használja A jelentkezésem elküldése e-mailben lehetőséget, hogy ugyanazt a másolatot a levelezőjéből küldje.",
"Благодариме. Ова беше само пробна копија. Не отиде во канцеларијата. Користете Испрати ја пријавата по е-пошта за да ја испратите истата копија од вашата е-пошта.",
"Danke. Das war nur eine Testkopie. Sie ging nicht ins Büro. Nutzen Sie Meine Bewerbung per E-Mail senden, um dieselbe Kopie aus Ihrer E-Mail-App zu senden.",
"Tack. Det här var bara en testkopia. Den gick inte till kontoret. Använd Mejla min ansökan för att skicka samma kopia från din e-postapp.")
APPLY["We could not send it automatically. Use Email my application to send the same copy from your email app."] = R(
"Hindi namin ito awtomatikong naipadala. Gamitin ang I-email ang aplikasyon ko upang ipadala ang parehong kopya mula sa email app ninyo.",
"Wala namo kini awtomatikong napadala. Gamita ang I-email ang akong aplikasyon aron ipadala ang sama nga kopya gikan sa email app ninyo.",
"Chúng tôi không gửi tự động được. Dùng Gửi đơn của tôi qua thư để gửi cùng bản từ ứng dụng thư của bạn.",
"Kami tidak dapat mengirimnya otomatis. Pakai Kirim lamaran saya lewat surel untuk mengirim salinan yang sama dari aplikasi surel Anda.",
"Nous n'avons pas pu l'envoyer automatiquement. Utilisez Envoyer ma demande par courriel pour envoyer la même copie depuis votre application de courriel.",
"Hatukuweza kuituma kiotomatiki. Tumia Tuma ombi langu kwa barua pepe kutuma nakala ile ile kutoka programu yako ya barua.",
"በራስ-ሰር መላክ አልቻልንም። ተመሳሳዩን ቅጂ ከኢሜይል መተግበሪያዎ ለመላክ ማመልከቻዬን በኢሜይል ላክ ይጠቀሙ።",
"Nou pa t kapab voye li otomatikman. Sèvi ak Voye aplikasyon mwen nan imèl pou voye menm kopi a soti nan aplikasyon imèl ou.",
"हम इसे अपने आप नहीं भेज सके। वही प्रति अपने ईमेल ऐप से भेजने के लिए मेरा आवेदन ईमेल करें का उपयोग करें।",
"আমরা এটি স্বয়ংক্রিয়ভাবে পাঠাতে পারিনি। একই কপি আপনার ইমেল অ্যাপ থেকে পাঠাতে আমার আবেদন ইমেল করুন ব্যবহার করুন।",
"हामी यसलाई स्वतः पठाउन सकेनौं। उही प्रति आफ्नो इमेल एपबाट पठाउन मेरो आवेदन इमेल गर्नुहोस् प्रयोग गर्नुहोस्।",
"ہم اسے خود بخود نہیں بھیج سکے۔ وہی نقل اپنی ای میل ایپ سے بھیجنے کے لیے میری درخواست ای میل کریں استعمال کریں۔",
"အလိုအလျောက် မပို့နိုင်ပါ။ တူညီသောမိတ္တူကို သင့်အီးမေးလ်အက်ပ်မှ ပို့ရန် ကျွန်ုပ်၏လျှောက်လွှာကို အီးမေးလ်ပို့ပါ ကို သုံးပါ။",
"យើងមិនអាចផ្ញើវាដោយស្វ័យប្រវត្តិបានទេ។ ប្រើ ផ្ញើពាក្យស្នើរបស់ខ្ញុំតាមអ៊ីមែល ដើម្បីផ្ញើច្បាប់ដូចគ្នាពីកម្មវិធីអ៊ីមែលរបស់អ្នក។",
"ພວກເຮົາສົ່ງອັດຕະໂນມັດບໍ່ໄດ້. ໃຊ້ ສົ່ງການສະໝັກຂອງຂ້ອຍທາງອີເມວ ເພື່ອສົ່ງສຳເນົາດຽວກັນຈາກແອັບອີເມວຂອງເຈົ້າ.",
"เราส่งอัตโนมัติไม่ได้ ใช้ ส่งใบสมัครของฉันทางอีเมล เพื่อส่งสำเนาเดียวกันจากแอปอีเมลของคุณ",
"我们无法自动发送。请用「用电子邮件发送我的申请」从你的邮件应用发送同一份。",
"我們無法自動發送。請用「用電子郵件發送我的申請」從你的郵件應用發送同一份。",
"自動では送れませんでした。同じ写しを自分のメールアプリから送るには「申し込みをメールで送る」を使ってください。",
"자동으로 보내지 못했습니다. 같은 사본을 메일 앱에서 보내려면 내 신청을 이메일로 보내기를 사용하십시오.",
"Kami tidak dapat menghantarnya secara automatik. Guna E-mel permohonan saya untuk menghantar salinan yang sama dari aplikasi e-mel anda.",
"རང་འགུལ་གྱིས་གཏོང་མ་ཐུབ། ཡིག་འཕྲིན་ཨེཔ་ནས་འདྲ་བ་གཏོང་བར ཞུ་བ་ངའི་ཡིག་འཕྲིན་གྱིས་གཏོང་སྤྱོད།",
"لم نتمكن من إرساله تلقائياً. استخدم أرسل طلبي بالبريد لإرسال النسخة نفسها من تطبيق بريدك.",
"Мы не смогли отправить её автоматически. Используйте «Отправить заявку по почте», чтобы послать ту же копию из почтового приложения.",
"Nu am putut-o trimite automat. Folosiți Trimite cererea mea prin e-mail pentru a trimite aceeași copie din aplicația de e-mail.",
"Nem tudtuk automatikusan elküldeni. Használja A jelentkezésem elküldése e-mailben lehetőséget, hogy ugyanazt a másolatot a levelezőjéből küldje.",
"Не можевме да ја испратиме автоматски. Користете Испрати ја пријавата по е-пошта за да ја испратите истата копија од вашата е-пошта.",
"Wir konnten sie nicht automatisch senden. Nutzen Sie Meine Bewerbung per E-Mail senden, um dieselbe Kopie aus Ihrer E-Mail-App zu senden.",
"Vi kunde inte skicka den automatiskt. Använd Mejla min ansökan för att skicka samma kopia från din e-postapp.")
