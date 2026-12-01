import { beforeAll, describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";

beforeAll(() => {
  const bp = JSON.parse(readFileSync("web/data/bank.json", "utf8")).blueprint;
  (globalThis as Record<string, unknown>).EXAM = {
    scoredItems: bp.scoredItems,
    passPercent: bp.passPercent,
    timeMinutes: bp.timeMinutes,
    sections: bp.sections.map((s: { code: string; name: string; items: number }) => ({ code: s.code, name: s.name, items: s.items })),
  };
});

const lead = { id: 1, email: "a@example.com", score: 6, total: 10, weak: ["V", "II"], token: "00000000-0000-0000-0000-000000000000", step: 0 };

describe("quiz follow-up emails", () => {
  it("has one email per step, each with a link and no em dashes", async () => {
    const { compose, render, DELAY_DAYS } = await import("../supabase/functions/lead-mail/emails");
    for (let step = 0; step < DELAY_DAYS.length; step++) {
      const e = compose(lead, step);
      expect(e.subject.length).toBeGreaterThan(5);
      expect(e.lines.some((l) => typeof l !== "string")).toBe(true);
      const { html, text } = render(e, "https://x.test/u", "123 Main St, Princeton, NJ 08540");
      for (const s of [e.subject, html, text]) expect(s).not.toContain("—");
      expect(text).toContain("Unsubscribe: https://x.test/u");
      expect(html).toContain("123 Main St");
      expect(text).toContain("utm_campaign=quiz_followup");
    }
  });

  it("names the weak sections and the real pass mark in the first email", async () => {
    const { compose } = await import("../supabase/functions/lead-mail/emails");
    const bp = JSON.parse(readFileSync("web/data/bank.json", "utf8")).blueprint;
    const lines = compose(lead, 0).lines.filter((l): l is string => typeof l === "string").join(" ");
    expect(lines).toContain(`${bp.passPercent}%`);
    for (const code of lead.weak) expect(lines).toContain(bp.sections.find((s: { code: string }) => s.code === code).name);
  });

  it("escapes HTML in content", async () => {
    const { render } = await import("../supabase/functions/lead-mail/emails");
    const { html } = render({ subject: "x", lines: ["<b>&"] }, "https://x.test/u?a=1&b=2", "<addr>");
    expect(html).toContain("&lt;b&gt;&amp;");
    expect(html).not.toContain("<addr>");
  });
});
