# ptconline.global

Multilingual catalog for the Pentecostal Theological Consortium. The public site is static HTML in English, Spanish and Portuguese. Vercel serves the files at the repository root. There is no application server.

No references to AI on this site (owner's rule).

Mission One Eleven courses are open courseware. Messenger College courses are overviews only. Enrollment, progress and certificates belong in a learning system, described in `ARCHITECTURE.md`.

## Edit content, then build

```bash
python3 scripts/build.py
python3 .github/scripts/site_check.py --host ptconline.global
```

`scripts/build.py --check` exits with an error when a generated page does not match the content model. The site-check workflow runs that before the link check.

| Path | What it controls |
|---|---|
| `content/site.json` | Shared UI strings, the Messenger lock notice, and partner URLs |
| `content/pages.json` | About, Contact, How to enroll, Privacy, Terms, Copyright |
| `content/courses/*.json` | One file per course |
| `src/partials/*.tpl` | Head, home and course banners, footers, and week-block markup |
| `assets/css/` | Fonts, site chrome, home page, course pages |

The lock sentence is `lockNotice` in `content/site.json`. Change it there and rebuild. Every locked page and the Messenger catalog read that field.

## Course file

```json
{
  "id": "missiology",
  "provider": "moe",
  "order": 1,
  "canvas": "https://canvaslite.instructure.com/courses/15690",
  "title": { "en": "", "es": "", "pt": "" },
  "description": { "en": "", "es": "", "pt": "" },
  "teachingLanguage": { "en": "English", "es": "Inglés", "pt": "Inglês" },
  "level": { "en": "Open courseware", "es": "Curso abierto", "pt": "Curso aberto" },
  "weeks": 6,
  "blocks": []
}
```

`provider` is `moe` or `messenger`. A Messenger course sets `"locked": true` and leaves `blocks` empty. The build will not print readings, videos or files for a locked course.

The course page is the self-paced course. Its primary button, “Start the course, self-paced, free, no login”, opens Week 1 on this site (or the first section when the course has no weeks). Canvas is an optional live, teacher-led cohort: Zoom or online classes with a teacher, plus discussion, assignments and a certificate. A live cohort opens once at least 10 students sign up; the course page points them to the enrollment page. The existing `canvas` URL stays on the page.

Optional `canvasJoin` points the cohort button at a join link. Use a full URL, a bare join code, or both:

```json
"canvasJoin": "https://canvaslite.instructure.com/enroll/ABC123"
```

```json
"canvasJoin": "ABC123"
```

```json
"canvasJoin": { "href": "https://canvaslite.instructure.com/enroll/ABC123", "code": "ABC123" }
```

A bare code becomes `https://<canvas host>/enroll/<code>` from that course’s `canvas` URL, and the code is printed next to the how-to-join note. Until `canvasJoin` is set, the cohort button uses `canvas`. “Open this course in Canvas” keeps linking to `canvas` either way.

An assignment, discussion or quiz with no file of its own explains that the reading or class on this page stays open for self-paced study, and that submission or discussion happens in the live Canvas class. The build links readings and quizzes to textbooks posted on the course, workbook tasks to the workbook, story tasks to the gospel files, and discussions to a video in the same week. Set `onSite` when a week should point at a specific file instead:

```json
{ "kind": "assignment", "title": { "en": "Readings: Week 1", "es": "", "pt": "" }, "onSite": ["/assets/resources/the-core.pdf"] }
```

A block is either a week or a section:

```json
{ "kind": "week", "n": 1, "title": { "en": "The Assignment", "es": "", "pt": "" }, "items": [] }
{ "kind": "section", "title": { "en": "Welcome", "es": "", "pt": "" }, "items": [] }
```

Week blocks render as `Week N: Title`. An item is a `video`, `reading`, `workbook`, `slides`, `assignment`, `discussion`, `quiz`, `syllabus` or `note`. Give it `href` or `src` when a file or recording exists. `"status": "unavailable"` prints Unavailable and does not link a file. Local files under `/assets/` get their size from the file on disk at build time.

To add a course, add `content/courses/<id>.json` and run the build. The catalog, sitemap and language switcher pick it up from that file.

`scripts/extract_courses.py` was the one-time migration from the old hand-written pages. Do not run it again. It would read the generated HTML and overwrite the JSON.

## Brand

This preview uses a minimal white, black, and gray palette. The page is `#FFFFFF`. Secondary surfaces are `#F5F5F7`. Type is `#1D1D1F`, with muted text `#55555A`. Hairlines are `#E5E5EA`. The PCG bar is `#000000` and other dark bands are `#111111`. The accent is the existing GIVE red `#d42a1b` (`--brand` in `assets/css/tokens.css`). Headings and text use the system sans stack (SF Pro when the device has it, then self-hosted Open Sans). No font is loaded from a CDN. The white wordmark is `assets/moe/MOE_logo_white_official.png` and is used only on the dark banner. The red wordmark is `assets/moe/MOE_logo_red_official.png` and is used on light catalog surfaces. Do not recolor either file.

Lato, Open Sans and Crimson Text are under the SIL Open Font License. See `assets/fonts/OFL.txt`.

## What is not in this repo

Student accounts, grades, quizzes and certificates are not implemented. Canvas remains the place cohorts turn work in. Messenger College credit stays on the college site.
