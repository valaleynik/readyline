"use client";
import { useState } from "react";

export interface SampleQuestion {
  stem: string;
  options: string[];
  answer: number;
  explanation: string;
  citation: string;
  title: string;
  /** Full sentence from the law, with the quoted part marked by [[ ]]. */
  lawText: string;
}

export default function HeroQuestion({ q }: { q: SampleQuestion }) {
  const [picked, setPicked] = useState<number | null>(null);
  const done = picked !== null;
  const [before, rest = ""] = q.lawText.split("[[");
  const [marked, after = ""] = rest.split("]]");
  return (
    <section className="ws-q" aria-label="Try a practice question">
      <div className="ws-q__top">
        <span>Practice question</span>
        <span>Fill in one bubble</span>
      </div>
      <div className="ws-q__body">
      <p className="ws-q__stem">{q.stem}</p>
      <div className="ws-q__opts">
        {q.options.map((o, i) => {
          const state = !done ? undefined : i === q.answer ? "right" : i === picked ? "picked" : "dim";
          return (
            <button key={o} type="button" className="ws-q__opt" data-state={state} disabled={done} onClick={() => setPicked(i)}>
              <span className="ws-bubble" aria-hidden="true">{"ABCD"[i]}</span>
              <span>{o}</span>
            </button>
          );
        })}
      </div>
      <div aria-live="polite">
        {done ? (
          <>
            <p className="ws-q__why">
              <strong>{picked === q.answer ? "That's it." : `The answer is “${q.options[q.answer]}.”`}</strong> {q.explanation}
            </p>
            <div className="ws-q__law">
              <p className="ws-q__cite">
                {q.citation}, {q.title}
              </p>
              <p className="ws-q__quote">
                &ldquo;{before}
                <mark>{marked}</mark>
                {after}&rdquo;
              </p>
            </div>
            <div className="ws-q__next">
              <a href="/quiz" className="ws-btn ws-btn--light ws-btn--sm">
                Try 9 more in the free quiz
              </a>
              <button type="button" className="ws-q__again" onClick={() => setPicked(null)}>
                Try this one again
              </button>
            </div>
          </>
        ) : null}
      </div>
      </div>
    </section>
  );
}
