"use client";
/**
 * Mock exam: a quiet rehearsal of the real test. No feedback until you submit, a clock that keeps
 * running, flags, and a review grid. Results lead with the score and the likely range, then the
 * sections, then every missed question in the same order as the study feedback (answer, then why).
 */
import { useEffect, useState } from "react";
import type { Bank } from "../../src/engine/bank";
import type { ExportedBank, DisplayItem } from "../../src/content/export";

/** Missed questions listed before "Show all", so a rough first mock isn't a wall of 70 questions. */
const REVIEW_PREVIEW = 12;
import { mockDeadline, type MockRecord, type mockResult } from "../../src/session/mock";

const clock = (ms: number) => {
  const t = Math.max(0, Math.floor(ms / 1000));
  const h = Math.floor(t / 3600);
  const m = Math.floor((t % 3600) / 60);
  const sec = t % 60;
  return `${h}:${String(m).padStart(2, "0")}:${String(sec).padStart(2, "0")}`;
};

export function MockView({
  bank,
  display,
  mock,
  form,
  index,
  review,
  onGo,
  onChange,
  onSubmit,
  onLeave,
}: {
  bank: Bank;
  display: Map<string, DisplayItem>;
  mock: MockRecord;
  form: { key: string }[];
  index: number;
  review: boolean;
  onGo: (index: number, review: boolean) => void;
  onChange: (f: (m: MockRecord) => MockRecord) => void;
  onSubmit: () => void;
  onLeave: () => void;
}) {
  const [now, setNow] = useState(Date.now());
  useEffect(() => {
    const t = setInterval(() => setNow(Date.now()), 1000);
    return () => clearInterval(t);
  }, []);
  const left = mockDeadline(bank, mock) - now;
  useEffect(() => {
    if (left <= 0) onSubmit();
  }, [left <= 0]); // eslint-disable-line react-hooks/exhaustive-deps
  const flagged = new Set(mock.flagged ?? []);
  const answered = form.filter((f) => mock.answers[f.key] !== undefined).length;
  const low = left < 10 * 60_000;

  const bar = (
    <div className="mk-bar">
      <div className="mk-bar__in">
        <p className="mk-bar__title">
          Mock exam <span className="mk-bar__count">· {answered} of {form.length} answered</span>
        </p>
        <span className={`mk-timer ${low ? "mk-timer--low" : ""}`} role="timer" aria-label={`Time left ${clock(left)}`}>
          {clock(left)}
        </span>
      </div>
      <div className="mk-progress" aria-hidden="true">
        <span style={{ width: `${(answered / form.length) * 100}%` }} />
      </div>
    </div>
  );

  if (review) {
    const blank = form.length - answered;
    return (
      <section className="mk" aria-labelledby="mk-review">
        {bar}
        <div className="mk__body">
          <h1 id="mk-review" className="mk__title">
            Review your answers
          </h1>
          <div className="mk-tiles">
            <p>
              <span className="mk-tiles__num">{answered}</span>
              <span className="mk-tiles__lab">answered</span>
            </p>
            <p>
              <span className="mk-tiles__num">{blank}</span>
              <span className="mk-tiles__lab">left blank</span>
            </p>
            <p>
              <span className="mk-tiles__num">{flagged.size}</span>
              <span className="mk-tiles__lab">flagged</span>
            </p>
          </div>
          <p className="rl-muted mk__note">
            {blank ? `${blank} unanswered: they count as wrong, like on the real exam. ` : "Every question answered. "}
            Tap a number to go back to it.
          </p>
          <div className="mk-grid" role="list">
            {form.map((f, i) => {
              const done = mock.answers[f.key] !== undefined;
              const fl = flagged.has(f.key);
              return (
                <button
                  key={f.key}
                  role="listitem"
                  className={`mk-grid__cell ${done ? "mk-grid__cell--done" : ""} ${fl ? "mk-grid__cell--flag" : ""}`}
                  onClick={() => onGo(i, false)}
                  aria-label={`Question ${i + 1}${done ? ", answered" : ", blank"}${fl ? ", flagged" : ""}`}
                >
                  {i + 1}
                </button>
              );
            })}
          </div>
          <div className="mk-legend" aria-hidden="true">
            <span>
              <i className="mk-grid__cell mk-grid__cell--done" /> Answered
            </span>
            <span>
              <i className="mk-grid__cell" /> Blank
            </span>
            <span>
              <i className="mk-grid__cell mk-grid__cell--flag" /> Flagged
            </span>
          </div>
          <div className="mk__actions">
            <button className="rl-btn rl-btn--primary" onClick={onSubmit}>
              Submit mock exam
            </button>
            <button className="rl-btn rl-btn--secondary" onClick={() => onGo(index, false)}>
              Back to questions
            </button>
          </div>
        </div>
      </section>
    );
  }

  const item = display.get(form[index]!.key)!;
  const choice = mock.answers[item.key];
  const isFlagged = flagged.has(item.key);
  return (
    <section className="mk" aria-labelledby="mk-q">
      {bar}
      <div className="mk__body">
        <div className="mk__meta">
          <p className="rl-overline">
            Question {index + 1} of {form.length}
          </p>
          <button
            className={`mk-flag ${isFlagged ? "mk-flag--on" : ""}`}
            aria-pressed={isFlagged}
            onClick={() =>
              onChange((m) => ({
                ...m,
                flagged: isFlagged ? (m.flagged ?? []).filter((k) => k !== item.key) : [...(m.flagged ?? []), item.key],
              }))
            }
          >
            <svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true">
              <path d="M3 13V1.5h7.5l-1.5 3 1.5 3H3" fill={isFlagged ? "currentColor" : "none"} stroke="currentColor" strokeWidth="1.5" strokeLinejoin="round" />
            </svg>
            {isFlagged ? "Flagged" : "Flag for review"}
          </button>
        </div>
        <h2 id="mk-q" className="ss__stem">
          {item.stem}
        </h2>
        <div className="mk__options">
          {item.options.map((o, i) => (
            <button
              key={i}
              className={`rl-option ${choice === i ? "rl-option--selected" : ""}`}
              aria-pressed={choice === i}
              onClick={() => onChange((m) => ({ ...m, answers: { ...m.answers, [item.key]: i } }))}
            >
              <span className="rl-option__key">{"ABCD"[i]}</span>
              <span>{o}</span>
            </button>
          ))}
        </div>
        <div className="mk__nav">
          <button className="rl-btn rl-btn--secondary" disabled={index === 0} onClick={() => onGo(index - 1, false)}>
            Previous
          </button>
          {index < form.length - 1 ? (
            <button className="rl-btn rl-btn--primary" onClick={() => onGo(index + 1, false)}>
              Next
            </button>
          ) : (
            <button className="rl-btn rl-btn--primary" onClick={() => onGo(index, true)}>
              Review and submit
            </button>
          )}
        </div>
        <div className="mk__links">
          <button className="link" onClick={() => onGo(index, true)}>
            All questions
          </button>
          <button className="link" onClick={onLeave}>
            Pause (clock keeps running)
          </button>
        </div>
      </div>
    </section>
  );
}

export function MockDone({
  bank,
  data,
  result: r,
  mock,
  onHome,
}: {
  bank: Bank;
  data: ExportedBank;
  result: ReturnType<typeof mockResult>;
  mock: MockRecord;
  onHome: () => void;
}) {
  const byKey = new Map(data.items.map((i) => [i.key, i]));
  const passFrac = bank.passScore / bank.blueprint.scoredItems;
  const review = [...r.missed, ...r.unanswered];
  const [showAll, setShowAll] = useState(false);
  const shown = showAll ? review : review.slice(0, REVIEW_PREVIEW);
  return (
    <section className="mk mk--done" aria-labelledby="mk-score">
      <div className="mk__body">
        <div className="mk-score">
          <p className="rl-overline">Mock exam</p>
          <h1 id="mk-score" className="mk-score__num">
            <span className="sr-only">Mock exam: </span>
            {r.correct} of {r.total}
          </h1>
          <span className={`rl-badge ${r.passed ? "rl-badge--ontrack" : "rl-badge--behind"}`}>
            <span aria-hidden="true">{r.passed ? "✓" : "▲"}</span>
            {r.passed ? "Passing score" : "Below passing"}
          </span>
          <p className="mk-score__line">
            Passing is {r.passScore}. One exam has luck in it, so your true level is likely {r.range[0]} to {r.range[1]}.
            {Number.isFinite(r.expectedBefore) ? ` Before this mock, we expected about ${Math.round(r.expectedBefore)}.` : ""}
          </p>
        </div>

        {r.repeats / r.total > 0.15 && (
          <p className="mk__warn">{r.repeats} of these questions were ones you had answered before, so this score may run high.</p>
        )}

        <div className="mk-tiles">
          <p>
            <span className="mk-tiles__num">{r.answered}</span>
            <span className="mk-tiles__lab">answered</span>
          </p>
          <p>
            <span className="mk-tiles__num">{r.unanswered.length}</span>
            <span className="mk-tiles__lab">left blank</span>
          </p>
          <p>
            <span className="mk-tiles__num">{r.minutes}</span>
            <span className="mk-tiles__lab">of {bank.blueprint.timeMinutes} minutes</span>
          </p>
        </div>

        <h2 className="mk__h">By section</h2>
        <ul className="mk-secs">
          {r.sections.map((s) => {
            const frac = s.asked ? s.correct / s.asked : 0;
            const weak = frac < passFrac;
            return (
              <li key={s.code} className={`mk-sec ${weak ? "mk-sec--weak" : ""}`}>
                <span className="mk-sec__name">
                  {s.code}. {s.name}
                </span>
                <span className="mk-sec__num">
                  {s.correct}/{s.asked}
                </span>
                <span className="mk-sec__bar" aria-hidden="true">
                  <span style={{ width: `${frac * 100}%` }} />
                  <i style={{ left: `${passFrac * 100}%` }} />
                </span>
              </li>
            );
          })}
        </ul>
        <p className="rl-muted mk__note">The tick on each bar is the passing rate. Sections under it are marked and come up first in your sessions.</p>

        {review.length > 0 && (
          <>
            <h2 className="mk__h">Go over these ({review.length})</h2>
            <p className="rl-muted mk__note">Tap one to see the answer. They&apos;re already in your sessions to relearn.</p>
            <ol className="mk-review">
              {shown.map((k) => {
                const it = byKey.get(k)!;
                const fact = data.facts[it.factId];
                const mine = mock.answers[k];
                return (
                  <li key={k}>
                    <details className="mk-review__item">
                      <summary>
                        <span className="mk-review__stem">{it.stem}</span>
                        <span className="mk-review__tag">{mine === undefined ? "Left blank" : "Missed"}</span>
                      </summary>
                      <div className="mk-review__body">
                        <p className="rl-overline">The answer</p>
                        <p className="mk-review__answer">{it.options[it.answer]}</p>
                        {mine !== undefined && <p className="mk-review__yours">Your answer: {it.options[mine]}</p>}
                        <p className="mk-review__why">{it.explanation}</p>
                        {fact && <p className="mk-review__cite">{fact.citation}</p>}
                      </div>
                    </details>
                  </li>
                );
              })}
            </ol>
            {review.length > shown.length && (
              <button className="rl-btn rl-btn--secondary mk__more" onClick={() => setShowAll(true)}>
                Show all {review.length}
              </button>
            )}
          </>
        )}
        <div className="mk__actions">
          <button className="rl-btn rl-btn--primary" onClick={onHome}>
            Back to home
          </button>
        </div>
      </div>
    </section>
  );
}
