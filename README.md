# FreeTestSeries – free TNPSC AE Electrical mock tests

> GATE EE is hidden for now: `data/gate-ee-mock-01.js` is kept but not listed in `data/index.js`. Add its entry back to show it again. The TNPSC Mixed Practice test (`data/tnpsc-ae-mixed-practice-01.js`) is hidden the same way.

Live site: https://freetestseries.github.io/

A free, static mock-test website. No server, no database, no cost.
The home page has a 3D animated three-phase motor (three.js, bundled in `vendor/`), 3D-tilt cards and scroll animations.

**Features:** test list with exam filter · instructions page · countdown timer with auto-submit ·
GATE-style question palette (answered / not answered / not visited / marked for review) ·
MCQ, MSQ and NAT questions · negative marking · resume after page refresh ·
result with section-wise analysis · solutions with explanations · attempt history (saved in the browser) ·
mobile-friendly.

## Run it on your computer
Open `index.html` in a browser. That's it.

## Put it online for free (GitHub Pages)
1. On the GitHub account `freetestseries`, create a **public** repository named exactly `freetestseries.github.io`.
2. Upload all files in this folder (keep the folder structure).
3. Repository → **Settings → Pages** → Source: *Deploy from a branch* → Branch: `main`, folder `/ (root)` → Save.
4. After a minute or two the site is live at `https://freetestseries.github.io/`.

(Netlify or Cloudflare Pages also work: drag and drop this folder.)

## After changing CSS or JS files
Raise the `?v=` number on the changed files in `index.html` and `test.html` (e.g. `?v=2` → `?v=3`) so visitors' browsers fetch the new version. The test list and test files always load fresh.

## Add a new test
1. Copy `data/gate-ee-mock-01.js` (GATE) or `data/tnpsc-ae-circuits-01.js` (TNPSC) to a new file,
   e.g. `data/gate-ee-mock-02.js`.
2. Change the key on the first line and the `id` to `gate-ee-mock-02` (lowercase letters, numbers and `-` only).
3. Edit the questions.
4. Add an entry for it in `data/index.js` (id, exam, category, subject, number, title, questions, marks, duration).

### Naming tests
- The home page has two groups: **Full Mock Tests** (`category: "full"`, the 3-hour, 200-question papers) and **Subject-wise Tests** (`category: "subject"`).
- Name each test `<Subject> – Test <n>` with id `tnpsc-ae-<subject-slug>-<nn>`, for example `Electrical Machines – Test 2` → `tnpsc-ae-machines-02`. Full mocks are `Full Mock Test <n>` → `tnpsc-ae-full-mock-<nn>`.
- Don't use booklet codes (EMC-05 etc.) in titles.
- If you rename a test, add `"old-id": "new-id"` to `data/aliases.js` so old links and students' saved results keep working.
- Tests sent as single-page HTML can be converted with `tools/convert-mock-page.py`.

### Question formats
```js
{ type: "mcq", marks: 1, text: "...", options: ["A", "B", "C", "D"], answer: 1, explanation: "..." }   // answer = index (0 = A)
{ type: "msq", marks: 2, text: "...", options: [...], answer: [0, 2], explanation: "..." }              // all correct indices
{ type: "nat", marks: 2, text: "...", answer: { min: 5.50, max: 5.58 }, explanation: "..." }          // accepted range
```
- `answerNotKnown: true` on the test adds TNPSC's option (E) "Answer not known" to every MCQ (scores 0, counted as not attempted).
- `figures: ["data:image/png;base64,..."]` on a question shows images under the question text and in the solutions.
- `negativeFraction` on the test: `1/3` for GATE (applied to MCQ only), `0` for TNPSC.
- Question text and explanations accept simple HTML: `<sub>`, `<sup>`, `<b>`, `<i>`, `<br>`, `<img src="...">`.

## Current exam patterns (check the latest official notification)
| | GATE EE | TNPSC AE (Electrical) |
|---|---|---|
| Paper | 65 Q, 100 marks, 3 h (GA 15 + EE 85) | Paper I: 200 Q, 300 marks, 3 h (degree-standard subject) |
| Types | MCQ, MSQ, NAT | MCQ |
| Negative | MCQ only: −1/3 (1-mark), −2/3 (2-mark) | None |

## Notes
- Answers are inside the JS files, so a tech-savvy user can read them. That is fine for free practice.
  For ranked or prize tests, move checking to a server (e.g. Supabase Edge Functions).
- Write your own questions or use official previous-year papers. Don't copy paid coaching material.

## Student login (Firebase)

Students sign in (Google or email + password) before they can see the tests. Every attempt is
saved to their account in Firestore, so their history, results and solutions are available on any device.

Login stays **off** until `js/firebase-config.js` has values; until then the site works without
login and keeps history in the browser only.

To switch it on:
1. Create a project at https://console.firebase.google.com (the free Spark plan is enough).
2. **Authentication → Sign-in method:** enable **Google** and **Email/Password**.
3. **Authentication → Settings → Authorized domains:** add `narenabi.github.io`.
4. **Firestore Database → Create database** (production mode, region `asia-south1`).
5. **Firestore → Rules:** paste the contents of `firestore.rules` and click **Publish**.
6. **Project settings → Your apps → Web (</>)**: register an app and copy the `firebaseConfig`
   values into `js/firebase-config.js`. These values are public identifiers, not secrets;
   the security rules are what protect each student's data.

Data layout: `users/{uid}` (name, email, last login) and `users/{uid}/attempts/{timestamp}`.
Students can only read and write their own data.

## Revision notes (Notes tab)
- `notes.html` lists every subject from `data/notes/index.js`; `note.html?s=<slug>` shows one subject's notes.
- To publish a subject: create `data/notes/<slug>.js` (copy `data/notes/circuits.js`), then in `data/notes/index.js` set its
  `status: "ready"`, `topics`, `minutes` and `updated`. Remove `sample: true` from Electrical Circuits when its real notes arrive.
- Building blocks inside a section's `html`: `.formula-grid` with `.formula` cards (`<span>label</span><b>equation</b>`),
  `.callout tip|trap|key`, `ul.points`, `table.note-table`, `<h4>` sub-headings and `<img>` figures.
- "Revised" ticks are saved in the student's browser (per account).
