/** Builds reports/lesson-effect.md from reports/lesson-effect-input.json (see scripts/sql/lesson-effect-export.sql). */
import { existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import type { TopicFile } from "../content/schema";
import { effectReport, lessonEffects, type EffectInput } from "./effect";
import { loadLessons } from "./validate";

const root = fileURLToPath(new URL("../..", import.meta.url));
const inputPath = join(root, "reports", "lesson-effect-input.json");
if (!existsSync(inputPath)) {
  console.error(`Missing ${inputPath}. Run scripts/sql/lesson-effect-export.sql and save its result there.`);
  process.exit(1);
}
const raw = JSON.parse(readFileSync(inputPath, "utf8"));
const data = raw.export ?? raw[0]?.export ?? raw;

// every item id ever written (retired ones too) maps to its fact, across all exams
const itemFact = new Map<string, string>();
for (const exam of readdirSync(join(root, "content", "exams"))) {
  const dir = join(root, "content", "exams", exam, "topics");
  if (!existsSync(dir)) continue;
  for (const f of readdirSync(dir).filter((x) => x.endsWith(".json"))) {
    const t = JSON.parse(readFileSync(join(dir, f), "utf8")) as TopicFile;
    for (const fact of t.facts) for (const it of fact.items) itemFact.set(it.id, fact.id);
  }
}
const catalog = loadLessons(join(root, "content")).map((l) => ({ id: l.id, title: l.title, facts: l.facts }));
const input: EffectInput = { events: data.events, lessons: data.lessons, itemFact, catalog };
const rows = lessonEffects(input);
mkdirSync(join(root, "reports"), { recursive: true });
writeFileSync(join(root, "reports", "lesson-effect.md"), effectReport(rows, Object.keys(data.lessons).length, new Date()));
const counts = rows.reduce<Record<string, number>>((a, r) => ((a[r.verdict] = (a[r.verdict] ?? 0) + 1), a), {});
console.log(`wrote reports/lesson-effect.md:`, counts);
