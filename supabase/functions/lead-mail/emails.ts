/** The quiz follow-up emails: content and rendering. Pure, so it is unit-tested. */
declare const EXAM: { scoredItems: number; passPercent: number; timeMinutes: number; sections: { code: string; name: string; items: number }[] };

const SITE = "https://www.readylineprep.com";

export interface Lead { id: number; email: string; score: number | null; total: number | null; weak: string[]; token: string; step: number }

/** Days after the previous email that each step is sent. Step 0 goes out right away. */
export const DELAY_DAYS = [0, 2, 3, 5];

export interface Email { subject: string; lines: (string | { link: string; label: string })[] }

const link = (path: string, step: number) =>
  `${SITE}${path}${path.includes("?") ? "&" : "?"}utm_source=email&utm_medium=email&utm_campaign=quiz_followup&utm_content=step${step}`;

const sectionName = (code: string) => EXAM.sections.find((s) => s.code === code)?.name ?? code;
const biggest = () => [...EXAM.sections].sort((a, b) => b.items - a.items)[0]!;

/** The four follow-up emails. Plain, short, and every number comes from the exam blueprint. */
export function compose(lead: Lead, step: number): Email {
  const weak = lead.weak.slice(0, 3).map(sectionName);
  if (step === 0) {
    const score = lead.score !== null && lead.total ? `${lead.score} of ${lead.total}` : "your score";
    return {
      subject: `Your NJ Life quiz results: ${score}`,
      lines: [
        "Hi,",
        `Thanks for taking the Readyline practice quiz. You got ${score}. The exam's passing score is ${EXAM.passPercent}%.`,
        weak.length
          ? `The sections to work on first: ${weak.join(", ")}.`
          : "You didn't miss a section on this sample, which is a good sign. Ten questions is a small sample, so the next step is confirming it across every topic.",
        "The full course has a short lesson for every topic, adaptive practice that focuses on what you miss, and a pass prediction once it has enough of your answers to be sure. It's free during the beta.",
        { link: link("/app?signup", 0), label: "Create your free account" },
        "Over the next two weeks I'll send three more short emails on how the exam works and how to study for it.",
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
        ...EXAM.sections.map((s) => `${s.name}: ${s.items} questions`),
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

export function render(e: Email, unsubscribeUrl: string, address: string): { html: string; text: string } {
  const footer = `You're getting this because you took the Readyline practice quiz and asked for study emails. Unsubscribe: ${unsubscribeUrl}\nReadyline, ${address}`;
  const text = [...e.lines.map((l) => (typeof l === "string" ? l : `${l.label}: ${l.link}`)), "", "Val at Readyline", "", footer].join("\n\n");
  const body = e.lines
    .map((l) =>
      typeof l === "string"
        ? `<p style="margin:0 0 16px">${esc(l)}</p>`
        : `<p style="margin:0 0 20px"><a href="${esc(l.link)}" style="display:inline-block;background:#1F4FD8;color:#ffffff;text-decoration:none;padding:12px 20px;border-radius:8px;font-weight:600">${esc(l.label)}</a></p>`,
    )
    .join("");
  const html = `<!doctype html><html><body style="margin:0;padding:24px;background:#ffffff;font:16px/1.55 -apple-system,Segoe UI,Arial,sans-serif;color:#0E1A33"><div style="max-width:560px;margin:0 auto">${body}<p style="margin:0 0 32px">Val at Readyline</p><p style="font-size:13px;color:#5B6680;border-top:1px solid #E3E8F2;padding-top:16px">You're getting this because you took the Readyline practice quiz and asked for study emails. <a href="${esc(unsubscribeUrl)}" style="color:#5B6680">Unsubscribe</a>.<br>Readyline, ${esc(address)}</p></div></body></html>`;
  return { html, text };
}

