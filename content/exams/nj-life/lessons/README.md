# Lessons: the template

Every lesson is one JSON file here, named `<topic>-<order>-<slug>.json`, in the shape defined in `src/learn/schema.ts`. One renderer draws them all; `npm run content` checks them all. A lesson with an error does not ship.

The model lesson is `II.2-01-grace-period.json`. Copy it, then change the blocks.

## The two plans

**Long (about 7 minutes): for topics people get wrong.** A story in four parts, with a prediction before every rule.

| Step | Block | What it does |
| --- | --- | --- |
| 1 | `story` | The hook. One person, one problem, concrete details (age, amount, date). End before the answer. |
| 2 | `chat` + `ask` | Part 1. Someone calls the producer (the learner). The learner predicts. The tempting wrong option is the one people really pick. |
| 3 | `rule` | The rule, with `big` for the headline number and an optional `timeline`. |
| 4 | `predict` | Part 2. A twist in the story, then a prediction that applies the rule. |
| 5 | `tryit` | A widget from the registry: change the inputs, watch the result. |
| 6 | `traps` | Three real wrong options from a bank item, each with why it's wrong. Swipe cards, tap to flip. |
| 7 | `cases` | Part 3. One or two short cases on the learner's desk, one question each. |
| 8 | `numbers` | Part 4. Confusable numbers shown as facts; the next step quizzes them from memory with the facts hidden (automatic). |
| 9, 10 | `check` × 2 | Exam-style bank questions. Answers are logged with context "learn". |
| 11 | `wrapup` | Back to the story, what you'd tell a client. The recap and "added to your reviews" are built from the lesson's facts. |

**Short (3 to 4 minutes): for one clear idea.** `story` (two or three sentences) → `rule` → `predict` or `cases` → `check` → `wrapup`. Add `numbers` or `traps` only when the topic has them.

Use the long plan when the facts have contrasts, a number people confuse, or a bank item with a high miss rate. Otherwise short.

## Writing rules

- **Only verified facts.** List every fact in `facts`. Each block names the facts it teaches; each listed fact must be used. Every listed fact joins the learner's reviews when they finish.
- **Numbers are checked.** Every number in the text must appear in one of the lesson's facts. Story numbers (ages, amounts, dates) and deliberate wrong options ("8% a year") go in `storyNumbers`. A mistyped rule fails.
- **Make people think before telling them.** Prediction before rule. The wrong options should be the mistakes real learners make, not jokes.
- **Wrong feedback restates the rule.** "Not quite. It counts on the day it's mailed." Never just "Wrong."
- **Story people are invented and plain** (James, Dana, Maria). Never a real company or person. The learner is always the producer.
- **Traps come from the bank.** Point `traps.item` at a real item and pick its wrong options; the checker refuses the correct one.
- **Memory aids are labeled** "Memory aid:" so nobody mistakes them for the law.
- **House style:** no em dashes, no "Per <source>," openers, plain words. The exact legal wording lives in the source quote under each rule.
- **Personal callouts are automatic.** "You've missed this twice" comes from the learner's history, not the lesson file.

## Widgets

Interactive pieces are code, registered in `WIDGETS` in `src/learn/schema.ts`, and configured by `params`. Add a widget once and any lesson can use it.

| Widget | Params | Shows |
| --- | --- | --- |
| `grace-calendar` | `benefit`, `premium`, `deathDay` | A month to tap and a premium slider; the payout updates live, and days past the grace period point to the next lesson |
| `index-credit` | `gain`, `participation`, `cap`, `spread` | Tabs for participation, cap, spread, and participation then spread; only the sources' formulas, tested against their worked examples |
| `loss-protection` | `loss`, `buffer`, `floor` | One index loss, a buffer and a floor side by side |
