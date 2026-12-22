/* Urdu for the Missiology semester. Week titles are set on MOE_COURSE.weeks in course.js. */
(function () {
  function mix(base, extra) {
    var out = {};
    var key;
    for (key in base) out[key] = base[key];
    for (key in extra) out[key] = extra[key];
    return out;
  }

  var ur = {
    videosInEnglish: "ویڈیوز انگریزی میں ہیں۔",
    partnership: "PCG Global Missions کی Mission One Eleven کے ساتھ شراکت",
    partnershipSub: "PCG Global Missions کی Mission One Eleven کے ساتھ شراکت کے ذریعے پیش کیا گیا۔",
    oneChanceLine: "PCG Global Missions کے One Chance اقدام کے تحت، Mission One Eleven کے ساتھ شراکت میں پیش کیا گیا۔",
    pageLead: "6 ہفتوں کا علمِ مشن، اپنی رفتار پر۔ آپ کی جگہ اسی آلے پر رہتی ہے۔",
    courseTitle: "غیر رسیدہ قوموں کا علمِ مشن",
    paceKicker: "اپنی رفتار پر",
    navOrient: "آغاز",
    navMap: "سمسٹر کا نقشہ",
    navResume: "جاری رکھیں",
    langLabel: "زبان",
    orientKicker: "اس طرح سیکھنا",
    guideLabel: "رہنما",
    durationLine: "ریکارڈنگ {time}",
    estimateLine: "ہفتے کا اندازا {time}، نصاب کے تقریباً 60 منٹ مطالعے سمیت۔",
    nextUp: "اگلا",
    materialsTitle: "شائع شدہ فائلیں",
    englishPage: "وہ صفحہ انگریزی میں ہے۔",
    mapTitle: "سمسٹر کا نقشہ",
    youAreHere: "آپ یہاں ہیں",
    statusTodo: "شروع نہیں ہوا",
    statusDoing: "جاری",
    statusDone: "مکمل",
    openWeek: "ہفتہ کھولیں",
    planLine: "منصوبے کا ہفتہ {plan}: کورس کا ہفتہ {course}",
    stepsWatch: "دیکھیں",
    stepsRead: "پڑھیں",
    stepsReflect: "غور کریں",
    stepsCheck: "جانچیں",
    stepsMentor: "سرپرستی لیں",
    stepsNext: "آگے کیا",
    hints: {
      watch: "کلاس کی ریکارڈنگ دیکھیں۔",
      read: "نصاب اس ہفتے کا مطالعہ بتاتا ہے۔",
      reflect: "جو یاد رکھنا چاہتے ہیں لکھیں۔ نوٹ اسی آلے پر رہتا ہے۔",
      check: "اس ہفتے کے نصاب اور مطالعے کے سوال۔",
      mentor: "یہ سوال آپ کے سرپرست یا پادری سے بات کے لیے ہیں۔ جواب اسی آلے پر رہتے ہیں۔",
      next: "اوپر کے قدم مکمل ہونے پر اگلے ہفتے جائیں۔"
    },
    markDone: "اس قدم کو مکمل نشان زد کریں",
    marked: "اس آلے پر نشان لگ گیا",
    journalLabel: "اپنی نوٹ",
    journalPlaceholder: "یہ نوٹ اسی آلے پر رہتا ہے۔",
    exportJournal: "نوٹ متن کے طور پر رکھیں",
    printJournal: "نوٹ چھاپیں",
    quizRight: "نصاب سے میل کھاتا ہے۔",
    quizWrong: "نصاب کچھ اور کہتا ہے۔",
    mentorIntro: "یہ بات اپنے سرپرست یا پادری سے کریں۔",
    mentorNote: "بات کا نوٹ (اسی آلے پر)",
    mentorQs: [
      "{recording} {discussion} کے بارے میں کیا کہتی ہے؟",
      "مطالعے کا کون سا حصہ آپ کہنا چاہتے ہیں؟",
      "سرپرست یا پادری سے ملنے سے پہلے آپ کیا کریں گے؟"
    ],
    nextLocked: "اگلا ہفتہ کھولنے کے لیے دیکھیں، پڑھیں، غور کریں، جانچیں، اور سرپرستی لیں نشان زد کریں۔",
    nextReady: "یہ ہفتہ اس آلے پر مکمل نشان زد ہوا۔",
    nextGo: "اگلے ہفتے پر",
    backMap: "سمسٹر کے نقشے پر واپس",
    weekLabel: "ہفتہ {n}",
    captionNote: "ویڈیوز انگریزی میں ہیں۔",
    quizPromptTitle: "اس ہفتے کے لیے کورس نے کون سا عنوان شائع کیا؟",
    quizPromptDiscussion: "اس ہفتے کے لیے کورس نے کون سی گفتگو شائع کی؟"
  };

  function readLine(en) {
    var mark = "Read: Textbook: ";
    if (en.indexOf(mark) !== 0) return null;
    var rest = en.slice(mark.length);
    var book = rest.indexOf(", ");
    if (book < 0) return null;
    var name = rest.slice(0, book);
    var tail = rest.slice(book + 2);
    var unit = tail
      .replace(/^pages /, "صفحات ")
      .replace(/^chapters /, "ابواب ")
      .replace(/^chapter /, "باب ");
    return "پڑھیں: درسی کتاب: " + name + "، " + unit;
  }

  var lines = {
    "Read: “Unreached People Groups” and Developing an AGWM Strategy for Response": "پڑھیں: “Unreached People Groups” اور Developing an AGWM Strategy for Response",
    "Gospel Map Talk": "Gospel Map گفتگو",
    "UPG/UUPG Review": "UPG/UUPG جائزہ",
    "Short Essay": "مختصر مضمون",
    "Telling My Story": "Telling My Story",
    "Final Paper": "آخری مقالہ",
    "GSEC presentation, 2016": "GSEC پیشکش، 2016",
    "Pages 7–28": "صفحات 7–28",
    "Pages 29–40": "صفحات 29–40",
    "Pages 41–50": "صفحات 41–50",
    "Pages 51–62": "صفحات 51–62",
    "About 60 minutes": "تقریباً 60 منٹ",
    "About 15 minutes": "تقریباً 15 منٹ",
    "About 3 hours": "تقریباً 3 گھنٹے",
    "The syllabus lists Week One reading from The Core as which pages?": "نصاب ہفتہ ایک کا The Core مطالعہ کون سے صفحات بتاتا ہے؟",
    "How long does the syllabus say to plan for reading for each class session?": "نصاب ہر کلاس کے مطالعے کے لیے کتنا وقت بتاتا ہے؟",
    "Week Two reading from The Core is which pages?": "ہفتہ دو کا The Core مطالعہ کون سے صفحات ہیں؟",
    "Which video does the syllabus say to watch before class in Week Two?": "ہفتہ دو میں کلاس سے پہلے کون سی ویڈیو دیکھنے کو نصاب کہتا ہے؟",
    "Which reading does Week Three add besides The Core, The Assignment, and the workbook?": "The Core، The Assignment، اور ورک بک کے علاوہ ہفتہ تین کون سا مطالعہ جوڑتا ہے؟",
    "What is my responsibility?": "میری ذمہ داری کیا ہے؟",
    "Week One reading in the syllabus is Core pages 7–28, The Assignment chapters 1–3, and workbook chapters 1–2.": "نصاب میں ہفتہ ایک کا مطالعہ The Core صفحات 7–28، The Assignment ابواب 1–3، اور ورک بک ابواب 1–2 ہے۔",
    "Under Readings, the syllabus says you should plan to read about 60 minutes for each class session.": "مطالعوں کے تحت نصاب ہر کلاس کے لیے تقریباً 60 منٹ پڑھنے کا منصوبہ کہتا ہے۔",
    "Week Two lists Core pages 29–40, The Assignment chapters 4–6, and workbook chapters 3–4.": "ہفتہ دو میں The Core صفحات 29–40، The Assignment ابواب 4–6، اور ورک بک ابواب 3–4 ہیں۔",
    "Week Two says to watch Gospel Map Talk before coming to class. Ee-Taow is recommended reading.": "ہفتہ دو کلاس سے پہلے Gospel Map Talk دیکھنے کو کہتا ہے۔ Ee-Taow تجویز کردہ مطالعہ ہے۔"
  };

  function apply(node) {
    if (!node || typeof node !== "object") return;
    if (typeof node.en === "string" && !node.ur) {
      node.ur = lines[node.en] || readLine(node.en) || null;
      if (!node.ur) delete node.ur;
    }
    Object.keys(node).forEach(function (key) {
      var value = node[key];
      if (value && typeof value === "object") apply(value);
    });
  }

  var en = window.SANDBOX_I18N.en.t;
  window.SANDBOX_I18N.ur = { draft: false, code: "ur", label: "UR", t: mix(en, ur) };
  if (window.MOE_COURSE) apply(window.MOE_COURSE);
  if (window.MOE_QUIZ) apply(window.MOE_QUIZ);
})();
