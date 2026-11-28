import { fileURLToPath } from "node:url";
import { validateContent } from "./validate";
import { validateLessons } from "../learn/validate";

const root = fileURLToPath(new URL("../../content", import.meta.url));
const r = validateContent(root);
const lessons = validateLessons(root);
const all = [...r.findings, ...lessons.findings];
const errors = all.filter((f) => f.level === "error");
const warns = all.filter((f) => f.level === "warn");

for (const f of [...errors, ...warns]) console.log(`${f.level.toUpperCase().padEnd(5)} ${f.where}  ${f.message}`);
console.log(
  `\n${r.facts} facts, ${r.items} items, ${r.verified.length} verified, ${lessons.lessons} lessons. Key positions A/B/C/D: ${r.answerPositions.join("/")}. ` +
    `${errors.length} errors, ${warns.length} warnings.`,
);
process.exit(errors.length ? 1 : 0);
