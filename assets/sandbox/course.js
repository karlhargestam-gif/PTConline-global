/* Published Missiology facts only. Titles and URLs come from content/courses/missiology.json. */
window.MOE_COURSE = {
  weeksCount: 6,
  coreBytesLabel: "8.7 MB",
  materials: [
    { title: { en: "Missiology of Unreached People Groups Class Syllabus", es: "Programa del curso: Misiología de los grupos étnicos no alcanzados", pt: "Programa do curso: Missiologia dos povos não alcançados" }, href: "/assets/syllabi/missiology-syllabus.pdf", size: "230 KB", kind: "pdf" },
    { title: { en: "Textbook: The Core", es: "Libro de texto: The Core", pt: "Livro-texto: The Core" }, href: "/assets/resources/the-core.pdf", size: "8.7 MB", kind: "pdf" },
    { title: { en: "Textbook: The Assignment", es: "Libro de texto: The Assignment", pt: "Livro-texto: The Assignment" }, href: "/assets/resources/the-assignment.pdf", size: "1.4 MB", kind: "pdf" },
    { title: { en: "Textbook: The Assignment Workbook", es: "Libro de texto: The Assignment Workbook", pt: "Livro-texto: The Assignment Workbook" }, href: "/assets/resources/the-assignment-workbook.pdf", size: "519 KB", kind: "pdf" },
    { title: { en: "Gospel Stories", es: "Historias del evangelio", pt: "Histórias do evangelho" }, href: "/assets/resources/gospel-stories.pdf", size: "251 KB", kind: "pdf" },
    { title: { en: "Shorthand Gospel Story", es: "Historia abreviada del evangelio", pt: "História resumida do evangelho" }, href: "/assets/resources/shorthand-gospel.pdf", size: "8 KB", kind: "pdf" }
  ],
  godsStory: { href: "/resources/gods-story/" },
  orientationVideo: {
    title: { en: "Orientation Video", es: "Video de orientación", pt: "Vídeo de orientação" },
    src: "https://www.dropbox.com/s/ocbeb795lqkazli/MOE%20Orientation%202021.mp4?raw=1",
    tracks: [{ src: "/assets/orientation_pt.vtt", srclang: "pt", label: "Português" }]
  },
  weeks: [
    week(1, "The Assignment", "La asignación", "A tarefa", "https://www.dropbox.com/s/stiiuic5omhlo2v/Missiology%20of%20Unreached.Week%201.mp4?raw=1", "Discussion: The Assignment", "Discusión: La asignación", "Discussão: A tarefa", [
      { en: "GSEC presentation, 2016", es: "GSEC presentation, 2016", pt: "GSEC presentation, 2016", posted: false }
    ]),
    week(2, "Open Heaven", "Cielo abierto", "Céu aberto", "https://www.dropbox.com/s/kz0g45hn9rxwqw8/Missiology%20of%20Unreached.Week%202.mp4?raw=1", "Discussion: Open Heaven", "Discusión: Cielo abierto", "Discussão: Céu aberto", [
      { en: "Gospel Map Talk", es: "Charla del mapa del evangelio", pt: "Conversa sobre o mapa do evangelho", href: "https://vimeo.com/113801439", posted: true }
    ]),
    week(3, "Jesus Satisfied", "Jesús satisfecho", "Jesus satisfeito", "https://www.dropbox.com/s/mfoybj0hagyf5p4/Missiology%20of%20Unreached.Week%203.mp4?raw=1", "Discussion: Jesus Satisfied", "Discusión: Jesús satisfecho", "Discussão: Jesus satisfeito", []),
    week(4, "Unfinished Assignment", "La asignación inconclusa", "A tarefa inacabada", "https://www.dropbox.com/s/g94rpsu09a2dkvl/Missiology%20of%20Unreached.Week%204.mp4?raw=1", "Discussion: Unfinished Assignment", "Discusión: La asignación inconclusa", "Discussão: A tarefa inacabada", [
      { en: "UPG/UUPG Review", es: "Repaso de UPG/UUPG", pt: "Revisão de UPG/UUPG", posted: false }
    ]),
    week(5, "Gospel Basics", "Fundamentos del evangelio", "Fundamentos do evangelho", "https://www.dropbox.com/s/bedvs527j1lm704/Missiology%20of%20Unreached.Week%205.mp4?raw=1", "Discussion: Gospel Basics", "Discusión: Fundamentos del evangelio", "Discussão: Fundamentos do evangelho", [
      { en: "Short Essay", es: "Ensayo breve", pt: "Redação curta", posted: false },
      { en: "Telling My Story", es: "Telling My Story", pt: "Telling My Story", posted: false }
    ]),
    week(6, "He Will Lead", "Él guiará", "Ele guiará", "https://www.dropbox.com/s/11rwbtto4y3ek3z/Missiology%20of%20Unreached.Week%206.mp4?raw=1", "Discussion: He Will Lead", "Discusión: Él guiará", "Discussão: Ele guiará", [
      { en: "Final Paper", es: "Trabajo final", pt: "Trabalho final", posted: false }
    ])
  ]
};

function week(n, en, es, pt, src, dEn, dEs, dPt, extras) {
  return {
    n: n,
    title: { en: en, es: es, pt: pt },
    video: {
      title: { en: "Week " + n + " Class Recording", es: "Grabación de la clase de la semana " + n, pt: "Gravação da aula da semana " + n },
      src: src,
      tracks: ["en", "es", "pt"].map(function (code) {
        return { src: "/assets/subtitles/missiology_w" + n + "_" + code + ".vtt", srclang: code, label: code === "en" ? "English" : code === "es" ? "Español" : "Português" };
      })
    },
    readingsTitle: { en: "Readings: Week " + n, es: "Lecturas: Semana " + n, pt: "Leituras: Semana " + n },
    workbookTitle: { en: "Assignment Workbook: Week " + n, es: "Cuaderno de tareas: Semana " + n, pt: "Caderno de tarefas: Semana " + n },
    discussion: { en: dEn, es: dEs, pt: dPt },
    extras: extras
  };
}
