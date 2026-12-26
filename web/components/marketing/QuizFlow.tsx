"use client";
import { PosterTitle } from "./Poster";
import { useState, type CSSProperties, type FormEvent } from "react";
import { supabase } from "../../lib/sync";
import type { QuizQuestion } from "../../lib/quiz";
import { getRef, getSource } from "./attribution";
import { track } from "./track";

type Stage = { kind: "intro" } | { kind: "question"; i: number } | { kind: "results" };
type Gate = { kind: "idle" } | { kind: "sending" } | { kind: "done" } | { kind: "error"; message: string };

export default function QuizFlow({ questions, passPercent, scoredItems }: { questions: QuizQuestion[]; passPercent: number; scoredItems: number }) {
  const [stage, setStage] = useState<Stage>({ kind: "intro" });
  const [answers, setAnswers] = useState<(number | null)[]>(() => questions.map(() => null));
  const [gate, setGate] = useState<Gate>({ kind: "idle" });

  const score = answers.filter((a, i) => a === questions[i].answer).length;
  const bySection = [...new Map(questions.map((q) => [q.section, q.sectionName])).entries()].map(([code, name]) => {
    const qs = questions.map((q, i) => ({ q, i })).filter((x) => x.q.section === code);
    return { code, name, asked: qs.length, correct: qs.filter((x) => answers[x.i] === x.q.answer).length };
  });
  const weak = bySection.filter((s) => s.correct < s.asked).sort((a, b) => a.correct / a.asked - b.correct / b.asked);

  function start() {
    track("quiz_started");
    setStage({ kind: "question", i: 0 });
  }

  function pick(i: number, choice: number) {
    setAnswers((prev) => prev.map((a, j) => (j === i ? choice : a)));
  }

  function next(i: number) {
    if (i + 1 < questions.length) setStage({ kind: "question", i: i + 1 });
    else {
      track("quiz_finished", { score });
      setStage({ kind: "results" });
    }
  }

  async function capture(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const f = new FormData(e.currentTarget);
    const email = String(f.get("email") ?? "").trim();
    if (f.get("consent") !== "on") {
      setGate({ kind: "error", message: "Check the box so we can send the emails, or skip this and create a free account below." });
      return;
    }
    const db = supabase();
    if (!db) {
      setGate({ kind: "error", message: "This preview build can't save emails. Use the live site at www.readylineprep.com." });
      return;
    }
    setGate({ kind: "sending" });
    const { error } = await db.from("leads").insert({
      email,
      consent: true,
      score,
      total: questions.length,
      weak: weak.map((s) => s.code),
      source: getSource(),
      ref: getRef(),
      quiz: questions.map((q) => q.id),
      answers: answers.map((a) => a ?? -1),
    });
    // 23505: this email already signed up. Keep the new answers and send a fresh answer review instead.
    if (error?.code === "23505") {
      await db.rpc("retake_quiz", {
        p_email: email,
        p_score: score,
        p_total: questions.length,
        p_weak: weak.map((s) => s.code),
        p_quiz: questions.map((q) => q.id),
        p_answers: answers.map((a) => a ?? -1),
      });
    } else if (error) {
      setGate({ kind: "error", message: "That didn't go through. Check the email address and try again." });
      return;
    }
    track("lead_captured", { score });
    setGate({ kind: "done" });
  }

  if (stage.kind === "intro") {
    return (
      <section className="ws-quiz" aria-labelledby="quiz-title">
        <p className="hx-micro">Free readiness quiz, no account needed</p>
        <PosterTitle id="quiz-title" size="mid" lines={["How ready", "are you?"]} />
        <p className="hx-lede">
          {questions.length} questions drawn from every section of the exam, in the same proportions. About five minutes. No account
          needed.
        </p>
        <div className="ws-ctas">
          <button type="button" className="ws-btn ws-btn--go hx-cta__btn" onClick={start} data-magnetic>
            Start the quiz
          </button>
        </div>
        <p className="ws-fine">You see your score by section at the end. Every question is checked against New Jersey insurance law.</p>
      </section>
    );
  }

  if (stage.kind === "question") {
    const i = stage.i;
    const q = questions[i];
    const picked = answers[i];
    return (
      <section className="ws-quiz" aria-label={`Question ${i + 1} of ${questions.length}`}>
        <div className="ws-quiz__bar" aria-hidden="true">
          <span style={{ width: `${(i / questions.length) * 100}%` }} />
        </div>
        <div className="ws-q">
          <div className="ws-q__top">
            <span>
              Question {i + 1} of {questions.length}
            </span>
            <span>{q.sectionName}</span>
          </div>
          <div className="ws-q__body">
          <p className="ws-q__stem">{q.stem}</p>
          <div className="ws-q__opts" role="radiogroup" aria-label="Answer choices">
            {q.options.map((o, j) => (
              <button
                key={o}
                type="button"
                role="radio"
                aria-checked={picked === j}
                className="ws-q__opt"
                data-state={picked === j ? "chosen" : undefined}
                onClick={() => pick(i, j)}
              >
                <span className="ws-bubble" aria-hidden="true">{"ABCD"[j]}</span>
                <span>{o}</span>
              </button>
            ))}
          </div>
          </div>
        </div>
        <div className="ws-quiz__nav">
          {i > 0 ? (
            <button type="button" className="ws-btn ws-btn--plain" onClick={() => setStage({ kind: "question", i: i - 1 })}>
              Back
            </button>
          ) : (
            <span />
          )}
          <button type="button" className="ws-btn ws-btn--go" disabled={picked === null} onClick={() => next(i)}>
            {i + 1 < questions.length ? "Next question" : "See my results"}
          </button>
        </div>
      </section>
    );
  }

  const pct = Math.round((score / questions.length) * 100);
  const verdict =
    pct >= passPercent + 10
      ? `A strong start. On this sample you're above the passing line. The real exam has ${scoredItems} scored questions, so the next step is confirming it across every topic.`
      : pct >= passPercent
        ? "Right around the passing line. A focused plan on your weaker sections is what moves you safely past it."
        : "Below the passing line for now, which is normal before studying.";

  return (
    <section className="ws-quiz" aria-labelledby="result-title">
      <p className="hx-micro">Your result</p>
      <PosterTitle id="result-title" size="mid" lines={[`${score} of ${questions.length}.`]} />
      <div className="hx-dot-row" role="img" aria-label={`${score} correct out of ${questions.length}`}>
        {questions.map((_, k) => (
          <i key={k} className={k < score ? "on" : ""} style={{ ["--d" as string]: k } as CSSProperties} />
        ))}
      </div>
      <p className="hx-lede">
        The exam's passing score is {passPercent}%. {verdict}
      </p>
      {gate.kind === "done" ? (
        <div className="ws-quiz__gate" role="status">
          <h2>Check your inbox</h2>
          <p>
            Your answer review and the NJ Life Study Toolkit are on the way. It usually takes a few minutes. If it isn't there in
            15, check your spam or promotions folder.
          </p>
        </div>
      ) : (
        <div className="ws-quiz__gate">
          <h2>See what you missed, and why</h2>
          <p>We'll email you two things to keep:</p>
          <ul className="ws-quiz__gets">
            <li>
              <strong>Your answer review:</strong> every question with the right answer and the New Jersey law behind it.
            </li>
            <li>
              <strong>The NJ Life Study Toolkit:</strong> the key numbers to memorize and a 14-day study plan.
            </li>
          </ul>
          <form className="ws-form" onSubmit={capture}>
            <label>
              Email
              <input name="email" type="email" required maxLength={254} autoComplete="email" />
            </label>
            <label className="ws-check">
              <input name="consent" type="checkbox" />
              <span>
                Send me the review and toolkit, plus up to 3 short study emails over the next 2 weeks. Unsubscribe anytime.{" "}
                <a href="/privacy">Privacy policy</a>.
              </span>
            </label>
            {gate.kind === "error" ? (
              <p className="ws-form-note ws-form-note--err" role="alert">
                {gate.message}
              </p>
            ) : null}
            <div>
              <button type="submit" className="ws-btn ws-btn--go" disabled={gate.kind === "sending"}>
                {gate.kind === "sending" ? "Sending..." : "Email me my review and toolkit"}
              </button>
            </div>
          </form>
        </div>
      )}

      <h2 className="ws-quiz__h2">By section</h2>
      <table className="ws-table ws-quiz__table">
        <thead>
          <tr>
            <th scope="col">Section</th>
            <th scope="col">Correct</th>
          </tr>
        </thead>
        <tbody>
          {bySection.map((s) => (
            <tr key={s.code}>
              <td>{s.name}</td>
              <td>
                {s.correct} of {s.asked}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
      <p className="ws-fine">Ten questions can't measure readiness precisely. Treat this as a first look, not a prediction.</p>


      {gate.kind === "done" ? (
        <div className="ws-quiz__next">
          <h2>Keep going with the full course</h2>
          <p>Lessons, adaptive practice and a pass prediction for the whole exam. Free during the beta.</p>
          <a className="ws-btn ws-btn--go" href="/app?signup" onClick={() => track("signup_started", { from: "quiz" })}>
            Create a free account
          </a>
        </div>
      ) : (
        <p className="ws-quiz__skip">
          Rather skip the email?{" "}
          <a className="ws-link" href="/app?signup" onClick={() => track("signup_started", { from: "quiz" })}>
            Create a free account
          </a>{" "}
          and start the full course.
        </p>
      )}
    </section>
  );
}
