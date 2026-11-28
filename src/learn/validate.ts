/**
 * Lesson checks. A lesson that fails any error check does not ship. Run with `npm run content`.
 *
 * The rules that keep 77 lessons honest:
 *  - every fact exists, every block's facts belong to the lesson, every lesson fact is used
 *  - every number in the text is in a referenced fact, or declared as a story number
 *  - bank checks and traps point at real items whose fact is in the lesson; trap options are wrong options
 *  - prompts have 2 to 4 options and a valid answer; long lessons have the full plan
 *  - house style: no em dashes, no "Per <source>," openers
 */
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { join } from "node:path";
import type { FactDraft, ItemDraft, TopicFile } from "../content/schema";
import { WIDGETS, type Block, type Lesson, type Prompt } from "./schema";

export interface LessonFinding {
  level: "error" | "warn";
  where: string;
  message: string;
}

/** numbers as they appear in prose: 30, 6%, $1,800, 3 years -> "30", "6", "1800", "3" */
export function numbersIn(text: string): string[] {
  return [...text.matchAll(/\d[\d,]*(?:\.\d+)?/g)].map((m) => m[0].replace(/,/g, ""));
}

const textOf = (b: Block): string[] => {
  const p = (x?: Prompt) => (x ? [...(x.setup ?? []), x.question, ...x.options, x.right, x.wrong] : []);
  switch (b.type) {
    case "story":
      return [b.title, ...b.paragraphs];
    case "chat":
      return [...b.lines.map((l) => l.text), ...p(b.ask)];
    case "predict":
      return [b.title ?? "", ...p(b)];
    case "rule":
      return [b.big ?? "", b.title ?? "", ...b.paragraphs, ...(b.timeline ? [b.timeline.caption] : [])];
    case "tryit":
      return [b.title];
    case "traps":
      return b.traps.map((t) => t.why);
    case "cases":
      return b.cases.flatMap(p);
    case "numbers":
      return [b.title, ...b.rows.flatMap((r) => [r.value, r.label]), b.aid ?? ""];
    case "check":
      return [];
    case "wrapup":
      return [b.client, b.story?.text ?? ""];
  }
};

const factsOf = (b: Block): string[] => {
  switch (b.type) {
    case "story":
      return b.facts ?? [];
    case "chat":
      return b.ask?.facts ?? [];
    case "predict":
    case "rule":
    case "tryit":
      return b.facts;
    case "cases":
      return b.cases.flatMap((c) => c.facts);
    case "numbers":
      return b.rows.map((r) => r.fact);
    default:
      return [];
  }
};

export function loadLessons(root: string, exam = "nj-life"): Lesson[] {
  const dir = join(root, "exams", exam, "lessons");
  if (!existsSync(dir)) return [];
  return readdirSync(dir)
    .filter((f) => f.endsWith(".json"))
    .sort()
    .map((f) => JSON.parse(readFileSync(join(dir, f), "utf8")) as Lesson);
}

export function validateLessons(root: string, exam = "nj-life"): { lessons: number; findings: LessonFinding[] } {
  const findings: LessonFinding[] = [];
  const err = (where: string, message: string) => findings.push({ level: "error", where, message });
  const warn = (where: string, message: string) => findings.push({ level: "warn", where, message });

  const facts = new Map<string, FactDraft>();
  const items = new Map<string, { item: ItemDraft; fact: string }>();
  const topicsDir = join(root, "exams", exam, "topics");
  for (const f of readdirSync(topicsDir).filter((x) => x.endsWith(".json"))) {
    const t = JSON.parse(readFileSync(join(topicsDir, f), "utf8")) as TopicFile;
    for (const fact of t.facts) {
      facts.set(fact.id, fact);
      for (const it of fact.items) if (!it.retired) items.set(it.id, { item: it, fact: fact.id });
    }
  }
  const blueprint = JSON.parse(readFileSync(join(root, "exams", exam, "blueprint.json"), "utf8")) as {
    sections: { code: string; topics: { code: string }[] }[];
  };
  const topics = new Set(blueprint.sections.flatMap((s) => s.topics.map((t) => t.code)));

  const lessons = loadLessons(root, exam);
  const ids = new Set<string>();
  for (const l of lessons) {
    const w = l.id;
    if (ids.has(l.id)) err(w, "duplicate lesson id");
    ids.add(l.id);
    if (!topics.has(l.topic)) err(w, `topic ${l.topic} is not in the blueprint`);
    for (const f of l.facts) if (!facts.has(f)) err(w, `fact ${f} does not exist`);

    // numbers the lesson may use: those in its facts (statement and quote), plus declared story numbers
    const allowed = new Set<string>();
    for (const f of l.facts) {
      const fact = facts.get(f);
      if (fact) for (const n of [...numbersIn(fact.statement), ...numbersIn(fact.quote)]) allowed.add(n);
    }
    for (const s of l.storyNumbers) for (const n of numbersIn(s)) allowed.add(n);

    const used = new Set<string>();
    let checks = 0;
    l.blocks.forEach((b, i) => {
      const at = `${w} block ${i + 1} (${b.type})`;
      for (const f of factsOf(b)) {
        used.add(f);
        if (!l.facts.includes(f)) err(at, `uses fact ${f}, which is not in the lesson's facts`);
      }
      for (const t of textOf(b)) {
        if (t.includes("—")) err(at, "em dash in text");
        if (/^(Per|According to) /.test(t)) err(at, "text opens with a source name");
        for (const n of numbersIn(t)) if (!allowed.has(n)) err(at, `number ${n} is not in the lesson's facts or story numbers`);
      }
      const prompts = b.type === "predict" ? [b] : b.type === "cases" ? b.cases : b.type === "chat" && b.ask ? [b.ask] : [];
      for (const p of prompts) {
        if (p.options.length < 2 || p.options.length > 4) err(at, "a question needs 2 to 4 options");
        if (!(p.answer >= 0 && p.answer < p.options.length)) err(at, "answer index out of range");
        if (!p.facts.length) err(at, "a question must name the facts it tests");
        if (!p.right.trim() || !p.wrong.trim()) err(at, "a question needs both right and wrong feedback");
      }
      if (b.type === "check" || b.type === "traps") {
        const hit = items.get(b.item);
        if (!hit) err(at, `item ${b.item} does not exist or is retired`);
        else {
          used.add(hit.fact);
          if (!l.facts.includes(hit.fact)) err(at, `item ${b.item} tests fact ${hit.fact}, which is not in the lesson`);
          if (b.type === "traps")
            for (const t of b.traps) {
              if (t.option === hit.item.answer) err(at, `trap option ${t.option} is the correct answer`);
              if (t.option < 0 || t.option > 3) err(at, `trap option ${t.option} out of range`);
            }
        }
        if (b.type === "check") checks++;
      }
      if (b.type === "tryit" && !(WIDGETS as readonly string[]).includes(b.widget)) err(at, `unknown widget ${b.widget}`);
      if (b.type === "numbers" && b.rows.length < 2) err(at, "numbers needs at least 2 rows to compare");
    });
    for (const f of l.facts) if (!used.has(f)) err(w, `fact ${f} is listed but no block teaches or tests it`);
    if (!checks) err(w, "a lesson needs at least one bank check");
    if (l.blocks[l.blocks.length - 1]?.type !== "wrapup") err(w, "a lesson must end with a wrapup");
    if (l.length === "long") {
      const types = new Set(l.blocks.map((b) => b.type));
      for (const t of ["rule", "traps", "check"] as const) if (!types.has(t)) err(w, `a long lesson needs a ${t} block`);
      if (checks < 2) warn(w, "long lessons usually end with two bank checks");
    }
    if (l.length === "short" && l.blocks.length > 7) warn(w, "short lessons stay under 7 steps");
  }
  return { lessons: lessons.length, findings };
}
