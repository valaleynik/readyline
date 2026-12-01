"use client";
import { useState, type FormEvent } from "react";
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
      setGate({ kind: "error", message: "Check the box to agree to the emails, or skip this and create a free account below." });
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
    });
    // 23505: this email already signed up. Show the review anyway; the follow-up emails were already scheduled.
    if (error && error.code !== "23505") {
      setGate({ kind: "error", message: "That didn't go through. Check the email address and try again." });
      return;
    }
    track("lead_captured", { score });
    setGate({ kind: "done" });
  }

  if (stage.kind === "intro") {
    return (
      <section className="ws-quiz" aria-labelledby="quiz-title">
        <h1 id="quiz-title">How ready are you for the NJ Life exam?</h1>
        <p className="ws-lede">
          {questions.length} questions drawn from every section of the exam, in the same proportions. About five minutes. No account
          needed.
        </p>
        <div className="ws-ctas">
          <button type="button" className="ws-btn ws-btn--go" onClick={start}>
            Start the quiz
          </button>
        </div>
        <p className="ws-fine">Every question is checked against New Jersey insurance law.</p>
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
                {o}
              </button>
            ))}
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
        : "Below the passing line for now, which is normal before studying. The sections below show where to start.";

  return (
    <section className="ws-quiz" aria-labelledby="result-title">
      <h1 id="result-title">
        You got {score} of {questions.length}
      </h1>
      <p className="ws-lede">
        The exam's passing score is {passPercent}%. {verdict}
      </p>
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
        <Review questions={questions} answers={answers} />
      ) : (
        <div className="ws-quiz__gate">
          <h2>See which answers you missed, and why</h2>
          <p>
            Get the full answer review with the law behind each question, plus an email with the sections to study first.
          </p>
          <form className="ws-form" onSubmit={capture}>
            <label>
              Email
              <input name="email" type="email" required maxLength={254} autoComplete="email" />
            </label>
            <label className="ws-check">
              <input name="consent" type="checkbox" />
              <span>
                Email me my results and up to four study emails over the next two weeks. I can unsubscribe anytime. See the{" "}
                <a href="/privacy">privacy policy</a>.
              </span>
            </label>
            {gate.kind === "error" ? (
              <p className="ws-form-note ws-form-note--err" role="alert">
                {gate.message}
              </p>
            ) : null}
            <div>
              <button type="submit" className="ws-btn ws-btn--go" disabled={gate.kind === "sending"}>
                {gate.kind === "sending" ? "Saving..." : "Show my answer review"}
              </button>
            </div>
          </form>
        </div>
      )}

      <div className="ws-quiz__next">
        <h2>Keep going with the full course</h2>
        <p>Lessons, adaptive practice and a pass prediction for the whole exam. Free during the beta.</p>
        <a className="ws-btn ws-btn--go" href="/app?signup" onClick={() => track("signup_started", { from: "quiz" })}>
          Create a free account
        </a>
      </div>
    </section>
  );
}

function Review({ questions, answers }: { questions: QuizQuestion[]; answers: (number | null)[] }) {
  return (
    <ol className="ws-quiz__review" aria-label="Answer review">
      {questions.map((q, i) => {
        const right = answers[i] === q.answer;
        return (
          <li key={q.id}>
            <p className="ws-quiz__rstem">{q.stem}</p>
            <p className={right ? "ws-quiz__ok" : "ws-quiz__miss"}>
              {right ? "You got it: " : `You chose “${q.options[answers[i] ?? 0]}.” The answer is `}
              <strong>{q.options[q.answer]}</strong>
            </p>
            <p>{q.explanation}</p>
            <p className="ws-q__cite">{q.citation}</p>
          </li>
        );
      })}
    </ol>
  );
}
