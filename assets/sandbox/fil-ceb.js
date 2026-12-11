/* Fills Filipino and Cebuano only where course facts still had no fil/ceb text. */
(function () {
  var fil = {
    "Missiology of Unreached People Groups Class Syllabus": "Programa ng klase: Misiyolohiya ng mga grupong hindi pa naaabot",
    "Textbook: The Core": "Aklat-teksto: The Core",
    "Textbook: The Assignment": "Aklat-teksto: The Assignment",
    "Textbook: The Assignment Workbook": "Aklat-teksto: The Assignment Workbook",
    "Gospel Stories": "Mga Kuwento ng Ebanghelyo",
    "Shorthand Gospel Story": "Maikling Kuwento ng Ebanghelyo",
    "Orientation Video": "Video ng oryentasyon",
    "The Assignment": "Ang Takdang-Aralin",
    "Open Heaven": "Bukas na Langit",
    "Jesus Satisfied": "Nasapatan si Jesus",
    "Unfinished Assignment": "Hindi Tapos na Takdang-Aralin",
    "Gospel Basics": "Mga Batayan ng Ebanghelyo",
    "He Will Lead": "Siya ang Gagabay",
    "Discussion: The Assignment": "Talakayan: Ang Takdang-Aralin",
    "Discussion: Open Heaven": "Talakayan: Bukas na Langit",
    "Discussion: Jesus Satisfied": "Talakayan: Nasapatan si Jesus",
    "Discussion: Unfinished Assignment": "Talakayan: Hindi Tapos na Takdang-Aralin",
    "Discussion: Gospel Basics": "Talakayan: Mga Batayan ng Ebanghelyo",
    "Discussion: He Will Lead": "Talakayan: Siya ang Gagabay",
    "GSEC presentation, 2016": "GSEC presentation, 2016",
    "Gospel Map Talk": "Usapang Gospel Map",
    "UPG/UUPG Review": "Repaso ng UPG/UUPG",
    "Short Essay": "Maikling sanaysay",
    "Telling My Story": "Telling My Story",
    "Final Paper": "Pangwakas na papel",
    "The syllabus lists Week One reading from The Core as which pages?": "Aling mga pahina ng The Core ang nakalista sa syllabus para sa Linggo 1?",
    "Pages 7–28": "Mga pahina 7–28",
    "Pages 29–40": "Mga pahina 29–40",
    "Pages 41–50": "Mga pahina 41–50",
    "Pages 51–62": "Mga pahina 51–62",
    "Week One reading in the syllabus is Core pages 7–28, The Assignment chapters 1–3, and workbook chapters 1–2.": "Ang babasahin ng Linggo 1 sa syllabus ay The Core, mga pahina 7–28, The Assignment, mga kabanata 1–3, at ang workbook, mga kabanata 1–2.",
    "How long does the syllabus say to plan for reading for each class session?": "Gaano katagal ang sinasabi ng syllabus na ilaan sa pagbabasa para sa bawat klase?",
    "About 60 minutes": "Mga 60 minuto",
    "About 15 minutes": "Mga 15 minuto",
    "About 3 hours": "Mga 3 oras",
    "Under Readings, the syllabus says you should plan to read about 60 minutes for each class session.": "Sa Readings, sinasabi ng syllabus na maglaan ng mga 60 minuto sa pagbabasa para sa bawat klase.",
    "Week Two reading from The Core is which pages?": "Aling mga pahina ng The Core ang babasahin sa Linggo 2?",
    "Week Two lists Core pages 29–40, The Assignment chapters 4–6, and workbook chapters 3–4.": "Ang Linggo 2 ay The Core, mga pahina 29–40, The Assignment, mga kabanata 4–6, at ang workbook, mga kabanata 3–4.",
    "Which video does the syllabus say to watch before class in Week Two?": "Aling video ang sinasabi ng syllabus na panoorin bago ang klase sa Linggo 2?",
    "Ee-Taow. The Mouk Story.": "Ee-Taow. The Mouk Story.",
    "Week Two says to watch Gospel Map Talk before coming to class. Ee-Taow is listed under recommended reading, not as that week’s class video.": "Sinasabi ng Linggo 2 na panoorin ang Gospel Map Talk bago ang klase. Ang Ee-Taow ay nasa inirerekomendang babasahin, hindi ang video ng klaseng iyon.",
    "Which reading does Week Three add besides The Core, The Assignment, and the workbook?": "Aling babasahin ang idinadagdag ng Linggo 3 bukod sa The Core, The Assignment, at ang workbook?",
    "“Unreached People Groups” and Developing an AGWM Strategy for Response": "“Unreached People Groups” and Developing an AGWM Strategy for Response",
    "Path Unveiled": "Path Unveiled",
    "Week Three adds that reading to Core pages 41–50, The Assignment chapters 7–9, and workbook chapters 5–6. Path Unveiled and Gospel Stories are recommended reading, not that week’s required list. The added file is not posted on this site.": "Idinadagdag ng Linggo 3 ang babasahing iyon sa The Core, mga pahina 41–50, The Assignment, mga kabanata 7–9, at ang workbook, mga kabanata 5–6. Ang Path Unveiled at Gospel Stories ay inirerekomendang babasahin. Hindi nailathala ang dagdag na file sa site na ito.",
    "The syllabus limit for the critical website review is:": "Ang limitasyon ng syllabus para sa kritikal na review ng website ay:",
    "Not to exceed 1,000 words": "Hindi hihigit sa 1,000 salita",
    "Not to exceed 2,000 words": "Hindi hihigit sa 2,000 salita",
    "Not to exceed 500 words": "Hindi hihigit sa 500 salita",
    "The Week Four short answer assignment says the website review is not to exceed 1,000 words. The 2,000-word limit belongs to the final paper.": "Sinasabi ng maikling gawain sa Linggo 4 na ang review ng website ay hindi hihigit sa 1,000 salita. Ang limitasyong 2,000 salita ay para sa pangwakas na papel.",
    "Which question does the Week Five short essay ask you to answer?": "Aling tanong ang hinihiling sagutin ng maikling sanaysay sa Linggo 5?",
    "What happens to the unreached who never got the chance to hear about Jesus before they died? Do they have hope?": "What happens to the unreached who never got the chance to hear about Jesus before they died? Do they have hope?",
    "What is (has been) your temptation to not respond to God’s assignment in your life?": "What is (has been) your temptation to not respond to God’s assignment in your life?",
    "What does reaching the unreached mean to/for me? What is my part?": "What does reaching the unreached mean to/for me? What is my part?",
    "The Week Five short essay prints that question. It asks you to use the text, a Biblical reference, and at least one other scholarly reference. The other two questions are discussion questions in Week One and Week Six.": "Nakasulat ang tanong na iyon sa maikling sanaysay ng Linggo 5. Hinihiling nitong gamitin ang teksto, isang talata sa Bibliya, at kahit isang iba pang sangguniang akademiko. Ang dalawa pang tanong ay mga tanong sa talakayan ng Linggo 1 at Linggo 6.",
    "The syllabus says the final essay is not to exceed:": "Sinasabi ng syllabus na ang pangwakas na sanaysay ay hindi hihigit sa:",
    "2,000 words": "2,000 salita",
    "1,000 words": "1,000 salita",
    "250 words": "250 salita",
    "The syllabus says the final essay is not to exceed 2,000 words. It is worth 250 points. The 1,000-word limit is the website review in Week Four.": "Sinasabi ng syllabus na ang pangwakas na sanaysay ay hindi hihigit sa 2,000 salita. Ito ay 250 puntos. Ang limitasyong 1,000 salita ay ang review ng website sa Linggo 4.",
    "The final paper starts from this statement in the syllabus. What does it ask next?": "Nagsisimula ang pangwakas na papel sa pangungusap na ito sa syllabus. Ano ang susunod na tanong?",
    "What is my responsibility?": "Ano ang aking responsibilidad?",
    "What is the grade scale?": "Ano ang iskala ng grado?",
    "What is the attendance rule?": "Ano ang patakaran sa pagdalo?",
    "The final paper says: if we believe that 3 billion people live without the Gospel and the church has the responsibility to reach them, what is my responsibility?": "Sinasabi ng pangwakas na papel: kung naniniwala tayo na 3 bilyong tao ang nabubuhay nang walang Ebanghelyo at responsibilidad ng iglesya na abutin sila, ano ang aking responsibilidad?"
  };
  var ceb = {
    "Missiology of Unreached People Groups Class Syllabus": "Programa sa klase: Misyolohiya sa mga tawo nga wala pa maabot",
    "Textbook: The Core": "Libro-teksto: The Core",
    "Textbook: The Assignment": "Libro-teksto: The Assignment",
    "Textbook: The Assignment Workbook": "Libro-teksto: The Assignment Workbook",
    "Gospel Stories": "Mga Sugilanon sa Ebanghelyo",
    "Shorthand Gospel Story": "Mubo nga Sugilanon sa Ebanghelyo",
    "Orientation Video": "Video sa oryentasyon",
    "The Assignment": "Ang Buluhaton",
    "Open Heaven": "Abli nga Langit",
    "Jesus Satisfied": "Natagbaw si Jesus",
    "Unfinished Assignment": "Wala pa mahuman nga buluhaton",
    "Gospel Basics": "Mga Sukaranan sa Ebanghelyo",
    "He Will Lead": "Siya ang Mogiya",
    "Discussion: The Assignment": "Diskusyon: Ang Buluhaton",
    "Discussion: Open Heaven": "Diskusyon: Abli nga Langit",
    "Discussion: Jesus Satisfied": "Diskusyon: Natagbaw si Jesus",
    "Discussion: Unfinished Assignment": "Diskusyon: Wala pa mahuman nga buluhaton",
    "Discussion: Gospel Basics": "Diskusyon: Mga Sukaranan sa Ebanghelyo",
    "Discussion: He Will Lead": "Diskusyon: Siya ang Mogiya",
    "GSEC presentation, 2016": "GSEC presentation, 2016",
    "Gospel Map Talk": "Hisgut sa Gospel Map",
    "UPG/UUPG Review": "Repaso sa UPG/UUPG",
    "Short Essay": "Mubo nga sanaysay",
    "Telling My Story": "Telling My Story",
    "Final Paper": "Katapusang papel",
    "The syllabus lists Week One reading from The Core as which pages?": "Unsa nga mga panid sa The Core ang gilista sa syllabus alang sa Semana 1?",
    "Pages 7–28": "Mga panid 7–28",
    "Pages 29–40": "Mga panid 29–40",
    "Pages 41–50": "Mga panid 41–50",
    "Pages 51–62": "Mga panid 51–62",
    "Week One reading in the syllabus is Core pages 7–28, The Assignment chapters 1–3, and workbook chapters 1–2.": "Ang basahon sa Semana 1 sa syllabus mao ang The Core, mga panid 7–28, The Assignment, mga kapitulo 1–3, ug ang workbook, mga kapitulo 1–2.",
    "How long does the syllabus say to plan for reading for each class session?": "Unsa ka dugay ang gisulti sa syllabus nga iplano sa pagbasa alang sa matag klase?",
    "About 60 minutes": "Mga 60 ka minuto",
    "About 15 minutes": "Mga 15 ka minuto",
    "About 3 hours": "Mga 3 ka oras",
    "Under Readings, the syllabus says you should plan to read about 60 minutes for each class session.": "Sa Readings, ang syllabus nagsulti nga magplano og mga 60 ka minuto sa pagbasa alang sa matag klase.",
    "Week Two reading from The Core is which pages?": "Unsa nga mga panid sa The Core ang basahon sa Semana 2?",
    "Week Two lists Core pages 29–40, The Assignment chapters 4–6, and workbook chapters 3–4.": "Ang Semana 2 mao ang The Core, mga panid 29–40, The Assignment, mga kapitulo 4–6, ug ang workbook, mga kapitulo 3–4.",
    "Which video does the syllabus say to watch before class in Week Two?": "Unsa nga video ang gisulti sa syllabus nga tan-awon sa dili pa ang klase sa Semana 2?",
    "Ee-Taow. The Mouk Story.": "Ee-Taow. The Mouk Story.",
    "Week Two says to watch Gospel Map Talk before coming to class. Ee-Taow is listed under recommended reading, not as that week’s class video.": "Ang Semana 2 nagsulti nga tan-awon ang Gospel Map Talk sa dili pa ang klase. Ang Ee-Taow anaa sa girekomendar nga basahon, dili ang video sa maong klase.",
    "Which reading does Week Three add besides The Core, The Assignment, and the workbook?": "Unsa nga basahon ang gidugang sa Semana 3 gawas sa The Core, The Assignment, ug ang workbook?",
    "“Unreached People Groups” and Developing an AGWM Strategy for Response": "“Unreached People Groups” and Developing an AGWM Strategy for Response",
    "Path Unveiled": "Path Unveiled",
    "Week Three adds that reading to Core pages 41–50, The Assignment chapters 7–9, and workbook chapters 5–6. Path Unveiled and Gospel Stories are recommended reading, not that week’s required list. The added file is not posted on this site.": "Gidugang sa Semana 3 kana nga basahon sa The Core, mga panid 41–50, The Assignment, mga kapitulo 7–9, ug ang workbook, mga kapitulo 5–6. Ang Path Unveiled ug Gospel Stories girekomendar nga basahon. Wala gipatik ang dugang nga file niini nga site.",
    "The syllabus limit for the critical website review is:": "Ang limitasyon sa syllabus alang sa kritikal nga review sa website mao:",
    "Not to exceed 1,000 words": "Dili molapas sa 1,000 ka pulong",
    "Not to exceed 2,000 words": "Dili molapas sa 2,000 ka pulong",
    "Not to exceed 500 words": "Dili molapas sa 500 ka pulong",
    "The Week Four short answer assignment says the website review is not to exceed 1,000 words. The 2,000-word limit belongs to the final paper.": "Ang mubo nga buluhaton sa Semana 4 nagsulti nga ang review sa website dili molapas sa 1,000 ka pulong. Ang limitasyon nga 2,000 ka pulong alang sa katapusang papel.",
    "Which question does the Week Five short essay ask you to answer?": "Unsa nga pangutana ang gipasulbad sa mubo nga sanaysay sa Semana 5?",
    "What happens to the unreached who never got the chance to hear about Jesus before they died? Do they have hope?": "What happens to the unreached who never got the chance to hear about Jesus before they died? Do they have hope?",
    "What is (has been) your temptation to not respond to God’s assignment in your life?": "What is (has been) your temptation to not respond to God’s assignment in your life?",
    "What does reaching the unreached mean to/for me? What is my part?": "What does reaching the unreached mean to/for me? What is my part?",
    "The Week Five short essay prints that question. It asks you to use the text, a Biblical reference, and at least one other scholarly reference. The other two questions are discussion questions in Week One and Week Six.": "Nasulat kana nga pangutana sa mubo nga sanaysay sa Semana 5. Gipangayo niini ang teksto, usa ka bersikulo sa Bibliya, ug labing menos usa pa ka akademikong reperensiya. Ang duha pa ka pangutana mga pangutana sa diskusyon sa Semana 1 ug Semana 6.",
    "The syllabus says the final essay is not to exceed:": "Ang syllabus nagsulti nga ang katapusang sanaysay dili molapas sa:",
    "2,000 words": "2,000 ka pulong",
    "1,000 words": "1,000 ka pulong",
    "250 words": "250 ka pulong",
    "The syllabus says the final essay is not to exceed 2,000 words. It is worth 250 points. The 1,000-word limit is the website review in Week Four.": "Ang syllabus nagsulti nga ang katapusang sanaysay dili molapas sa 2,000 ka pulong. Kini 250 ka puntos. Ang limitasyon nga 1,000 ka pulong mao ang review sa website sa Semana 4.",
    "The final paper starts from this statement in the syllabus. What does it ask next?": "Ang katapusang papel nagsugod niini nga hugpong sa syllabus. Unsa ang sunod nga pangutana?",
    "What is my responsibility?": "Unsa ang akong responsibilidad?",
    "What is the grade scale?": "Unsa ang iskala sa grado?",
    "What is the attendance rule?": "Unsa ang lagda sa pagtambong?",
    "The final paper says: if we believe that 3 billion people live without the Gospel and the church has the responsibility to reach them, what is my responsibility?": "Ang katapusang papel nagsulti: kung mitoo kita nga 3 ka bilyon ka tawo ang nabuhi nga walay Ebanghelyo ug responsibilidad sa iglesya ang pag-abot kanila, unsa ang akong responsibilidad?"
  };

  function readLine(en, lang) {
    var mark = "Read: Textbook: ";
    if (en.indexOf(mark) !== 0) return null;
    var rest = en.slice(mark.length);
    var book = rest.indexOf(", ");
    if (book < 0) return null;
    var name = rest.slice(0, book);
    var tail = rest.slice(book + 2);
    if (lang === "fil") {
      var unit = tail.replace(/^pages /, "mga pahina ").replace(/^chapters /, "mga kabanata ").replace(/^chapter /, "kabanata ");
      return "Basahin: Aklat-teksto: " + name + ", " + unit;
    }
    var unitCeb = tail.replace(/^pages /, "mga panid ").replace(/^chapters /, "mga kapitulo ").replace(/^chapter /, "kapitulo ");
    return "Basaha: Libro-teksto: " + name + ", " + unitCeb;
  }

  function readTitle(en, lang) {
    var lead = "Read: “Unreached People Groups” and Developing an AGWM Strategy for Response";
    if (en !== lead) return null;
    return lang === "fil"
      ? "Basahin: “Unreached People Groups” and Developing an AGWM Strategy for Response"
      : "Basaha: “Unreached People Groups” and Developing an AGWM Strategy for Response";
  }

  function apply(node) {
    if (!node || typeof node !== "object") return;
    if (typeof node.en === "string" && !node.fil) {
      node.fil = fil[node.en] || readLine(node.en, "fil") || readTitle(node.en, "fil") || node.en;
      node.ceb = ceb[node.en] || readLine(node.en, "ceb") || readTitle(node.en, "ceb") || node.en;
    }
    Object.keys(node).forEach(function (key) {
      var value = node[key];
      if (value && typeof value === "object") apply(value);
    });
  }

  [1, 2, 3, 4, 5, 6].forEach(function (n) {
    var key = "Week " + n + " Class Recording";
    fil[key] = "Recording ng klase, Linggo " + n;
    ceb[key] = "Recording sa klase, Semana " + n;
  });

  if (window.MOE_COURSE) apply(window.MOE_COURSE);
  if (window.MOE_QUIZ) apply(window.MOE_QUIZ);
})();
