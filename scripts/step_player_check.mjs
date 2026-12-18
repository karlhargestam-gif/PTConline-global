import { readFileSync } from "node:fs";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const engine = require("../assets/js/step-engine.js");
const samples = JSON.parse(readFileSync(new URL("./data/step-courses/nearer-to-god.samples.json", import.meta.url), "utf8"));
const course = JSON.parse(readFileSync(new URL("./data/step-courses/nearer-to-god.json", import.meta.url), "utf8"));
const html = readFileSync(new URL("../minister-studies/exhorter/nearer-to-god/index.html", import.meta.url), "utf8");

const problems = [];
function check(name, ok) {
  if (!ok) problems.push(name);
}

const questions = samples.quiz.questions;
const pass = engine.scoreQuiz(questions, [0, 1, 2, 1, 1], samples.quiz.passMark);
const fail = engine.scoreQuiz(questions, [0, 1, 2, 0, 1], samples.quiz.passMark);
check("sample pass is 80", pass.percent === 80 && pass.passed);
check("sample fail is under 80", fail.percent < 80 && !fail.passed);
check("best score keeps the higher mark", engine.bestScore(80, 60) === 80);
check("assignment length", engine.assignmentReady("I will go.") && !engine.assignmentReady("   "));
check("assignment minimum", engine.assignmentReady("I will go.", 40) === false && engine.assignmentReady("x".repeat(40), 40));
check("folder language wins", engine.languageFromLocation("/es/courses/acts/", "?lang=pt") === "es");
check("query language is next", engine.languageFromLocation("/courses/acts/", "?lang=fr") === "fr");
check("english is the fallback", engine.languageFromLocation("/courses/acts/", "") === "en");
check("menu codes", engine.MENU_CODES.length === 35 && engine.languageFromLocation("/zh-Hans/courses/acts/", "?lang=en") === "zh-Hans");
check("native folder", engine.languageFromLocation("/nv/minister-studies/", "") === "nv");
const shell = { units: [{ title: "U", chapters: [{ title: "C", activities: [
  { type: "Reading", title: "Soon", body: { kind: "coming" } },
  { type: "Video", title: "Watch", body: { kind: "video", src: "https://example.com/a.mp4" } }
]}]}]};
const shellItems = engine.flatten(shell);
check("placeholder is outside progress", engine.isPlaceholder(shellItems[0]) && engine.progressPair([1], shellItems).percent === 100);
check("empty shell does not certify", engine.certificateReady(engine.flatten({ units: [{ chapters: [{ activities: [{ title: "Soon", body: { kind: "coming" } }] }] }] }), { done: [0], quizzes: {} }) === false);
check("a course with no quiz certifies", engine.certificateReady(shellItems, { done: [1], quizzes: {} }));
const missed = engine.missedQuestions([{ text: "One", choices: ["a", "b"], answer: 1, explain: "b" }], [0]);
check("missed review names the question", missed.length === 1 && missed[0].picked === "a" && missed[0].correct === "b");
const code = engine.exportCode({ courses: { acts: { done: [0], title: "café" } } });
check("progress code round trip", engine.importCode(code).courses.acts.title === "café");
check("samples are marked sample", samples.status === "sample");
check("public course has no sample prompt", !JSON.stringify(course).includes("Build-check sample"));
check("page has no sample prompt", !html.includes("Build-check sample"));
check("page does not embed a video frame", !html.includes("youtube.com/embed") && !html.includes("youtube-nocookie.com/embed"));
check("page stays noindex", html.includes('content="noindex, follow"'));
check("page has the outline and the continue button", html.includes(">Start course<") && html.includes("Complete &amp; continue") && html.includes("Complete all units."));
check("course code and level", course.code === "E107" && course.level === "Exhorter");

const items = engine.flatten(course);
const quizzes = {};
items.forEach(function (item) {
  if (item.assessment && item.assessment.kind === "quiz") quizzes[item.assessment.id] = { passed: false, best: 0 };
});
check("coming quizzes do not issue a certificate", engine.quizzesReady(items, quizzes) === false);
const number = engine.certificateNumber("2026-12-16", "K7M3");
check("certificate number", number === "20261216-K7M3");
const pdfBytes = engine.pdfBytes(["Certificate of Completion", course.credentialLine]);
const pdf = typeof pdfBytes === "string" ? pdfBytes : new TextDecoder("latin1").decode(pdfBytes);
check("pdf starts with the pdf header", pdf.startsWith("%PDF-1.4"));
check("pdf names the credential line", pdf.includes("Pentecostal Church of God leadership"));
const tfOrder = engine.choiceOrder(["False", "True"], 7);
check("true and false stay in natural order", tfOrder.join() === "1,0");
const shuffleA = engine.choiceOrder(["a", "b", "c", "d"], 1);
const shuffleB = engine.choiceOrder(["a", "b", "c", "d"], 99);
check("quiz choices leave index order", shuffleA.join() !== "0,1,2,3" || shuffleB.join() !== "0,1,2,3");
check("shuffled choices keep every index", shuffleA.slice().sort().join() === "0,1,2,3");
const merged = engine.mergeStore(
  { courses: { c: { done: [0], answers: { "1": "short note" }, quizzes: { q: { best: 40, passed: false, attempts: 1 } } } } },
  { courses: { c: { done: [1], answers: { "1": "a longer reflection from this device" }, quizzes: { q: { best: 90, passed: true, attempts: 1 } } } } }
);
check("restore unions completed steps", merged.courses.c.done.indexOf(0) >= 0 && merged.courses.c.done.indexOf(1) >= 0);
check("restore keeps the longer reflection", merged.courses.c.answers["1"] === "a longer reflection from this device");
check("restore keeps the higher quiz score", merged.courses.c.quizzes.q.best === 90 && merged.courses.c.quizzes.q.passed === true);
const kept = engine.mergeStore(
  { courses: { c: { answers: { "1": "the longer newer note" } } } },
  { courses: { c: { answers: { "1": "old" } } } }
);
check("restore does not replace a longer reflection with a shorter one", kept.courses.c.answers["1"] === "the longer newer note");
check("empty incoming reflection stays put", engine.longerText("kept on this device", "") === "kept on this device");
check("equal length keeps the newer reflection", engine.longerText("same", "same") === "same");

if (problems.length) {
  console.error(problems.join("\n"));
  process.exit(1);
}
console.log("step player check ok");
