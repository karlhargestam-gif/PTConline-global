/* Vietnamese and Indonesian for the Missiology semester. Reuses the fil/ceb pattern. */
(function () {
  function mix(base, extra) {
    var out = {};
    var key;
    for (key in base) out[key] = base[key];
    for (key in extra) out[key] = extra[key];
    return out;
  }

  var vi = {
    draftNote: "draft translation — needs native review",
    videosInEnglish: "Các video bằng tiếng Anh.",
    partnership: "PCG Global Missions hợp tác với Mission One Eleven",
    partnershipSub: "Các khóa học theo nhịp riêng được dâng qua sự hợp tác của PCG Global Missions và Mission One Eleven.",
    pageLead: "Một mẫu theo nhịp riêng của khóa Missiology 6 tuần đã đăng. Chỗ của bạn ở trên thiết bị này.",
    navOrient: "Định hướng",
    navMap: "Bản đồ học kỳ",
    navResume: "Tiếp tục",
    langLabel: "Ngôn ngữ",
    orientKicker: "Cách học theo lối này",
    guideLabel: "Người hướng dẫn",
    tourPause: "Tạm dừng",
    tourPlay: "Phát",
    tourReplay: "Phát lại",
    tour: [
      "Khóa này là của bạn, theo nhịp của bạn. Bắt đầu một tuần, dừng, và tiếp khi bạn trở lại.",
      "Mỗi tuần một lối: xem lớp, đọc các trang đề cương nêu, viết điều bạn muốn nhớ, tự kiểm, rồi nói với mentor hoặc mục sư của bạn.",
      "Đề cương xin khoảng 60 phút đọc trước lớp. Độ dài bản ghi nằm trên tuần để bạn sắp xếp.",
      "Các câu kiểm nói điều đề cương và bài đọc tuần đó nói. Khi sai, dòng từ đề cương được chỉ ra.",
      "Mentoring là một cuộc nói chuyện, không phải bài nộp ở đây. Mang ba câu hỏi tới mentor hoặc mục sư của bạn.",
      "Khi sáu tuần xong, hãy in ghi chú hoàn thành theo nhịp riêng. Nó ghi lối bạn đã đi. Đây không phải tín chỉ."
    ],
    aboutTitle: "Về phần xem trước này",
    aboutBody: "Xem trước. Không có gì được gửi từ trang này. Chỗ, nhật ký, và tên của bạn ở trên thiết bị này.",
    videoSlot: "Một video ngắn có thể thay người hướng dẫn này sau.",
    durationLine: "Bản ghi {time}",
    estimateLine: "Thời gian tuần ước chừng {time}, kể khoảng 60 phút đọc mà đề cương xin.",
    streakLabel: "Các tuần xong liên tiếp",
    nextUp: "Tiếp theo",
    openCourse: "Mở khóa Missiology đã đăng",
    openContact: "Trang liên hệ",
    helpLine: "Trang này không gửi tin nhắn.",
    materialsTitle: "Các tệp đã đăng",
    coreNote: "The Core là tệp đã có trên site. Không có bản nhỏ hơn được đăng.",
    notPosted: "Khóa học nêu mục này và không đăng tệp trên site này.",
    englishPage: "Trang đó bằng tiếng Anh.",
    mapTitle: "Bản đồ học kỳ",
    youAreHere: "Bạn đang ở đây",
    statusTodo: "Chưa bắt đầu",
    statusDoing: "Đang làm",
    statusDone: "Xong",
    openWeek: "Mở tuần",
    paceTitle: "Kế hoạch nhịp",
    paceNote: "Đây không phải các ngày từ khóa học. Nó chỉ chia sáu tuần đã đăng.",
    pace6: "6 tuần",
    pace9: "9 tuần",
    pace12: "12 tuần",
    planLine: "Tuần {plan} của kế hoạch: tuần {course} của khóa học",
    stepsWatch: "Xem",
    stepsRead: "Đọc",
    stepsReflect: "Suy gẫm",
    stepsCheck: "Tự kiểm",
    stepsMentor: "Nói với mentor",
    stepsNext: "Tiếp theo là gì",
    hints: {
      watch: "Xem bản ghi lớp. Có phụ đề nếu trang khóa học đăng.",
      read: "Đề cương nêu bài đọc tuần này.",
      reflect: "Viết điều bạn muốn nhớ. Ghi chú ở trên thiết bị này.",
      check: "Các câu hỏi từ đề cương và bài đọc của tuần.",
      mentor: "Các câu này cho cuộc nói chuyện với mentor hoặc mục sư của bạn. Không được gửi đi.",
      next: "Khi các bước trên được đánh dấu xong, sang tuần sau."
    },
    markDone: "Đánh dấu bước này xong",
    marked: "Đã đánh dấu trên thiết bị này",
    noRange: "Các trang là những trang đề cương nêu cho tuần này.",
    journalLabel: "Nhật ký riêng",
    journalPlaceholder: "Ghi chú này ở trên thiết bị này.",
    exportJournal: "Lưu nhật ký thành văn bản",
    printJournal: "In nhật ký",
    quizRight: "Khớp với đề cương.",
    quizWrong: "Đề cương nói khác.",
    mentorIntro: "Nói điều này với mentor hoặc mục sư của bạn. Không có gì được gửi đi.",
    mentorNote: "Ghi chú từ cuộc nói chuyện (trên thiết bị này)",
    mentorQs: [
      "{recording} nói gì về {discussion}?",
      "Phần nào của bài đọc bạn muốn nói?",
      "Bạn sẽ làm gì trước khi gặp mentor hoặc mục sư?"
    ],
    nextLocked: "Đánh dấu Xem, Đọc, Suy gẫm, Tự kiểm, và Nói với mentor để mở tuần sau.",
    nextReady: "Tuần này được đánh dấu xong trên thiết bị này.",
    nextGo: "Sang tuần sau",
    nextCertificate: "Mở ghi chú hoàn thành",
    certificateKicker: "Hoàn thành theo nhịp riêng — không phải tín chỉ",
    certificateTitle: "Ghi chú hoàn thành theo nhịp riêng",
    certificateBody: "Ghi chú này nói sáu tuần đã được đánh dấu xong trên thiết bị này. Đây không phải tín chỉ.",
    certificateName: "Tên trên ghi chú",
    certificateNamePh: "Tên của bạn, trên thiết bị này",
    certificatePrint: "In ghi chú này",
    certificateLocked: "Ghi chú mở khi sáu tuần được đánh dấu.",
    resumeTitle: "Tiếp từ chỗ bạn dừng",
    resumeAction: "Tiếp tục",
    startWeek: "Bắt đầu Tuần 1",
    preKicker: "Trước Tuần 1: Bài đọc trước",
    preNote: "Bài đọc trước này nói về phần việc với những người chưa được tiếp cận.",
    preLink: "Đọc miễn phí trực tuyến",
    prePaperback: "Mua bản bìa mềm",
    preMark: "Đánh dấu bài đọc trước",
    preMarked: "Bài đọc trước được đánh dấu trên thiết bị này",
    preIfYet: "Nếu bạn chưa đọc, hãy đọc",
    backMap: "Về bản đồ học kỳ",
    weekLabel: "Tuần {n}",
    realList: "Từ khóa học đã đăng",
    placeholderList: "Chỗ giữ",
    captionNote: "Các video bằng tiếng Anh.",
    sandboxFlag: "Xem trước. Không có gì được gửi từ trang này.",
    godsStory: "Reaching the Unreached: Đến thăm, khảo sát, trở lại, và chia sẻ God's Story.",
    quizPromptTitle: "Khóa học đăng tựa nào cho tuần này?",
    quizPromptDiscussion: "Khóa học đăng thảo luận nào cho tuần này?",
    placeholderTime: "Chỗ giữ. Trang khóa học không đăng độ dài bản ghi này.",
    realItems: "Tựa các tuần, bản ghi lớp, tệp phụ đề đã có trên trang khóa học, sáu PDF và kích thước, và tên các thảo luận.",
    placeholderItems: "Độ dài bản ghi, một video sau này, các tệp khóa học nêu nhưng không đăng (GSEC presentation, 2016; Telling My Story; phạm vi trang), và các ngày của kế hoạch 6/9/12."
  };

  var id = {
    draftNote: "draft translation — needs native review",
    videosInEnglish: "Video-video dalam bahasa Inggris.",
    partnership: "PCG Global Missions bekerja sama dengan Mission One Eleven",
    partnershipSub: "Kursus sesuai ritme sendiri ditawarkan melalui kerja sama PCG Global Missions dan Mission One Eleven.",
    pageLead: "Sebuah model sesuai ritme sendiri dari kursus Misiologi 6 minggu yang sudah terbit. Tempat Anda tetap di perangkat ini.",
    navOrient: "Orientasi",
    navMap: "Peta semester",
    navResume: "Lanjutkan",
    langLabel: "Bahasa",
    orientKicker: "Cara belajar seperti ini",
    guideLabel: "Pemandu",
    tourPause: "Jeda",
    tourPlay: "Putar",
    tourReplay: "Putar lagi",
    tour: [
      "Kursus ini milik Anda, sesuai ritme Anda. Mulai satu minggu, berhenti, dan lanjut saat Anda kembali.",
      "Setiap minggu satu jalur: tonton kelas, baca halaman yang disebut silabus, tulis yang ingin Anda ingat, periksa diri, lalu bicara dengan mentor atau pendeta Anda.",
      "Silabus meminta sekitar 60 menit membaca sebelum kelas. Lama rekaman ada pada minggu supaya Anda dapat merencanakan.",
      "Pemeriksaan berbicara tentang yang dikatakan silabus dan bacaan minggu itu. Saat salah, baris dari silabus ditunjukkan.",
      "Mentoring adalah percakapan, bukan kertas yang diserahkan di sini. Bawa tiga pertanyaan kepada mentor atau pendeta Anda.",
      "Saat enam minggu selesai, cetak catatan selesai sesuai ritme sendiri. Catatan itu mencatat jalur yang Anda selesaikan. Ini bukan kredit akademik."
    ],
    aboutTitle: "Tentang pratinjau ini",
    aboutBody: "Pratinjau. Tidak ada yang dikirim dari halaman ini. Tempat, jurnal, dan nama Anda tetap di perangkat ini.",
    videoSlot: "Video pendek dapat mengganti pemandu ini nanti.",
    durationLine: "Rekaman {time}",
    estimateLine: "Perkiraan waktu minggu sekitar {time}, termasuk sekitar 60 menit membaca yang diminta silabus.",
    streakLabel: "Minggu yang selesai berturut-turut",
    nextUp: "Berikutnya",
    openCourse: "Buka kursus Misiologi yang sudah terbit",
    openContact: "Halaman kontak",
    helpLine: "Halaman ini tidak mengirim pesan.",
    materialsTitle: "Berkas yang sudah terbit",
    coreNote: "The Core adalah berkas yang sudah ada di situs. Tidak ada salinan yang lebih kecil yang diterbitkan.",
    notPosted: "Kursus menyebut butir ini dan tidak menerbitkan berkasnya di situs ini.",
    englishPage: "Halaman itu dalam bahasa Inggris.",
    mapTitle: "Peta semester",
    youAreHere: "Anda di sini",
    statusTodo: "Belum mulai",
    statusDoing: "Sedang dikerjakan",
    statusDone: "Selesai",
    openWeek: "Buka minggu",
    paceTitle: "Rencana ritme",
    paceNote: "Ini bukan tanggal dari kursus. Ini hanya membagi enam minggu yang sudah terbit.",
    pace6: "6 minggu",
    pace9: "9 minggu",
    pace12: "12 minggu",
    planLine: "Minggu {plan} rencana: minggu {course} kursus",
    stepsWatch: "Tonton",
    stepsRead: "Baca",
    stepsReflect: "Renungkan",
    stepsCheck: "Periksa diri",
    stepsMentor: "Percakapan mentor",
    stepsNext: "Apa berikutnya",
    hints: {
      watch: "Tonton rekaman kelas. Ada takarir jika halaman kursus menerbitkannya.",
      read: "Silabus menyebut bacaan minggu ini.",
      reflect: "Tulis yang ingin Anda ingat. Catatan tetap di perangkat ini.",
      check: "Pertanyaan berasal dari silabus dan bacaan minggu ini.",
      mentor: "Pertanyaan ini untuk percakapan dengan mentor atau pendeta Anda. Tidak dikirim.",
      next: "Saat langkah di atas ditandai selesai, lanjut ke minggu berikutnya."
    },
    markDone: "Tandai langkah ini selesai",
    marked: "Ditandai di perangkat ini",
    noRange: "Halaman-halaman itu yang disebut silabus untuk minggu ini.",
    journalLabel: "Jurnal pribadi",
    journalPlaceholder: "Catatan ini tetap di perangkat ini.",
    exportJournal: "Simpan jurnal sebagai teks",
    printJournal: "Cetak jurnal",
    quizRight: "Cocok dengan silabus.",
    quizWrong: "Silabus mengatakan hal lain.",
    mentorIntro: "Bicarakan ini dengan mentor atau pendeta Anda. Tidak ada yang dikirim.",
    mentorNote: "Catatan dari percakapan (di perangkat ini)",
    mentorQs: [
      "Apa yang dikatakan {recording} tentang {discussion}?",
      "Bagian bacaan mana yang ingin Anda bicarakan?",
      "Apa yang akan Anda lakukan sebelum bertemu mentor atau pendeta?"
    ],
    nextLocked: "Tandai Tonton, Baca, Renungkan, Periksa diri, dan Percakapan mentor untuk membuka minggu berikutnya.",
    nextReady: "Minggu ini ditandai selesai di perangkat ini.",
    nextGo: "Ke minggu berikutnya",
    nextCertificate: "Buka catatan selesai",
    certificateKicker: "Selesai sesuai ritme sendiri — bukan kredit akademik",
    certificateTitle: "Catatan selesai sesuai ritme sendiri",
    certificateBody: "Catatan ini mengatakan enam minggu ditandai selesai di perangkat ini. Ini bukan kredit akademik.",
    certificateName: "Nama pada catatan",
    certificateNamePh: "Nama Anda, di perangkat ini",
    certificatePrint: "Cetak catatan ini",
    certificateLocked: "Catatan terbuka saat enam minggu ditandai.",
    resumeTitle: "Lanjutkan dari tempat Anda berhenti",
    resumeAction: "Lanjutkan",
    startWeek: "Mulai Minggu 1",
    preKicker: "Sebelum Minggu 1: Bacaan awal",
    preNote: "Bacaan awal ini tentang penugasan kepada orang yang belum terjangkau.",
    preLink: "Baca gratis daring",
    prePaperback: "Beli edisi paperback",
    preMark: "Tandai bacaan awal",
    preMarked: "Bacaan awal ditandai di perangkat ini",
    preIfYet: "Jika Anda belum membaca, bacalah",
    backMap: "Kembali ke peta semester",
    weekLabel: "Minggu {n}",
    realList: "Dari kursus yang sudah terbit",
    placeholderList: "Penanda",
    captionNote: "Video dalam bahasa Inggris.",
    sandboxFlag: "Pratinjau. Tidak ada yang dikirim dari halaman ini.",
    godsStory: "Reaching the Unreached: Kunjungi, survei, kembali, dan bagikan God's Story.",
    quizPromptTitle: "Judul apa yang diterbitkan kursus untuk minggu ini?",
    quizPromptDiscussion: "Diskusi apa yang diterbitkan kursus untuk minggu ini?",
    placeholderTime: "Penanda. Halaman kursus tidak menerbitkan lama rekaman ini.",
    realItems: "Judul minggu, rekaman kelas, berkas takarir yang sudah ada di halaman kursus, enam PDF dan ukurannya, dan nama diskusi.",
    placeholderItems: "Lama rekaman, video kemudian, berkas yang disebut kursus tetapi tidak diterbitkan (GSEC presentation, 2016; Telling My Story; rentang halaman), dan tanggal rencana 6/9/12."
  };

  var titles = {
    vi: {
      "Missiology of Unreached People Groups Class Syllabus": "Đề cương lớp: Missiology về các nhóm người chưa được tiếp cận",
      "Textbook: The Core": "Sách: The Core",
      "Textbook: The Assignment": "Sách: The Assignment",
      "Textbook: The Assignment Workbook": "Sách: The Assignment Workbook",
      "Gospel Stories": "Các câu chuyện Phúc Âm",
      "Shorthand Gospel Story": "Câu chuyện Phúc Âm ngắn",
      "Orientation Video": "Video định hướng",
      "The Assignment": "Phần việc",
      "Open Heaven": "Trời Mở",
      "Jesus Satisfied": "Chúa Jêsus được thỏa lòng",
      "Unfinished Assignment": "Phần việc chưa xong",
      "Gospel Basics": "Những điều căn bản của Phúc Âm",
      "He Will Lead": "Ngài sẽ dẫn dắt",
      "Discussion: The Assignment": "Thảo luận: Phần việc",
      "Discussion: Open Heaven": "Thảo luận: Trời Mở",
      "Discussion: Jesus Satisfied": "Thảo luận: Chúa Jêsus được thỏa lòng",
      "Discussion: Unfinished Assignment": "Thảo luận: Phần việc chưa xong",
      "Discussion: Gospel Basics": "Thảo luận: Những điều căn bản của Phúc Âm",
      "Discussion: He Will Lead": "Thảo luận: Ngài sẽ dẫn dắt",
      "Gospel Map Talk": "Bài nói Gospel Map",
      "UPG/UUPG Review": "Ôn tập UPG/UUPG",
      "Short Essay": "Bài luận ngắn",
      "Final Paper": "Bài viết cuối"
    },
    id: {
      "Missiology of Unreached People Groups Class Syllabus": "Silabus kelas: Misiologi kelompok orang yang belum terjangkau",
      "Textbook: The Core": "Buku: The Core",
      "Textbook: The Assignment": "Buku: The Assignment",
      "Textbook: The Assignment Workbook": "Buku: The Assignment Workbook",
      "Gospel Stories": "Kisah-kisah Injil",
      "Shorthand Gospel Story": "Kisah Injil singkat",
      "Orientation Video": "Video orientasi",
      "The Assignment": "Penugasan",
      "Open Heaven": "Langit Terbuka",
      "Jesus Satisfied": "Yesus Dipuaskan",
      "Unfinished Assignment": "Penugasan yang belum selesai",
      "Gospel Basics": "Dasar-dasar Injil",
      "He Will Lead": "Ia akan memimpin",
      "Discussion: The Assignment": "Diskusi: Penugasan",
      "Discussion: Open Heaven": "Diskusi: Langit Terbuka",
      "Discussion: Jesus Satisfied": "Diskusi: Yesus Dipuaskan",
      "Discussion: Unfinished Assignment": "Diskusi: Penugasan yang belum selesai",
      "Discussion: Gospel Basics": "Diskusi: Dasar-dasar Injil",
      "Discussion: He Will Lead": "Diskusi: Ia akan memimpin",
      "Gospel Map Talk": "Pembicaraan Gospel Map",
      "UPG/UUPG Review": "Tinjauan UPG/UUPG",
      "Short Essay": "Esai singkat",
      "Final Paper": "Tulisan akhir"
    }
  };

  function readLine(en, lang) {
    var mark = "Read: Textbook: ";
    if (en.indexOf(mark) !== 0) return null;
    var rest = en.slice(mark.length);
    var book = rest.indexOf(", ");
    if (book < 0) return null;
    var name = rest.slice(0, book);
    var tail = rest.slice(book + 2);
    if (lang === "vi") {
      var unit = tail.replace(/^pages /, "trang ").replace(/^chapters /, "chương ").replace(/^chapter /, "chương ");
      return "Đọc: Sách: " + name + ", " + unit;
    }
    var unitId = tail.replace(/^pages /, "halaman ").replace(/^chapters /, "pasal ").replace(/^chapter /, "pasal ");
    return "Baca: Buku: " + name + ", " + unitId;
  }

  function apply(node) {
    if (!node || typeof node !== "object") return;
    if (typeof node.en === "string" && !node.vi) {
      node.vi = titles.vi[node.en] || readLine(node.en, "vi") || node.en;
      node.id = titles.id[node.en] || readLine(node.en, "id") || node.en;
    }
    Object.keys(node).forEach(function (key) {
      var value = node[key];
      if (value && typeof value === "object") apply(value);
    });
  }

  [1, 2, 3, 4, 5, 6].forEach(function (n) {
    titles.vi["Week " + n + " Class Recording"] = "Bản ghi lớp, Tuần " + n;
    titles.id["Week " + n + " Class Recording"] = "Rekaman kelas, Minggu " + n;
  });

  var en = window.SANDBOX_I18N.en.t;
  window.SANDBOX_I18N.vi = { draft: true, code: "vi", label: "VI", t: mix(en, vi) };
  window.SANDBOX_I18N.id = { draft: true, code: "id", label: "ID", t: mix(en, id) };
  if (window.MOE_COURSE) apply(window.MOE_COURSE);
  if (window.MOE_QUIZ) apply(window.MOE_QUIZ);
})();
