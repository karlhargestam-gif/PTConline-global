/* Nepali for the Missiology semester. Week titles are set on MOE_COURSE.weeks in course.js. */
(function () {
  function mix(base, extra) {
    var out = {};
    var key;
    for (key in base) out[key] = base[key];
    for (key in extra) out[key] = extra[key];
    return out;
  }

  var ne = {
    videosInEnglish: "भिडियो अङ्ग्रेजीमा छन्।",
    partnership: "PCG Global Missions को Mission One Eleven सँगको साझेदारी",
    partnershipSub: "यो PCG Global Missions को Mission One Eleven सँगको साझेदारीमार्फत दिइन्छ।",
    oneChanceLine: "PCG Global Missions को One Chance पहलअन्तर्गत, Mission One Eleven सँगको साझेदारीमा प्रस्तुत।",
    pageLead: "६ हप्ताको मिसियोलोजी, आफ्नै गतिमा। तपाईंको ठाउँ यस उपकरणमा रहन्छ।",
    courseTitle: "नपुगेका जनसमूहको मिसियोलोजी",
    paceKicker: "आफ्नै गतिमा",
    navOrient: "सुरुवात",
    navMap: "सेमेस्टरको नक्सा",
    navResume: "जारी राख्नुहोस्",
    langLabel: "भाषा",
    orientKicker: "यसरी सिक्ने तरिका",
    guideLabel: "मार्गदर्शक",
    durationLine: "रेकर्डिङ {time}",
    estimateLine: "हप्ताको अनुमानित समय {time}, पाठ्यक्रमले मागेको करिब ६० मिनेट पढाइसहित।",
    nextUp: "अब आउने",
    materialsTitle: "प्रकाशित फाइलहरू",
    englishPage: "त्यो पृष्ठ अङ्ग्रेजीमा छ।",
    mapTitle: "सेमेस्टरको नक्सा",
    youAreHere: "तपाईं यहाँ हुनुहुन्छ",
    statusTodo: "सुरु भएको छैन",
    statusDoing: "भइरहेको",
    statusDone: "सकियो",
    openWeek: "हप्ता खोल्नुहोस्",
    planLine: "योजनाको हप्ता {plan}: पाठ्यक्रमको हप्ता {course}",
    stepsWatch: "हेर्नुहोस्",
    stepsRead: "पढ्नुहोस्",
    stepsReflect: "मनन गर्नुहोस्",
    stepsCheck: "जाँच्नुहोस्",
    stepsMentor: "मार्गदर्शन लिनुहोस्",
    stepsNext: "अब के",
    hints: {
      watch: "कक्षाको रेकर्डिङ हेर्नुहोस्।",
      read: "पाठ्यक्रमले यो हप्ताको पढाइ तोकेको छ।",
      reflect: "तपाईंले सम्झन चाहेको कुरा लेख्नुहोस्। टिपोट यस उपकरणमा रहन्छ।",
      check: "यो हप्ताको पाठ्यक्रम र पढाइबाट प्रश्नहरू।",
      mentor: "यी प्रश्नहरू तपाईंको मार्गदर्शक वा पास्टरसँगको कुराकानीका लागि हुन्। उत्तर यस उपकरणमा रहन्छन्।",
      next: "माथिका कदम सकिएपछि अर्को हप्तामा जानुहोस्।"
    },
    markDone: "यो कदम सकियो भनी चिन्ह लगाउनुहोस्",
    marked: "यस उपकरणमा चिन्ह लाग्यो",
    journalLabel: "आफ्नो टिपोट",
    journalPlaceholder: "यो टिपोट यस उपकरणमा रहन्छ।",
    exportJournal: "टिपोट पाठका रूपमा राख्नुहोस्",
    printJournal: "टिपोट छाप्नुहोस्",
    quizRight: "पाठ्यक्रमसँग मिल्छ।",
    quizWrong: "पाठ्यक्रमले अर्को कुरा भन्छ।",
    mentorIntro: "यो कुरा आफ्नो मार्गदर्शक वा पास्टरलाई भन्नुहोस्।",
    mentorNote: "कुराकानीको टिपोट (यस उपकरणमा)",
    mentorQs: [
      "{recording} ले {discussion} बारे के भन्छ?",
      "पढाइको कुन भागबारे तपाईं बोल्न चाहनुहुन्छ?",
      "मार्गदर्शक वा पास्टरलाई भेट्नुअघि तपाईं के गर्नुहुन्छ?"
    ],
    nextLocked: "अर्को हप्ता खोल्न हेर्नुहोस्, पढ्नुहोस्, मनन गर्नुहोस्, जाँच्नुहोस्, र मार्गदर्शन लिनुहोस् चिन्ह लगाउनुहोस्।",
    nextReady: "यो हप्ता यस उपकरणमा सकियो भनी चिन्ह लाग्यो।",
    nextGo: "अर्को हप्तामा",
    backMap: "सेमेस्टरको नक्सामा फर्कनुहोस्",
    weekLabel: "हप्ता {n}",
    captionNote: "भिडियो अङ्ग्रेजीमा छन्।",
    quizPromptTitle: "यो हप्ताका लागि पाठ्यक्रमले कुन शीर्षक प्रकाशित गरेको छ?",
    quizPromptDiscussion: "यो हप्ताका लागि पाठ्यक्रमले कुन छलफल प्रकाशित गरेको छ?"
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
      .replace(/^pages /, "पृष्ठ ")
      .replace(/^chapters /, "अध्याय ")
      .replace(/^chapter /, "अध्याय ");
    return "पढ्नुहोस्: पाठ्यपुस्तक: " + name + ", " + unit;
  }

  var lines = {
    "Read: “Unreached People Groups” and Developing an AGWM Strategy for Response": "पढ्नुहोस्: “Unreached People Groups” र Developing an AGWM Strategy for Response",
    "Gospel Map Talk": "सुसमाचार नक्साको कुरा",
    "UPG/UUPG Review": "UPG/UUPG पुनरावलोकन",
    "Short Essay": "छोटो लेख",
    "Telling My Story": "Telling My Story",
    "Final Paper": "अन्तिम लेख",
    "GSEC presentation, 2016": "GSEC प्रस्तुति, 2016",
    "Pages 7–28": "पृष्ठ ७–२८",
    "Pages 29–40": "पृष्ठ २९–४०",
    "Pages 41–50": "पृष्ठ ४१–५०",
    "Pages 51–62": "पृष्ठ ५१–६२",
    "About 60 minutes": "करिब ६० मिनेट",
    "About 15 minutes": "करिब १५ मिनेट",
    "About 3 hours": "करिब ३ घण्टा",
    "The syllabus lists Week One reading from The Core as which pages?": "पाठ्यक्रमले हप्ता एकको The Core पढाइ कुन पृष्ठ भन्छ?",
    "How long does the syllabus say to plan for reading for each class session?": "प्रत्येक कक्षाका लागि पढाइको योजना कति समय भनी पाठ्यक्रमले भन्छ?",
    "Week Two reading from The Core is which pages?": "हप्ता दुईको The Core पढाइ कुन पृष्ठ हो?",
    "Which video does the syllabus say to watch before class in Week Two?": "हप्ता दुईमा कक्षाअघि कुन भिडियो हेर्न पाठ्यक्रमले भन्छ?",
    "Which reading does Week Three add besides The Core, The Assignment, and the workbook?": "The Core, The Assignment, र कार्यपुस्तिकाबाहेक हप्ता तीनले कुन पढाइ थप्छ?",
    "The syllabus limit for the critical website review is:": "गम्भीर वेबसाइट समीक्षाको पाठ्यक्रम सीमा यो हो:",
    "Which question does the Week Five short essay ask you to answer?": "हप्ता पाँचको छोटो लेखले कुन प्रश्नको उत्तर माग्छ?",
    "The syllabus says the final essay is not to exceed:": "अन्तिम लेख यतिभन्दा बढी नहोस् भनी पाठ्यक्रमले भन्छ:",
    "What is my responsibility?": "मेरो जिम्मेवारी के हो?",
    "Week One reading in the syllabus is Core pages 7–28, The Assignment chapters 1–3, and workbook chapters 1–2.": "पाठ्यक्रममा हप्ता एकको पढाइ The Core पृष्ठ ७–२८, The Assignment अध्याय १–३, र कार्यपुस्तिका अध्याय १–२ हो।",
    "Under Readings, the syllabus says you should plan to read about 60 minutes for each class session.": "पढाइअन्तर्गत पाठ्यक्रमले प्रत्येक कक्षाका लागि करिब ६० मिनेट पढ्ने योजना भन्छ।",
    "Week Two lists Core pages 29–40, The Assignment chapters 4–6, and workbook chapters 3–4.": "हप्ता दुईमा The Core पृष्ठ २९–४०, The Assignment अध्याय ४–६, र कार्यपुस्तिका अध्याय ३–४ छन्।",
    "Week Two says to watch Gospel Map Talk before coming to class. Ee-Taow is recommended reading.": "हप्ता दुईले कक्षाअघि Gospel Map Talk हेर्न भन्छ। Ee-Taow सिफारिस गरिएको पढाइ हो।",
    "Week Three adds that reading to Core pages 41–50, The Assignment chapters 7–9, and workbook chapters 5–6. Path Unveiled and Gospel Stories are recommended reading.": "हप्ता तीनले त्यो पढाइ The Core पृष्ठ ४१–५०, The Assignment अध्याय ७–९, र कार्यपुस्तिका अध्याय ५–६ मा थप्छ। Path Unveiled र Gospel Stories सिफारिस गरिएको पढाइ हुन्।"
  };

  function apply(node) {
    if (!node || typeof node !== "object") return;
    if (typeof node.en === "string" && !node.ne) {
      node.ne = lines[node.en] || readLine(node.en) || null;
      if (!node.ne) delete node.ne;
    }
    Object.keys(node).forEach(function (key) {
      var value = node[key];
      if (value && typeof value === "object") apply(value);
    });
  }

  var en = window.SANDBOX_I18N.en.t;
  window.SANDBOX_I18N.ne = { draft: false, code: "ne", label: "NE", t: mix(en, ne) };
  if (window.MOE_COURSE) apply(window.MOE_COURSE);
  if (window.MOE_QUIZ) apply(window.MOE_QUIZ);
})();
