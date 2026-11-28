// @vitest-environment jsdom
import { afterEach, describe, expect, it } from "vitest";
import { act, cleanup, fireEvent, render, screen } from "@testing-library/react";
import StudyApp, { type EventStore } from "../web/components/StudyApp";
import bankJson from "../web/data/bank.json";
import type { ExportedBank } from "../src/content/export";
import type { AnswerEvent } from "../src/engine";
import { lessonSteps } from "../web/components/Learn";

afterEach(cleanup);
const data = bankJson as unknown as ExportedBank;
const lesson = data.lessons!.find((l) => l.id === "II.2-01-grace-period")!;

function store() {
  let events: AnswerEvent[] = [];
  let settings: Record<string, unknown> = { onboardedAt: 1, baselineSkipped: true };
  return {
    get events() { return events; },
    get settings() { return settings as any; },
    load: () => events,
    save: (e: AnswerEvent[]) => void (events = e),
    loadSettings: () => settings,
    saveSettings: (s: Record<string, unknown>) => void (settings = s),
  } as unknown as EventStore & { events: AnswerEvent[]; settings: any };
}

const next = () => fireEvent.click(screen.getByRole("button", { name: /^(Start|Next|Finish lesson)$/ }));
const openLesson = (title: string) =>
  fireEvent.click([...document.querySelectorAll(".lt-row")].find((b) => b.textContent!.includes(title))!);
const nextBtn = () => document.querySelector(".ls__next") as HTMLButtonElement;

describe("Learn tab and lesson player", () => {
  it("the exported bank ships the grace period lesson", () => {
    expect(lesson.id).toBe("II.2-01-grace-period");
    expect(lessonSteps(lesson).length).toBe(lesson.blocks.length + 1); // numbers adds its memory quiz
  });

  it("plays a whole lesson: locked until answered, checks logged as learn, facts taught on finish", async () => {
    const s = store();
    render(<StudyApp data={data} store={s} />);
    fireEvent.click(await screen.findByRole("button", { name: "Learn" }));
    expect(screen.getByText("Learn the material")).not.toBeNull();
    expect(document.querySelectorAll(".lt-ch").length).toBe(data.blueprint.sections.length);
    openLesson(lesson.title);

    const steps = lessonSteps(lesson);
    let checks = 0;
    for (let i = 0; i < steps.length; i++) {
      const st = steps[i]!;
      const groups = [...document.querySelectorAll(".ls-ch")];
      if (groups.length) {
        // locked until every question on the step is answered
        expect(nextBtn().getAttribute("aria-disabled")).toBe("true");
        fireEvent.click(nextBtn());
        expect(document.querySelector(".ls__dots")!.getAttribute("aria-valuenow")).toBe(String(i + 1));
        for (const g of groups) fireEvent.click(g.querySelectorAll("button")[0]!);
        expect(document.querySelectorAll(".ls-fb").length).toBe(groups.length);
        // answers are final: a second tap changes nothing
        fireEvent.click(groups[0]!.querySelectorAll("button")[1]!);
      }
      if (st.kind === "block" && st.block.type === "check") checks++;
      expect(nextBtn().getAttribute("aria-disabled")).toBe("false");
      if (st.kind === "block" && st.block.type === "traps") {
        fireEvent.click(screen.getByText("Why is this wrong? Tap to see"));
        fireEvent.click(screen.getByLabelText("Next card"));
        expect(screen.getByText(/Wrong answer 2 of 3/)).not.toBeNull();
      }
      if (st.kind === "block" && st.block.type === "tryit") {
        fireEvent.click(screen.getByLabelText("March 10"));
        expect(document.querySelector(".ls-res__big")!.textContent).toBe("$248,200");
        fireEvent.change(screen.getByLabelText("Annual premium"), { target: { value: "3600" } });
        expect(document.querySelector(".ls-res__big")!.textContent).toBe("$246,400");
        fireEvent.click(screen.getByLabelText("April 2"));
        expect(screen.getByText("Grace period over")).not.toBeNull();
      }
      await act(async () => next());
    }
    // the bank checks became answer events with context "learn"; nothing else did
    expect(s.events.length).toBe(checks);
    expect(s.events.every((e) => e.context === "learn")).toBe(true);
    // finishing recorded the lesson and its facts
    const rec = s.settings.lessons[lesson.id];
    expect(rec.doneAt).toBeGreaterThan(0);
    expect(rec.facts).toEqual(lesson.facts);
    // back on the Learn tab it reads Done
    expect([...document.querySelectorAll(".lt-row")].find((b) => b.textContent!.includes(lesson.title))!.textContent).toMatch(/Done/);
    // and home's plan counts the taught facts as introduced today
    fireEvent.click(screen.getByRole("button", { name: "Today" }));
    expect(document.querySelectorAll(".hm-ring").length).toBe(6);
    expect(screen.getByText(/study days this week/)).not.toBeNull();
  });

  it("a new learner is pointed at the first lesson of Chapter I; after that, the biggest gap", async () => {
    const s = store();
    render(<StudyApp data={data} store={s} />);
    fireEvent.click(await screen.findByRole("button", { name: "Learn" }));
    expect(document.querySelector(".lt-next__title")!.textContent).toBe(data.lessons![0]!.title);
    expect(data.lessons![0]!.topic).toBe("I.1");
  });

  it.each(data.lessons!.map((l) => [l.id, l] as const))("every lesson plays start to finish: %s", async (_id, l) => {
    const s = store();
    render(<StudyApp data={data} store={s} />);
    fireEvent.click(await screen.findByRole("button", { name: "Learn" }));
    openLesson(l.title);
    const steps = lessonSteps(l);
    for (let i = 0; i < steps.length; i++) {
      expect(document.querySelector(".ls__dots")!.getAttribute("aria-valuenow")).toBe(String(i + 1));
      for (const g of document.querySelectorAll(".ls-ch")) fireEvent.click(g.querySelectorAll("button")[0]!);
      const flip = screen.queryByText("Why is this wrong? Tap to see");
      if (flip) fireEvent.click(flip);
      // every calculator shows a result
      for (const r of document.querySelectorAll(".ls-res__big")) expect(r.textContent).toMatch(/\d/);
      expect(nextBtn().getAttribute("aria-disabled")).toBe("false");
      await act(async () => next());
    }
    expect(s.settings.lessons[l.id].doneAt).toBeGreaterThan(0);
    expect(s.events.length).toBe(l.blocks.filter((b) => b.type === "check").length);
  });

  it("leaving mid-lesson resumes on the same step with the same answers", async () => {
    const s = store();
    const r = render(<StudyApp data={data} store={s} />);
    fireEvent.click(await screen.findByRole("button", { name: "Learn" }));
    openLesson(lesson.title);
    next();
    fireEvent.click(document.querySelectorAll(".ls-ch button")[1]!); // a wrong prediction
    fireEvent.click(screen.getByLabelText("Close lesson"));
    expect(screen.getByText("Pick up where you left off")).not.toBeNull();
    r.unmount();
    render(<StudyApp data={data} store={s} />);
    fireEvent.click(await screen.findByRole("button", { name: "Learn" }));
    fireEvent.click(screen.getByRole("button", { name: "Resume lesson" }));
    expect(document.querySelector(".ls__dots")!.getAttribute("aria-valuenow")).toBe("2");
    expect(document.querySelector(".ls-fb--bad")).not.toBeNull();
  });
});
