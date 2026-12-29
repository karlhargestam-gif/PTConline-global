"""Filipino, Cebuano, Vietnamese, and Indonesian copy for the edition pages.

Coaching offers are not translated. Those lines become the visit note.
"""

VISIT = {
    "fil": {
        "label": "Humingi ng pagbisita",
        "before": "Magsimula sa pagsasanay ",
        "here": "dito",
        "after": ". Kapag handa na ang inyong iglesya, tipunin ninyo ang inyong mga pastor at magtanong sa amin tungkol sa pagbisita. Nakasalalay ang pagbisita sa panahon ng aming pangkat.",
    },
    "ceb": {
        "label": "Pangayo ug pagbisita",
        "before": "Sugdi ang pagbansay ",
        "here": "dinhi",
        "after": ". Kung andam na ang inyong iglesya, tiguma ang inyong mga pastor ug pangutana kami bahin sa pagbisita. Ang pagbisita nagdepende sa panahon sa among grupo.",
    },
    "vi": {
        "label": "Xin một chuyến thăm",
        "before": "Hãy bắt đầu với khóa học ",
        "here": "tại đây",
        "after": ". Khi hội thánh sẵn sàng, hãy tập hợp các mục sư và hỏi chúng tôi về một chuyến thăm. Chuyến thăm tùy thuộc vào thời gian của nhóm chúng tôi.",
    },
    "id": {
        "label": "Minta kunjungan",
        "before": "Mulailah dengan pelatihan ",
        "here": "di sini",
        "after": ". Ketika gereja Anda siap, kumpulkan para pendeta dan tanyakan kepada kami tentang kunjungan. Kunjungan bergantung pada waktu tim kami.",
    },
}

FROM_ES = {
    "fil": {
        "Esa página está en inglés.": "Nasa Ingles ang pahinang iyon.",
        "Trio 12 © 2025 Noel E. Galvez (pastor Ian), Ekklesia Worldwide Publishing House. Compartido con permiso. Ekklesia da permiso pleno para traducirlo.": "Trio 12 © 2025 Noel E. Galvez (Pastor Ian), Ekklesia Worldwide Publishing House. Ibinahagi nang may pahintulot. Binibigyan ng Ekklesia ng buong pahintulot na isalin ito.",
    },
    "ceb": {
        "Esa página está en inglés.": "Anaa sa English kana nga panid.",
        "Trio 12 © 2025 Noel E. Galvez (pastor Ian), Ekklesia Worldwide Publishing House. Compartido con permiso. Ekklesia da permiso pleno para traducirlo.": "Trio 12 © 2025 Noel E. Galvez (Pastor Ian), Ekklesia Worldwide Publishing House. Gipaambit uban sa pagtugot. Ang Ekklesia naghatag ug bug-os nga pagtugot sa paghubad niini.",
    },
    "vi": {
        "Esa página está en inglés.": "Trang đó bằng tiếng Anh.",
        "Trio 12 © 2025 Noel E. Galvez (pastor Ian), Ekklesia Worldwide Publishing House. Compartido con permiso. Ekklesia da permiso pleno para traducirlo.": "Trio 12 © 2025 Noel E. Galvez (Pastor Ian), Ekklesia Worldwide Publishing House. Được chia sẻ với sự cho phép. Ekklesia cho phép dịch toàn bộ.",
    },
    "id": {
        "Esa página está en inglés.": "Halaman itu dalam bahasa Inggris.",
        "Trio 12 © 2025 Noel E. Galvez (pastor Ian), Ekklesia Worldwide Publishing House. Compartido con permiso. Ekklesia da permiso pleno para traducirlo.": "Trio 12 © 2025 Noel E. Galvez (Pastor Ian), Ekklesia Worldwide Publishing House. Dibagikan dengan izin. Ekklesia memberi izin penuh untuk menerjemahkannya.",
    },
}


def _rows():
    # en, fil, ceb, vi, id
    return [
        ("Skip to content", "Lumaktaw sa nilalaman", "Laktawi ngadto sa sulod", "Chuyển tới nội dung", "Langsung ke isi"),
        ("Primary", "Pangunahin", "Pangunang menu", "Chính", "Utama"),
        ("City", "Lungsod", "Dakbayan", "Thành phố", "Kota"),
        ("Pentecostal Theological Consortium (PTC)", "Pentecostal Theological Consortium (PTC)", "Pentecostal Theological Consortium (PTC)", "Pentecostal Theological Consortium (PTC)", "Pentecostal Theological Consortium (PTC)"),
        ("PCG flame", "Alab ng PCG", "Siga sa PCG", "Ngọn lửa PCG", "Nyala PCG"),
        ("Home", "Tahanan", "Sinugdanan", "Trang chủ", "Beranda"),
        ("Courses", "Mga kurso", "Mga kurso", "Các khóa học", "Kursus"),
        ("About", "Tungkol", "Mahitungod", "Giới thiệu", "Tentang"),
        ("How to enroll", "Paano magpatala", "Unsaon pagpalista", "Cách ghi danh", "Cara mendaftar"),
        ("Contact", "Makipag-ugnayan", "Pakig-uban", "Liên hệ", "Kontak"),
        ("Submit a course", "Magsumite ng kurso", "Isumite ang kurso", "Gửi một khóa học", "Kirim kursus"),
        ("Resources", "Mga sanggunian", "Mga kapanguhaan", "Tài nguyên", "Sumber"),
        ("Disciples Making Disciples", "Mga alagad na gumagawa ng mga alagad", "Mga tinun-an nga nagbuhat ug mga tinun-an", "Môn đồ làm môn đồ", "Murid yang memuridkan"),
        ("Short-hand Gospel", "Short-hand Gospel", "Short-hand Gospel", "Short-hand Gospel", "Short-hand Gospel"),
        ("CQ journey", "CQ journey", "CQ journey", "CQ journey", "CQ journey"),
        ("God's Story", "Ang Kuwento ng Diyos", "Ang Sugilanon sa Dios", "Câu chuyện của Đức Chúa Trời", "Kisah Allah"),
        ("Contributed by", "Inambag ni", "Giamot ni", "Đóng góp bởi", "Kontribusi dari"),
        ("Licence", "Lisensya", "Lisensya", "Giấy phép", "Lisensi"),
        ("Used with permission (PTC licence)", "Ginamit nang may pahintulot (lisensya ng PTC)", "Gigamit uban sa pagtugot (lisensya sa PTC)", "Dùng với sự cho phép (giấy phép PTC)", "Dipakai dengan izin (lisensi PTC)"),
        ("Pentecostal Theological Consortium", "Pentecostal Theological Consortium", "Pentecostal Theological Consortium", "Pentecostal Theological Consortium", "Pentecostal Theological Consortium"),
        ("Courses offered to PTC by churches, teachers and partners, local to global.", "Mga kursong iniaalok sa PTC ng mga iglesya, guro, at kasama, mula sa lokal tungo sa malawak.", "Mga kurso nga gitanyag sa PTC sa mga iglesya, magtutudlo, ug kauban, gikan sa lokal ngadto sa halapad.", "Các khóa học các hội thánh, giáo viên và đối tác dâng cho PTC, từ nơi mình đến nơi xa.", "Kursus yang ditawarkan kepada PTC oleh gereja, pengajar, dan mitra, dari tempat sendiri ke tempat yang jauh."),
        ("Privacy", "Pribadong paalala", "Pribasiya", "Riêng tư", "Privasi"),
        ("Terms", "Mga tuntunin", "Mga lagda", "Điều khoản", "Ketentuan"),
        ("Copyright", "Karapatang-ari", "Katungod sa pagpanag-iya", "Bản quyền", "Hak cipta"),
        ("PCG Global Missions", "PCG Global Missions", "PCG Global Missions", "PCG Global Missions", "PCG Global Missions"),
        ("Get the PCG Mission app", "Kunin ang PCG Mission app", "Kuhaa ang PCG Mission app", "Tải ứng dụng PCG Mission", "Dapatkan aplikasi PCG Mission"),
        ("A free app for churches: discipleship and mission school tracks, How to Pray, a Soul Winning guide, testimonies, and links to PTC courses.",
         "Libreng app para sa mga iglesya: mga landas ng pagdidisipulo at mission school, Paano Manalangin, gabay sa pananalo ng kaluluwa, mga patotoo, at mga link sa mga kurso ng PTC.",
         "Libre nga app alang sa mga iglesya: mga dalan sa pagdisipulo ug mission school, Unsaon Pag-ampo, giya sa pagdaog ug kalag, mga testimonya, ug mga link sa mga kurso sa PTC.",
         "Ứng dụng miễn phí cho hội thánh: các lối môn đồ hóa và trường truyền giáo, Cách cầu nguyện, hướng dẫn dẫn người về với Chúa, lời chứng, và liên kết tới các khóa học PTC.",
         "Aplikasi gratis untuk gereja: jalur pemuridan dan sekolah misi, Cara Berdoa, panduan memenangkan jiwa, kesaksian, dan tautan ke kursus PTC."),
        ("US Home", "Tahanan sa US", "Balay sa US", "Trang chủ Hoa Kỳ", "Beranda AS"),
        ("Global Missions", "Pandaigdigang misyon", "Misyon sa tibuok kalibutan", "Sứ mạng toàn cầu", "Misi sedunia"),
        ("Portal sign-in", "Pag-sign in sa portal", "Pag-sign in sa portal", "Đăng nhập cổng", "Masuk portal"),
        ("Official sites of the Pentecostal Church of God", "Mga opisyal na site ng Pentecostal Church of God", "Opisyal nga mga site sa Pentecostal Church of God", "Các trang chính thức của Pentecostal Church of God", "Situs resmi Pentecostal Church of God"),
        ("A school of the Pentecostal Church of God", "Isang paaralan ng Pentecostal Church of God", "Usa ka eskwelahan sa Pentecostal Church of God", "Một trường của Pentecostal Church of God", "Sekolah dari Pentecostal Church of God"),
        ("Hosted by the Pentecostal Church of God", "Pinangangasiwaan ng Pentecostal Church of God", "Gi-host sa Pentecostal Church of God", "Được Pentecostal Church of God tiếp đón", "Diselenggarakan oleh Pentecostal Church of God"),
        ("Open this course in Canvas", "Buksan ang kursong ito sa Canvas", "Ablihi kini nga kurso sa Canvas", "Mở khóa học này trong Canvas", "Buka kursus ini di Canvas"),
        ("Apply to PTC", "Mag-apply sa PTC", "Pag-aplay sa PTC", "Nộp đơn cho PTC", "Daftar ke PTC"),
        ("Apply to PTC as a college, a country, a school, or a student.", "Mag-apply sa PTC bilang kolehiyo, bansa, paaralan, o estudyante.", "Pag-aplay sa PTC isip kolehiyo, nasud, eskwelahan, o estudyante.", "Nộp đơn cho PTC với tư cách trường, quốc gia, lớp học, hoặc học viên.", "Daftar ke PTC sebagai kampus, negara, sekolah, atau siswa."),
        ("Start the course, self-paced, no login", "Simulan ang kurso, sa sariling bilis, walang login", "Sugdi ang kurso, sa kaugalingong lakang, walay login", "Bắt đầu khóa học, theo nhịp của bạn, không cần đăng nhập", "Mulai kursus, sesuai ritme Anda, tanpa masuk"),
        ("Start course", "Simulan ang kurso", "Sugdi ang kurso", "Bắt đầu khóa học", "Mulai kursus"),
        ("Continue where you left off", "Ipagpatuloy kung saan ka tumigil", "Ipadayon kung asa ka mihunong", "Tiếp tục từ chỗ bạn dừng", "Lanjutkan dari tempat Anda berhenti"),
        ("Take the course", "Kunin ang kurso", "Kuhaa ang kurso", "Học khóa này", "Ikuti kursus"),
        ("Join a live, teacher-led cohort in Canvas (Zoom or online classes, discussion, assignments, certificate)", "Sumali sa isang live na grupo na may guro sa Canvas (klase sa Zoom o online, talakayan, gawain, sertipiko)", "Apil sa usa ka live nga grupo nga adunay magtutudlo sa Canvas (klase sa Zoom o online, diskusyon, buluhaton, sertipiko)", "Tham gia một nhóm trực tiếp có giáo viên trong Canvas (lớp Zoom hoặc trực tuyến, thảo luận, bài tập, chứng chỉ)", "Ikut kelompok langsung dengan pengajar di Canvas (kelas Zoom atau daring, diskusi, tugas, sertifikat)"),
        ("This page is the self-paced course. Watch and read here, with no login.", "Ang pahinang ito ang kurso sa sariling bilis. Manood at magbasa rito, walang login.", "Kini nga panid mao ang kurso sa kaugalingong lakang. Tan-awa ug basaha dinhi, walay login.", "Trang này là khóa học theo nhịp của bạn. Xem và đọc tại đây, không cần đăng nhập.", "Halaman ini adalah kursus sesuai ritme Anda. Tonton dan baca di sini, tanpa masuk."),
        ("Optional. Canvas is for a live, teacher-led class on Zoom or online. This website is the self-paced course. Create a Canvas Lite account, choose Student, and enter the join code from ", "Opsyonal. Ang Canvas ay para sa live na klase na may guro sa Zoom o online. Ang website na ito ang kurso sa sariling bilis. Gumawa ng Canvas Lite account, piliin ang Student, at ilagay ang join code mula sa ", "Opsyonal. Ang Canvas alang sa live nga klase nga adunay magtutudlo sa Zoom o online. Kini nga website mao ang kurso sa kaugalingong lakang. Paghimo ug Canvas Lite account, pilia ang Student, ug isulod ang join code gikan sa ", "Không bắt buộc. Canvas dành cho lớp trực tiếp có giáo viên trên Zoom hoặc trực tuyến. Website này là khóa học theo nhịp của bạn. Tạo tài khoản Canvas Lite, chọn Student, và nhập mã tham gia từ ", "Opsional. Canvas untuk kelas langsung dengan pengajar di Zoom atau daring. Situs ini adalah kursus sesuai ritme Anda. Buat akun Canvas Lite, pilih Student, dan masukkan kode gabung dari "),
        (".", ".", ".", ".", "."),
        ("Live cohorts open once at least 10 students sign up. ", "Bubukas ang live na grupo kapag may hindi bababa sa 10 estudyanteng nag-sign up. ", "Moabli ang live nga grupo kung adunay labing menos 10 ka estudyante nga mopirma. ", "Nhóm trực tiếp mở khi có ít nhất 10 học viên ghi danh. ", "Kelompok langsung dibuka setelah sedikitnya 10 siswa mendaftar. "),
        ("Join the interest list", "Sumali sa listahan ng interes", "Apil sa lista sa interes", "Vào danh sách quan tâm", "Masuk daftar minat"),
        (" and we'll let you know when yours starts.", " at ipapaalam namin kapag nagsimula ang inyo.", " ug ipahibalo namo kung magsugod na ang inyo.", " và chúng tôi sẽ báo khi nhóm của bạn bắt đầu.", " dan kami akan memberi tahu saat kelompok Anda mulai."),
        ("Join code", "Join code", "Join code", "Mã tham gia", "Kode gabung"),
        ("Open the course, self-paced, no login", "Buksan ang kurso, sa sariling bilis, walang login", "Ablihi ang kurso, sa kaugalingong lakang, walay login", "Mở khóa học, theo nhịp của bạn, không cần đăng nhập", "Buka kursus, sesuai ritme Anda, tanpa masuk"),
        ("Move through the course", "Lumaktaw sa mga bahagi ng kurso", "Lihok sa mga bahin sa kurso", "Đi qua các phần của khóa học", "Bergerak di dalam kursus"),
        ("Previous and next", "Nakaraan at susunod", "Miagi ug sunod", "Trước và sau", "Sebelumnya dan berikutnya"),
        ("Previous", "Nakaraan", "Miagi", "Trước", "Sebelumnya"),
        ("Next", "Susunod", "Sunod", "Sau", "Berikutnya"),
        ("On this page", "Sa pahinang ito", "Niini nga panid", "Trên trang này", "Di halaman ini"),
        ("submit this in the live, teacher-led class.", "ipasa ito sa live na klase na may guro.", "isumite kini sa live nga klase nga adunay magtutudlo.", "nộp phần này trong lớp trực tiếp có giáo viên.", "serahkan ini di kelas langsung dengan pengajar."),
        ("discuss this in the live, teacher-led class.", "pag-usapan ito sa live na klase na may guro.", "hisguti kini sa live nga klase nga adunay magtutudlo.", "thảo luận phần này trong lớp trực tiếp có giáo viên.", "bahas ini di kelas langsung dengan pengajar."),
        ("This item is not posted as a file on this page.", "Hindi nakalagay ang item na ito bilang file sa pahinang ito.", "Wala kini nga butang nga gipatik isip file niini nga panid.", "Mục này không được đăng thành tệp trên trang này.", "Butir ini tidak dipasang sebagai berkas di halaman ini."),
        ("How enrollment works", "Paano gumagana ang pagpapatala", "Giunsa paglihok ang pagpalista", "Cách ghi danh hoạt động", "Cara pendaftaran bekerja"),
        ("Apply at Messenger College", "Mag-apply sa Messenger College", "Pag-aplay sa Messenger College", "Nộp đơn tại Messenger College", "Daftar di Messenger College"),
        ("Apply for certificate or enrollment", "Mag-apply para sa sertipiko o pagpapatala", "Pag-aplay alang sa sertipiko o pagpalista", "Nộp đơn xin chứng chỉ hoặc ghi danh", "Daftar untuk sertifikat atau pendaftaran"),
        ("Provider", "Tagapagbigay", "Tighatag", "Đơn vị cung cấp", "Penyedia"),
        ("Length", "Haba", "Gidugayon", "Độ dài", "Lama"),
        ("Teaching language", "Wika ng pagtuturo", "Pinulongan sa pagtudlo", "Ngôn ngữ giảng dạy", "Bahasa pengajaran"),
        ("Level", "Antas", "Ang-ang", "Mức", "Tingkat"),
        ("weeks", "linggo", "ka semana", "tuần", "minggu"),
        ("Week", "Linggo", "Semana", "Tuần", "Minggu"),
        ("Locked", "Nakakandado", "Naka-lock", "Đã khóa", "Terkunci"),
        ("Unavailable", "Hindi magagamit", "Dili magamit", "Không có", "Tidak tersedia"),
        ("Not posted on this site.", "Hindi nakalagay sa site na ito.", "Wala gipatik niini nga site.", "Không đăng trên site này.", "Tidak dipasang di situs ini."),
        ("In Canvas", "Sa Canvas", "Sa Canvas", "Trong Canvas", "Di Canvas"),
        ("No files for this section are posted on this site.", "Walang file ng bahaging ito na nakalagay sa site na ito.", "Walay file niini nga bahin nga gipatik niini nga site.", "Không có tệp của phần này trên site này.", "Tidak ada berkas bagian ini di situs ini."),
        ("Mission One Eleven", "Mission One Eleven", "Mission One Eleven", "Mission One Eleven", "Mission One Eleven"),
        ("Messenger College", "Messenger College", "Messenger College", "Messenger College", "Messenger College"),
        ("Related links", "Kaugnay na mga link", "May kalabutan nga mga link", "Liên kết liên quan", "Tautan terkait"),
        ("PTC is the training and education path of PCG Global Missions. Degrees: Messenger College.", "Ang PTC ang landas ng pagsasanay at edukasyon ng PCG Global Missions. Mga degree: Messenger College.", "Ang PTC mao ang dalan sa pagbansay ug edukasyon sa PCG Global Missions. Mga degree: Messenger College.", "PTC là đường đào tạo và giáo dục của PCG Global Missions. Bằng cấp: Messenger College.", "PTC adalah jalur pelatihan dan pendidikan PCG Global Missions. Gelar: Messenger College."),
        ("Pentecostal Theological Consortium (PTC) is an initiative of PCG Global Missions, Pentecostal Church of God.", "Ang Pentecostal Theological Consortium (PTC) ay isang inisyatiba ng PCG Global Missions, Pentecostal Church of God.", "Ang Pentecostal Theological Consortium (PTC) usa ka inisyatiba sa PCG Global Missions, Pentecostal Church of God.", "Pentecostal Theological Consortium (PTC) là một sáng kiến của PCG Global Missions, Pentecostal Church of God.", "Pentecostal Theological Consortium (PTC) adalah prakarsa PCG Global Missions, Pentecostal Church of God."),
        ("A Pentecostal worship gathering", "Isang pagtitipon ng pagsamba na Pentecostal", "Usa ka tigom sa pagsimba nga Pentecostal", "Một buổi nhóm thờ phượng Ngũ Tuần", "Ibadah Pentakosta"),
        ("Locked regionally pending articulation or partnership agreement", "Nakakandado ayon sa rehiyon habang hinihintay ang kasunduan", "Naka-lock sumala sa rehiyon samtang naghulat sa kasabutan", "Khóa theo vùng trong khi chờ thỏa thuận", "Terkunci menurut wilayah sambil menunggu kesepakatan"),
        ("Mission One Eleven courses are open to watch and study. Messenger College courses are listed as overviews until an agreement is in place.", "Bukas ang mga kurso ng Mission One Eleven para panoorin at pag-aralan. Ang mga kurso ng Messenger College ay nakalista bilang buod hanggang may kasunduan.", "Abli ang mga kurso sa Mission One Eleven aron tan-awon ug tun-an. Ang mga kurso sa Messenger College gilista isip kinatibuk-an hangtod adunay kasabutan.", "Các khóa học Mission One Eleven mở để xem và học. Các khóa học Messenger College được liệt kê như phần tóm tắt cho đến khi có thỏa thuận.", "Kursus Mission One Eleven terbuka untuk ditonton dan dipelajari. Kursus Messenger College dicantum sebagai ikhtisar sampai ada kesepakatan."),
        ("Seven open courses, from missiology through the practicum and the Level 2 track.", "Pitong bukas na kurso, mula sa missiology hanggang sa practicum at sa Level 2.", "Pito ka abli nga kurso, gikan sa missiology hangtod sa practicum ug sa Level 2.", "Bảy khóa học mở, từ missiology đến thực tập và lộ trình Level 2.", "Tujuh kursus terbuka, dari missiologi sampai praktikum dan jalur Level 2."),
        ("These courses are open courseware. Mission One Eleven handles its certificate and enrollment pathway separately. Start each course on this site, self-paced, with no login. Canvas is an optional live, teacher-led class on Zoom or online, with discussion, assignments and a certificate.", "Bukas na kurso ang mga ito. Hiwalay na pinangangasiwaan ng Mission One Eleven ang sertipiko at pagpapatala. Simulan ang bawat kurso sa site na ito, sa sariling bilis, walang login. Ang Canvas ay opsyonal na live na klase na may guro sa Zoom o online, na may talakayan, gawain, at sertipiko.", "Abli nga kurso kini. Gilain nga gidumala sa Mission One Eleven ang sertipiko ug pagpalista. Sugdi ang matag kurso niini nga site, sa kaugalingong lakang, walay login. Ang Canvas opsyonal nga live nga klase nga adunay magtutudlo sa Zoom o online, uban sa diskusyon, buluhaton, ug sertipiko.", "Đây là học liệu mở. Mission One Eleven lo phần chứng chỉ và ghi danh riêng. Bắt đầu mỗi khóa học trên site này, theo nhịp của bạn, không cần đăng nhập. Canvas là lớp trực tiếp tùy chọn, có giáo viên, trên Zoom hoặc trực tuyến, với thảo luận, bài tập và chứng chỉ.", "Ini materi terbuka. Mission One Eleven mengurus sertifikat dan pendaftaran secara terpisah. Mulai tiap kursus di situs ini, sesuai ritme Anda, tanpa masuk. Canvas adalah kelas langsung yang tidak wajib, dengan pengajar, di Zoom atau daring, dengan diskusi, tugas, dan sertifikat."),
        ("College courses are listed here with a lock badge. This site publishes the overview only.", "Ang mga kurso ng kolehiyo ay nakalista rito na may marka ng kandado. Ang buod lamang ang inilalathala ng site na ito.", "Ang mga kurso sa kolehiyo gilista dinhi uban sa marka sa kandado. Ang kinatibuk-an ra ang gipatik niini nga site.", "Các khóa học đại học được liệt kê ở đây với dấu khóa. Site này chỉ đăng phần tóm tắt.", "Kursus kampus dicantum di sini dengan tanda kunci. Situs ini hanya menerbitkan ikhtisar."),
        ("Credit courses stay with Messenger College. Each card on this page is an overview. Full materials are not published here.", "Ang mga kursong may credit ay nananatili sa Messenger College. Bawat kard sa pahinang ito ay buod. Hindi inilalathala rito ang buong materyales.", "Ang mga kurso nga adunay credit magpabilin sa Messenger College. Ang matag kard niini nga panid kinatibuk-an. Wala gipatik dinhi ang tibuok nga materyales.", "Các khóa học có tín chỉ ở lại Messenger College. Mỗi thẻ trên trang này là phần tóm tắt. Tài liệu đầy đủ không đăng ở đây.", "Kursus ber kredit tetap di Messenger College. Setiap kartu di halaman ini adalah ikhtisar. Bahan lengkap tidak diterbitkan di sini."),
        ("Overview", "Buod", "Kinatibuk-an", "Tóm tắt", "Ikhtisar"),
        ("Video", "Bidyo", "Bidyo", "Video", "Video"),
        ("Reading", "Babasahin", "Basahon", "Bài đọc", "Bacaan"),
        ("Workbook", "Workbook", "Workbook", "Sổ bài tập", "Buku kerja"),
        ("Lecture slides", "Mga slide ng lektura", "Mga slide sa leksyon", "Slide bài giảng", "Slide kuliah"),
        ("Assignment", "Gawain", "Buluhaton", "Bài tập", "Tugas"),
        ("Discussion", "Talakayan", "Diskusyon", "Thảo luận", "Diskusi"),
        ("Quiz", "Pagsusulit", "Pagsulay", "Bài kiểm tra", "Kuis"),
        ("Syllabus", "Silabus", "Silabus", "Đề cương", "Silabus"),
        ("Attachment", "Kalakip", "Gilakip", "Tệp đính kèm", "Lampiran"),
        ("Note", "Tala", "Tala", "Ghi chú", "Catatan"),
        ("Start a Mission School", "Magsimula ng Mission School", "Sugdi ang Mission School", "Bắt đầu một Mission School", "Mulai Mission School"),
        ("Sign up as school leader", "Mag-sign up bilang lider ng paaralan", "Mag-sign up isip lider sa eskwelahan", "Ghi danh với tư cách người dẫn trường", "Daftar sebagai pemimpin sekolah"),
        ("The school leader signs up and then shares the join link with students.", "Ang lider ng paaralan ang mag-sign up, at ibabahagi ang join link sa mga estudyante.", "Ang lider sa eskwelahan mag-sign up, unya ipaambit ang join link sa mga estudyante.", "Người dẫn trường ghi danh, rồi chia sẻ liên kết tham gia với học viên.", "Pemimpin sekolah mendaftar, lalu membagikan tautan bergabung kepada siswa."),
        ("Ask for a visit", "Humingi ng pagbisita", "Pangayo ug pagbisita", "Xin một chuyến thăm", "Minta kunjungan"),
        ("ask us about a visit", "humingi sa amin ng pagbisita", "pangutana kami bahin sa pagbisita", "hỏi chúng tôi về một chuyến thăm", "tanyakan kepada kami tentang kunjungan"),
        ("cultural intelligence journey", "CQ journey", "CQ journey", "hành trình CQ", "perjalanan CQ"),
        ("Start with the training here, including the cultural intelligence journey. When your church is ready, gather your pastors and ask us about a visit. Visits depend on our team's availability.",
         "Magsimula sa pagsasanay dito, kasama ang CQ journey. Kapag handa na ang inyong iglesya, tipunin ninyo ang inyong mga pastor at humingi sa amin ng pagbisita. Nakasalalay ang pagbisita sa panahon ng aming pangkat.",
         "Sugdi ang pagbansay dinhi, lakip ang CQ journey. Kung andam na ang inyong iglesya, tiguma ang inyong mga pastor ug pangutana kami bahin sa pagbisita. Ang pagbisita nagdepende sa panahon sa among grupo.",
         "Hãy bắt đầu với khóa học tại đây, kể cả hành trình CQ. Khi hội thánh sẵn sàng, hãy tập hợp các mục sư và hỏi chúng tôi về một chuyến thăm. Chuyến thăm tùy thuộc vào thời gian của nhóm chúng tôi.",
         "Mulailah dengan pelatihan di sini, termasuk perjalanan CQ. Ketika gereja Anda siap, kumpulkan para pendeta dan tanyakan kepada kami tentang kunjungan. Kunjungan bergantung pada waktu tim kami."),
        ("Start with the training here. When your church is ready, gather your pastors and ask us about a visit. Visits depend on our team's availability.",
         "Magsimula sa pagsasanay dito. Kapag handa na ang inyong iglesya, tipunin ninyo ang inyong mga pastor at humingi sa amin ng pagbisita. Nakasalalay ang pagbisita sa panahon ng aming pangkat.",
         "Sugdi ang pagbansay dinhi. Kung andam na ang inyong iglesya, tiguma ang inyong mga pastor ug pangutana kami bahin sa pagbisita. Ang pagbisita nagdepende sa panahon sa among grupo.",
         "Hãy bắt đầu với khóa học tại đây. Khi hội thánh sẵn sàng, hãy tập hợp các mục sư và hỏi chúng tôi về một chuyến thăm. Chuyến thăm tùy thuộc vào thời gian của nhóm chúng tôi.",
         "Mulailah dengan pelatihan di sini. Ketika gereja Anda siap, kumpulkan para pendeta dan tanyakan kepada kami tentang kunjungan. Kunjungan bergantung pada waktu tim kami."),
    ]


def _load(name):
    import importlib.util
    from pathlib import Path
    path = Path(__file__).with_name(name)
    spec = importlib.util.spec_from_file_location(name.replace(".py", ""), path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.rows()


def _course():
    return _load("edition_course.py")


def _dmd():
    return _load("edition_dmd.py")


def _home():
    return _load("edition_home.py")


def _i18n_tables(known):
    import json
    from pathlib import Path
    folder = Path(__file__).resolve().parents[1] / "content" / "i18n"
    tables = {}
    if not folder.is_dir():
        return tables
    for path in sorted(folder.glob("*.json")):
        code = path.stem
        data = json.loads(path.read_text(encoding="utf-8"))
        missing = [en for en in known if en not in data]
        if missing:
            raise SystemExit(
                f"{code} is missing {len(missing)} strings. First: {missing[0][:120]}"
            )
        label = data.get("Ask for a visit") or "Ask for a visit"
        para = data.get(
            "Start with the training here. When your church is ready, gather your pastors and ask us about a visit. Visits depend on our team's availability."
        ) or ""
        tables[code] = {
            "strings": data,
            "from_es": {},
            "visit": {"label": label, "before": (para + " ") if para else "", "here": label, "after": ""},
        }
    return tables


def _build():
    strings = {code: {} for code in ("fil", "ceb", "vi", "id")}
    for row in _rows() + _course() + _dmd() + _home():
        en, fil, ceb, vi, idn = row
        strings["fil"][en] = fil
        strings["ceb"][en] = ceb
        strings["vi"][en] = vi
        strings["id"][en] = idn
    tables = {}
    for code in strings:
        tables[code] = {
            "strings": strings[code],
            "from_es": FROM_ES[code],
            "visit": VISIT[code],
        }
    tables.update(_i18n_tables(strings["fil"]))
    return tables


TABLES = _build()
