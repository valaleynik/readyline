/**
 * Lessons for the Learn tab. A lesson is data: a list of typed blocks drawn by one renderer.
 * Every block points at verified facts; the validator (./validate.ts) refuses a lesson whose
 * text uses a number its facts don't contain, unless the number is declared as part of the story.
 *
 * The author's guide with the short and long plans is content/exams/nj-life/lessons/README.md.
 */

/** a question asked inside the lesson (not from the bank): a prediction or a quick case */
export interface Prompt {
  /** optional story text shown above the question */
  setup?: string[];
  question: string;
  options: string[];
  answer: number;
  /** shown when the learner picks the answer */
  right: string;
  /** shown when they don't: always restates the rule */
  wrong: string;
  facts: string[];
}

export interface ChatLine {
  who: string;
  /** true for the learner's side (the producer) */
  me?: boolean;
  text: string;
}

export type Block =
  /** opening or story beat: plain paragraphs */
  | { type: "story"; part?: string; title: string; paragraphs: string[]; facts?: string[] }
  /** a conversation, optionally ending in a prediction */
  | { type: "chat"; part?: string; lines: ChatLine[]; ask?: Prompt }
  /** a prediction on its own, usually after a story twist */
  | ({ type: "predict"; part?: string; title?: string } & Prompt)
  /** the rule itself; `big` is the headline number or phrase */
  | { type: "rule"; big?: string; title?: string; paragraphs: string[]; timeline?: { start: string; mark: string; end: string; fill: number; caption: string }; facts: string[] }
  /** an interactive widget from the registry in WIDGETS */
  | { type: "tryit"; widget: (typeof WIDGETS)[number]; title: string; params: Record<string, number | string>; facts: string[] }
  /** swipe cards: real wrong options of a bank item, each with why it's wrong */
  | { type: "traps"; item: string; traps: { option: number; tag?: string; why: string }[] }
  /** one to three short cases with a question each */
  | { type: "cases"; part?: string; cases: Prompt[] }
  /** confusable numbers: shown first, then quizzed from memory on the next step (automatic) */
  | { type: "numbers"; part?: string; title: string; rows: { value: string; label: string; fact: string }[]; aid?: string }
  /** an exam-style question from the bank; the answer is logged as context "learn" */
  | { type: "check"; item: string }
  /** the close: an optional story line, what you'd tell a client; the recap is built from the lesson's facts */
  | { type: "wrapup"; story?: ChatLine; client: string };

export const WIDGETS = ["grace-calendar", "index-credit", "loss-protection"] as const;

export interface Lesson {
  id: string;
  exam: string;
  /** blueprint topic code, e.g. "II.2"; the chapter is its section */
  topic: string;
  /** order inside the topic */
  order: number;
  title: string;
  /** short: 3 to 4 minutes, one idea. long: the 4-part story for topics people get wrong */
  length: "short" | "long";
  /** every fact the lesson teaches; each must be used by a block, and each joins the learner's reviews */
  facts: string[];
  /**
   * Numbers that aren't the law: the story's (ages, amounts, dates) and deliberate wrong options
   * ("8% a year"). Any other number in the lesson's text must appear in one of its facts, so a
   * mistyped rule ("29 days") fails the check. Write them as they appear, e.g. "$250,000", "52".
   */
  storyNumbers: string[];
  blocks: Block[];
}

/** Rough minutes to finish a lesson: reading at 200 words a minute, 20 seconds per question to answer. */
export function lessonMinutes(lesson: Lesson): number {
  let words = 0;
  let questions = 0;
  const walk = (v: unknown, key = ""): void => {
    if (typeof v === "string") { if (!["type", "item", "who", "tag", "widget", "id"].includes(key)) words += v.split(/\s+/).filter(Boolean).length; }
    else if (Array.isArray(v)) v.forEach((x) => walk(x, key));
    else if (v && typeof v === "object") for (const [k, x] of Object.entries(v)) { if (k === "question") questions++; if (k !== "facts") walk(x, k); }
  };
  walk(lesson.blocks);
  questions += lesson.blocks.filter((b) => b.type === "check").length;
  return Math.max(2, Math.round(words / 200 + questions / 3));
}
