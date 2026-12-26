/** The quiz follow-up emails: content and rendering. Pure, so it is unit-tested. */
declare const EXAM: { scoredItems: number; passPercent: number; timeMinutes: number; sections: { code: string; name: string; items: number }[] };
/** The sample quiz questions, baked in at build time from the same bank as the website. */
declare const QUIZ: { id: string; stem: string; options: string[]; answer: number; explanation: string; citation: string }[];

const SITE = "https://www.readylineprep.com";

export interface Lead {
  review_requested_at?: string | null;
  id: number; email: string; score: number | null; total: number | null; weak: string[]; token: string; step: number;
  quiz?: string[]; answers?: number[];
}

/** Days after the previous email that each step is sent. Step 0 goes out right away. */
export const DELAY_DAYS = [0, 2, 3, 5];

export interface ReviewItem { n: number; stem: string; chose: string | null; correct: string; right: boolean; explanation: string; citation: string }
export type Line =
  | string
  | { link: string; label: string }
  | { heading: string }
  | { review: ReviewItem }
  | { list: string[] }
  | { callout: string; sub: string };
export interface Email { subject: string; lines: Line[] }

/** The lead's own quiz, question by question. Questions no longer in the quiz are skipped. */
export function review(lead: Lead): ReviewItem[] {
  const byId = new Map(QUIZ.map((q) => [q.id, q]));
  const out: ReviewItem[] = [];
  (lead.quiz ?? []).forEach((id, i) => {
    const q = byId.get(id);
    if (!q) return;
    const a = lead.answers?.[i];
    const chose = a !== undefined && a >= 0 && a < q.options.length ? (q.options[a] ?? null) : null;
    out.push({ n: out.length + 1, stem: q.stem, chose, correct: q.options[q.answer] ?? "", right: a === q.answer, explanation: q.explanation, citation: q.citation });
  });
  return out;
}

const link = (path: string, step: number) =>
  `${SITE}${path}${path.includes("?") ? "&" : "?"}utm_source=email&utm_medium=email&utm_campaign=quiz_followup&utm_content=step${step}`;

const sectionName = (code: string) => EXAM.sections.find((s) => s.code === code)?.name ?? code;
const biggest = () => [...EXAM.sections].sort((a, b) => b.items - a.items)[0]!;

/** The four follow-up emails. Plain, short, and every number comes from the exam blueprint. */
/** step 0 is the answer review; `retake` is the same review after someone takes the quiz again. */
export function compose(lead: Lead, step: number, retake = false): Email {
  const weak = lead.weak.slice(0, 3).map(sectionName);
  if (step === 0 || retake) {
    const score = lead.score !== null && lead.total ? `${lead.score} of ${lead.total}` : "your score";
    const items = review(lead);
    return {
      subject: retake ? "Your new answer review" : "Your answer review and NJ Life Study Toolkit",
      lines: [
        "Hi,",
        retake ? "Thanks for taking the Readyline practice quiz again. Here's how you did this time." : "Thanks for taking the Readyline practice quiz. Here's how you did.",
        { callout: `You got ${score}`, sub: `The exam's passing score is ${EXAM.passPercent}%.` },
        ...(weak.length
          ? ["Work on these sections first:", { list: weak } as Line]
          : ["You didn't miss a section on this sample, which is a good sign. Ten questions is a small sample, so the next step is confirming it across every topic."]),
        { heading: "Your free study toolkit" },
        "How the exam is built, the key numbers to memorize (deadlines, ages, dollar limits) and a 14-day study plan. Save it as a PDF to keep it handy.",
        { link: link("/study-toolkit", 0), label: "Open the NJ Life Study Toolkit" },
        ...(items.length ? [{ heading: "Your answer review" } as Line, ...items.map((r) => ({ review: r }) as Line)] : []),
        { heading: "Ready for the whole exam?" },
        "The full course has a short lesson for every topic, adaptive practice that focuses on what you miss, and a pass prediction once it has enough of your answers to be sure. It's free during the beta.",
        { link: link("/app?signup", 0), label: "Create your free account" },
        ...(retake ? [] : ["Over the next two weeks I'll send three more short emails on how the exam works and how to study for it."]),
      ],
    };
  }
  if (step === 1) {
    const big = biggest();
    return {
      subject: "How the NJ Life exam is built",
      lines: [
        "Hi,",
        `The New Jersey Life Producer exam has ${EXAM.scoredItems} scored questions, a ${EXAM.timeMinutes}-minute time limit and a ${EXAM.passPercent}% passing score. The questions are split across ${EXAM.sections.length} sections:`,
        { list: EXAM.sections.map((s) => `${s.name}: ${s.items} questions`) },
        `The biggest section is ${big.name}, with ${big.items} questions. Plan your time the same way the exam does: more hours where the questions are.`,
        { link: link("/nj-life-exam", 1), label: "See every topic in each section" },
      ],
    };
  }
  if (step === 2) {
    return {
      subject: "Study the rule, not the wording",
      lines: [
        "Hi,",
        "Most exam questions test a rule from New Jersey insurance law dressed up as a short story about a client. If you memorize the wording of practice questions, a reworded story on exam day throws you off. If you know the rule, any version of the question is easy.",
        "That's why every Readyline lesson shows the actual line of law behind each rule, and the practice questions change the story while testing the same rule.",
        "A quick test: if you can explain a rule in one sentence without looking, you know it. If you can only recognize the right answer, you don't yet.",
        { link: link("/app", 2), label: "Pick up where you left off" },
      ],
    };
  }
  return {
    subject: "When to book your exam",
    lines: [
      "Hi,",
      "The most common mistake is booking the exam on a hunch. Retakes cost another exam fee and more weeks of waiting.",
      "Readyline estimates your chance of passing from your answers. It only shows the estimate after you've covered most of the exam and its predictions have checked out against your actual answers. Until then, it tells you what's missing.",
      "Book the exam when the estimate is high and steady across a few days, not after one good session.",
      { link: link("/app", 3), label: "Check your readiness" },
      "If a friend is studying too, your account has a referral link under Invite a friend. People who join with it get early access to Accident and Health prep when it launches.",
    ],
  };
}

const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

const reviewText = (r: ReviewItem) =>
  [`${r.n}. ${r.stem}`, r.right ? `You got it: ${r.correct}` : `You chose: ${r.chose ?? "no answer"}. Correct answer: ${r.correct}`, r.explanation, `Source: ${r.citation}`].join("\n");

const lineText = (l: Line) =>
  typeof l === "string"
    ? l
    : "link" in l
      ? `${l.label}: ${l.link}`
      : "heading" in l
        ? l.heading.toUpperCase()
        : "list" in l
          ? l.list.map((x) => `- ${x}`).join("\n")
          : "callout" in l
            ? `${l.callout}. ${l.sub}`
            : reviewText(l.review);

function lineHtml(l: Line): string {
  if (typeof l === "string") return `<p style="margin:0 0 16px">${esc(l)}</p>`;
  if ("link" in l)
    return `<p style="margin:0 0 20px"><a href="${esc(l.link)}" style="display:inline-block;background:#12402C;color:#ffffff;text-decoration:none;padding:12px 20px;border-radius:8px;font-weight:700">${esc(l.label)}</a></p>`;
  if ("heading" in l) return `<h2 style="margin:32px 0 12px;font-size:19px;line-height:1.3">${esc(l.heading)}</h2>`;
  if ("list" in l)
    return `<ul style="margin:0 0 20px;padding:0 0 0 20px">${l.list.map((x) => `<li style="margin:0 0 6px">${esc(x)}</li>`).join("")}</ul>`;
  if ("callout" in l)
    return `<div style="margin:0 0 20px;padding:18px 20px;background:#EEF4EE;border-radius:12px"><p style="margin:0;font-size:26px;line-height:1.2;font-weight:700">${esc(l.callout)}</p><p style="margin:6px 0 0;color:#48624F">${esc(l.sub)}</p></div>`;
  const r = l.review;
  const verdict = r.right
    ? `<span style="color:#1E7A4C;font-weight:700">You got it:</span> ${esc(r.correct)}`
    : `<span style="color:#A8321C;font-weight:700">You chose:</span> ${esc(r.chose ?? "no answer")}<br><span style="font-weight:600">Correct answer:</span> ${esc(r.correct)}`;
  return `<div style="margin:0 0 18px;padding:14px 16px;border:1px solid #DFE8DF;border-radius:10px"><p style="margin:0 0 8px;font-weight:600">${r.n}. ${esc(r.stem)}</p><p style="margin:0 0 8px">${verdict}</p><p style="margin:0 0 6px">${esc(r.explanation)}</p><p style="margin:0;font-size:13px;color:#48624F">${esc(r.citation)}</p></div>`;
}

export function render(e: Email, unsubscribeUrl: string, address: string): { html: string; text: string } {
  const notice = "You're getting this because you took the Readyline practice quiz and asked for study emails.";
  const footer = `Readyline, ${address}. ${notice} Unsubscribe: ${unsubscribeUrl}`;
  const text = [...e.lines.map(lineText), "Val at Readyline", "", footer].join("\n\n");
  const html = `<!doctype html><html><body style="margin:0;padding:24px;background:#ffffff;font:16px/1.55 -apple-system,Segoe UI,Arial,sans-serif;color:#12402C"><div style="max-width:560px;margin:0 auto"><p style="margin:0 0 28px;font-size:22px;font-weight:800;letter-spacing:-0.02em;line-height:1"><span style="display:inline-block;width:4px;height:15px;background:#262B28;margin-right:2px"></span><span style="display:inline-block;width:4px;height:15px;background:#262B28;margin-right:2px"></span><span style="display:inline-block;width:4px;height:15px;background:#262B28;margin-right:7px"></span><span style="color:#12402C">ready</span><span style="color:#1E7A4C">line</span></p>${e.lines.map(lineHtml).join("")}<p style="margin:8px 0 32px">Val at Readyline</p><p style="font-size:13px;color:#48624F;border-top:1px solid #DFE8DF;padding-top:16px">Readyline, ${esc(address)}. ${esc(notice)} <a href="${esc(unsubscribeUrl)}" style="color:#48624F">Unsubscribe</a>.</p></div></body></html>`;
  return { html, text };
}
