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
check("assignment length", engine.assignmentReady("x".repeat(40), 40) && !engine.assignmentReady("short", 40));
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

if (problems.length) {
  console.error(problems.join("\n"));
  process.exit(1);
}
console.log("step player check ok");
