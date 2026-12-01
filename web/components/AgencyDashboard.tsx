"use client";
/**
 * The manager's dashboard. Built around three questions a manager has every week:
 * who needs me, who is ready to book, and what should the team work on.
 * Summaries only: no question-level detail reaches this screen.
 */
import { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState } from "react";
import type { AgencyView } from "../lib/agency";
import type { LearnerSummary } from "../../src/agency/summary";
import type { Blueprint } from "../../src/engine/types";
import {
  MIN_SECTION,
  SOON_DAYS,
  STAGES,
  byUrgency,
  deadline,
  flags,
  mailto,
  nudge,
  pipeline,
  shortDate,
  stage,
  toCsv,
  weakSpots,
  weakestSection,
  type Flag,
  type Stage,
} from "../../src/agency/team";

const DAY = 86_400_000;
const pct = (x: number) => `${Math.round(x * 100)}%`;
const ago = (t: number | null, now: number) => {
  if (t === null) return "Never";
  const d = Math.floor((now - t) / DAY);
  return d <= 0 ? "Today" : d === 1 ? "Yesterday" : `${d} days ago`;
};
const LEVEL: Record<Flag["level"], string> = { 0: "Good news", 1: "Act now", 2: "This week", 3: "Keep an eye on" };
const dateInput = (t: number | null) => (t === null ? "" : new Date(t).toISOString().slice(0, 10));

/** Old name kept for callers and tests: the status pill for one learner. */
export function status(l: LearnerSummary, now: number): { label: string; tone: "good" | "warn" | "bad" | "muted" } {
  const s = stage(l);
  if (s === "passed") return { label: "Passed", tone: "good" };
  if (s === "failed") return { label: "Didn't pass", tone: "bad" };
  if (s === "not_started") return { label: "Not started", tone: "muted" };
  if (l.lastActive !== null && now - l.lastActive > 7 * DAY) return { label: "Inactive", tone: "bad" };
  if (l.daysLeft !== null && l.daysLeft >= 0 && l.daysLeft <= SOON_DAYS && (l.passChance === null || l.passChance < 0.7))
    return { label: "At risk", tone: "bad" };
  if (l.planStatus === "behind") return { label: "Behind", tone: "warn" };
  if (s === "ready") return { label: "Ready to book", tone: "good" };
  if (l.planStatus === "no_date") return { label: "No exam date", tone: "muted" };
  return { label: "On track", tone: "good" };
}

export interface DashboardActions {
  onRotate: (orgId: string) => Promise<string | null>;
  onRemove: (orgId: string, userId: string) => Promise<string | null>;
  onTarget: (orgId: string, userId: string, at: number | null) => Promise<string | null>;
}

const Actions = createContext<DashboardActions>({
  onRotate: async () => "Not available.",
  onRemove: async () => "Not available.",
  onTarget: async () => "Not available.",
});

export default function AgencyDashboard({
  load,
  blueprint,
  sample = false,
  ...actions
}: {
  load: () => Promise<{ agencies: AgencyView[] } | { error: string }>;
  blueprint: Blueprint;
  /** fictional data: actions show what would happen instead of doing it */
  sample?: boolean;
} & DashboardActions) {
  const [data, setData] = useState<AgencyView[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loadedAt, setLoadedAt] = useState(0);
  const refresh = useCallback(async () => {
    const r = await load();
    if ("error" in r) setError(r.error);
    else {
      setError(null);
      setData(r.agencies);
      setLoadedAt(Date.now());
    }
  }, [load]);
  useEffect(() => {
    void refresh();
  }, [refresh]);

  if (error && !data)
    return (
      <div className="ag">
        <p className="ag-error" role="alert">
          {error}
        </p>
        <button className="secondary" onClick={() => void refresh()}>
          Try again
        </button>
      </div>
    );
  if (!data) return <p className="ag-loading">Loading your team...</p>;
  return (
    <Actions.Provider value={actions}>
      {data.map((a) => (
        <Agency key={a.id} a={a} bp={blueprint} now={loadedAt} sample={sample} refresh={refresh} actions={actions} />
      ))}
    </Actions.Provider>
  );
}

function Agency({
  a,
  bp,
  now,
  sample,
  refresh,
  actions,
}: {
  a: AgencyView;
  bp: Blueprint;
  now: number;
  sample: boolean;
  refresh: () => Promise<void>;
  actions: DashboardActions;
}) {
  const [filter, setFilter] = useState<Stage | null>(null);
  const [note, setNote] = useState<string | null>(null);
  const roster = useRef<HTMLElement>(null);
  const timer = useRef<ReturnType<typeof setTimeout>>();
  const say = (msg: string) => {
    setNote(msg);
    clearTimeout(timer.current);
    timer.current = setTimeout(() => setNote(null), 4000);
  };

  const sorted = useMemo(() => [...a.learners].sort(byUrgency(now, bp.passPercent)), [a.learners, now, bp.passPercent]);
  const pipe = useMemo(() => pipeline(a.learners), [a.learners]);
  const spots = useMemo(() => weakSpots(a.learners, bp), [a.learners, bp]);
  const queue = sorted
    .map((l) => ({ l, f: flags(l, now, bp.passPercent) }))
    .filter((x) => x.f.length > 0);
  const urgent = queue.filter((x) => x.f[0]!.level === 1 || x.f[0]!.level === 2);
  const watch = queue.filter((x) => x.f[0]!.level === 3);
  const ready = queue.filter((x) => x.f.some((f) => f.level === 0));
  const open = a.seats - a.learners.length;

  const act = async (run: () => Promise<string | null>, done: string) => {
    if (sample) return say("This is sample data, so nothing was changed.");
    const e = await run();
    if (e) say(e);
    else {
      say(done);
      await refresh();
    }
  };

  return (
    <div className="ag">
      <header className="ag-head">
        <div>
          <h1>{a.name}</h1>
          <p className="ag-sub">
            {a.learners.length} {a.learners.length === 1 ? "agent" : "agents"}. {pipe.studiedThisWeek} studied this week.
            {now ? ` Updated ${new Date(now).toLocaleTimeString("en-US", { hour: "numeric", minute: "2-digit" })}.` : ""}
          </p>
        </div>
        <div className="ag-head__tools">
          <button className="secondary" onClick={() => void refresh().then(() => say("Updated."))}>
            Refresh
          </button>
          <button
            className="secondary"
            disabled={a.learners.length === 0}
            onClick={() => {
              const blob = new Blob([toCsv(sorted, bp, now)], { type: "text/csv" });
              const url = URL.createObjectURL(blob);
              const link = document.createElement("a");
              link.href = url;
              link.download = `${a.name.replace(/[^\w]+/g, "-").toLowerCase()}-${new Date(now).toISOString().slice(0, 10)}.csv`;
              link.click();
              URL.revokeObjectURL(url);
              say("Downloaded the team spreadsheet.");
            }}
          >
            Export CSV
          </button>
        </div>
      </header>

      <p className="ag-note" role="status" aria-live="polite">
        {note}
      </p>

      <nav className="ag-pipe" aria-label="Team by stage">
        {STAGES.map((s) => (
          <button
            key={s.id}
            className={`ag-pipe__step ag-pipe__step--${s.id}`}
            aria-pressed={filter === s.id}
            disabled={pipe.counts[s.id] === 0}
            onClick={() => {
              setFilter(filter === s.id ? null : s.id);
              roster.current?.scrollIntoView?.({ behavior: "smooth", block: "start" });
            }}
          >
            <span className="ag-pipe__n">{pipe.counts[s.id]}</span>
            <span className="ag-pipe__label">{s.label}</span>
          </button>
        ))}
        <div className="ag-pipe__rate">
          <span className="ag-pipe__n">{pipe.sat ? pct(pipe.passed / pipe.sat) : "-"}</span>
          <span className="ag-pipe__label">{pipe.sat ? `Pass rate, ${pipe.passed} of ${pipe.sat}` : "Pass rate, no results yet"}</span>
        </div>
      </nav>

      {a.learners.length === 0 ? (
        <Invite a={a} open={open} sample={sample} say={say} actions={actions} refresh={refresh} first />
      ) : (
        <>
          <section className="ag-sec" aria-labelledby={`need-${a.id}`}>
            <h2 id={`need-${a.id}`}>Needs you this week</h2>
            {urgent.length === 0 ? (
              <p className="ag-empty">Nobody needs a nudge right now. Everyone who's studying is on pace.</p>
            ) : (
              <ul className="ag-queue">
                {urgent.map(({ l, f }) => (
                  <QueueRow key={l.userId} l={l} f={f} agency={a.name} />
                ))}
              </ul>
            )}
            {watch.length > 0 && (
              <details className="ag-more">
                <summary>
                  {watch.length} more to keep an eye on
                </summary>
                <ul className="ag-queue">
                  {watch.map(({ l, f }) => (
                    <QueueRow key={l.userId} l={l} f={f} agency={a.name} />
                  ))}
                </ul>
              </details>
            )}
            {ready.length > 0 && (
              <>
                <h3 className="ag-h3">Ready to book the exam</h3>
                <ul className="ag-queue">
                  {ready.map(({ l, f }) => (
                    <QueueRow key={l.userId} l={l} f={f.filter((x) => x.level === 0)} agency={a.name} />
                  ))}
                </ul>
              </>
            )}
          </section>

          <section className="ag-sec" aria-labelledby={`weak-${a.id}`}>
            <h2 id={`weak-${a.id}`}>Where the team struggles</h2>
            <p className="ag-lede">
              Share of practice questions answered correctly in the last 30 days, by exam section. The line marks the {bp.passPercent}%
              needed to pass.
            </p>
            <div className="ag-bars">
              {spots.sections.map((s) => (
                <Bar key={s.code} code={s.code} name={s.name} accuracy={s.accuracy} line={bp.passPercent / 100}>
                  {s.accuracy === null
                    ? "Not enough answers yet"
                    : s.below > 0
                      ? `${s.below} of ${s.measured} agents under ${bp.passPercent}%`
                      : `${s.answered} answers`}
                </Bar>
              ))}
            </div>
            {spots.topics.length > 0 && (
              <div className="ag-topics">
                <h3 className="ag-h3">Cover these at your next team meeting</h3>
                <ol>
                  {spots.topics.map((t) => (
                    <li key={t.code}>
                      <span>
                        {t.name} <span className="ag-muted">(Section {t.section})</span>
                      </span>
                      <span className="ag-num">{pct(t.accuracy)} correct</span>
                    </li>
                  ))}
                </ol>
              </div>
            )}
          </section>

          <section className="ag-sec" ref={roster} aria-labelledby={`team-${a.id}`}>
            <div className="ag-sec__head">
              <h2 id={`team-${a.id}`}>Your agents</h2>
              {filter && (
                <button className="ag-chip" onClick={() => setFilter(null)}>
                  {STAGES.find((s) => s.id === filter)!.label}
                  <span aria-hidden> ×</span>
                  <span className="ag-sr"> (clear filter)</span>
                </button>
              )}
            </div>
            <div className="ag-tableWrap">
              <table className="ag-table">
                <thead>
                  <tr>
                    <th scope="col">Agent</th>
                    <th scope="col">Status</th>
                    <th scope="col">Exam</th>
                    <th scope="col" className="ag-r">
                      Covered
                    </th>
                    <th scope="col">Last 14 days</th>
                    <th scope="col" className="ag-r">
                      Pass chance
                    </th>
                    <th scope="col" className="ag-r">
                      Last mock
                    </th>
                  </tr>
                </thead>
                <tbody>
                  {sorted
                    .filter((l) => !filter || stage(l) === filter)
                    .map((l) => (
                      <Row key={l.userId} l={l} a={a} bp={bp} now={now} act={act} />
                    ))}
                </tbody>
              </table>
            </div>
          </section>

          <Invite a={a} open={open} sample={sample} say={say} actions={actions} refresh={refresh} />
          <p className="ag-fine">
            You see summaries of each agent's progress, never their individual answers. Pass chance appears only once the agent's own app
            shows it.
          </p>
        </>
      )}
    </div>
  );
}

function QueueRow({ l, f, agency }: { l: LearnerSummary; f: Flag[]; agency: string }) {
  const top = f[0]!;
  return (
    <li className="ag-queue__row">
      <span className={`ag-level ag-level--${top.level}`}>{LEVEL[top.level]}</span>
      <div className="ag-queue__body">
        <div className="ag-queue__who">{l.email ?? "Unknown agent"}</div>
        <div className="ag-queue__why">{top.text}</div>
        {f.length > 1 && <div className="ag-queue__also">Also: {f.slice(1).map((x) => x.text).join(" ")}</div>}
      </div>
      {l.email && (
        <a className="secondary ag-btn" href={mailto(l.email, nudge(l, top, agency))}>
          Email them
        </a>
      )}
    </li>
  );
}

function Bar({ code, name, accuracy, line, children }: { code: string; name: string; accuracy: number | null; line: number; children: React.ReactNode }) {
  const low = accuracy !== null && accuracy < line;
  return (
    <div className="ag-bar">
      <div className="ag-bar__name">
        <span className="ag-bar__code">{code}</span> {name}
      </div>
      <div className="ag-bar__track" role="img" aria-label={accuracy === null ? `${name}: not enough answers yet` : `${name}: ${pct(accuracy)} correct`}>
        {accuracy !== null && <div className={`ag-bar__fill${low ? " ag-bar__fill--low" : ""}`} style={{ width: pct(accuracy) }} />}
        <div className="ag-bar__line" style={{ left: pct(line) }} />
      </div>
      <div className={`ag-bar__val${low ? " ag-bar__val--low" : ""}`}>{accuracy === null ? "-" : pct(accuracy)}</div>
      <div className="ag-bar__note">{children}</div>
    </div>
  );
}

function Spark({ daily }: { daily: number[] }) {
  const max = Math.max(40, ...daily);
  const w = 6;
  const gap = 2;
  const h = 24;
  const days = daily.filter((x) => x > 0).length;
  return (
    <svg className="ag-spark" width={daily.length * (w + gap)} height={h} role="img" aria-label={`Studied on ${days} of the last 14 days`}>
      {daily.map((x, i) => {
        const bh = x === 0 ? 2 : Math.max(4, Math.round((x / max) * h));
        return <rect key={i} x={i * (w + gap)} y={h - bh} width={w} height={bh} rx={1} className={x === 0 ? "ag-spark__off" : "ag-spark__on"} />;
      })}
    </svg>
  );
}

function Row({
  l,
  a,
  bp,
  now,
  act,
}: {
  l: LearnerSummary;
  a: AgencyView;
  bp: Blueprint;
  now: number;
  act: (run: () => Promise<string | null>, done: string) => Promise<void>;
}) {
  const [open, setOpen] = useState(false);
  const s = status(l, now);
  const mock = l.mocks.at(-1);
  const when = deadline(l);
  const weak = weakestSection(l, bp);
  return (
    <>
      <tr className={open ? "ag-row ag-row--open" : "ag-row"}>
        <td className="ag-td-who">
          <button className="ag-who" aria-expanded={open} onClick={() => setOpen(!open)}>
            <span className="ag-caret" aria-hidden>
              {open ? "▾" : "▸"}
            </span>
            <span>
              <span className="ag-who__email">{l.email ?? "Unknown agent"}</span>
              <span className="ag-who__sub">
                {l.lastActive === null ? `Joined ${shortDate(Date.parse(l.joinedAt))}` : `Active ${ago(l.lastActive, now).toLowerCase()}`}
              </span>
            </span>
          </button>
        </td>
        <td data-label="Status">
          <span className={`pill ${s.tone}`}>{s.label}</span>
          {weak && <span className="ag-who__sub">Weakest: Section {weak.code}</span>}
        </td>
        <td className="ag-nowrap" data-label="Exam">
          {l.result ? (
            shortDate(l.result.takenAt)
          ) : when !== null ? (
            <>
              {shortDate(when)}
              <span className="ag-who__sub">{l.examAt !== null ? (l.daysLeft !== null && l.daysLeft >= 0 ? `in ${l.daysLeft} days` : "booked") : "your target"}</span>
            </>
          ) : (
            <span className="ag-muted">Not set</span>
          )}
        </td>
        <td className="ag-r ag-num" data-label="Covered">{pct(l.factsSeen / Math.max(1, l.factsTotal))}</td>
        <td data-label="Last 14 days">
          <Spark daily={l.daily} />
        </td>
        <td className="ag-r ag-num" data-label="Pass chance">{l.passChance !== null ? pct(l.passChance) : <span className="ag-muted">Not yet</span>}</td>
        <td className="ag-r ag-num" data-label="Last mock">{mock ? `${mock.score}/${mock.total}` : <span className="ag-muted">None</span>}</td>
      </tr>
      {open && (
        <tr className="ag-detail">
          <td colSpan={7}>
            <Detail l={l} a={a} bp={bp} now={now} act={act} />
          </td>
        </tr>
      )}
    </>
  );
}

function Detail({
  l,
  a,
  bp,
  now,
  act,
}: {
  l: LearnerSummary;
  a: AgencyView;
  bp: Blueprint;
  now: number;
  act: (run: () => Promise<string | null>, done: string) => Promise<void>;
}) {
  const actions = useContext(Actions);
  const [target, setTarget] = useState(dateInput(l.targetAt));
  const f = flags(l, now, bp.passPercent);
  const action = f.find((x) => x.level > 0) ?? f[0];
  return (
    <div className="ag-detail__grid">
      <div>
        <h3 className="ag-h3">By section, last 30 days</h3>
        <div className="ag-bars ag-bars--compact">
          {bp.sections.map((sec) => {
            const x = l.sections.find((y) => y.code === sec.code);
            const enough = x && x.answered >= MIN_SECTION;
            return (
              <Bar key={sec.code} code={sec.code} name={sec.name} accuracy={enough ? x.correct / x.answered : null} line={bp.passPercent / 100}>
                {x && x.answered > 0 ? `${x.answered} answers` : "No answers yet"}
              </Bar>
            );
          })}
        </div>
      </div>
      <div className="ag-detail__side">
        <dl className="ag-facts">
          <div>
            <dt>Answers</dt>
            <dd>
              {l.answers.toLocaleString()} total, {l.answersThisWeek} this week
            </dd>
          </div>
          <div>
            <dt>Mock exams</dt>
            <dd>{l.mocks.length ? l.mocks.map((m) => `${m.score}/${m.total} on ${shortDate(m.at)}`).join(", ") : "None yet"}</dd>
          </div>
          {l.passChance === null && l.passChanceNeed !== null && !l.result && (
            <div>
              <dt>Pass chance</dt>
              <dd>Unlocks after about {l.passChanceNeed} more answers</dd>
            </div>
          )}
          <div>
            <dt>{l.result ? "Exam taken" : "Exam booked"}</dt>
            <dd>
              {l.result
                ? `${shortDate(l.result.takenAt)}, ${l.result.passed ? "passed" : "didn't pass"}${l.result.score !== null ? ` (${l.result.score})` : ""}`
                : l.examAt !== null
                  ? shortDate(l.examAt)
                  : "Not yet"}
            </dd>
          </div>
        </dl>
        <form
          className="ag-target"
          onSubmit={(e) => {
            e.preventDefault();
            const at = target ? new Date(`${target}T12:00:00`).getTime() : null;
            void act(
              () => actions.onTarget(a.id, l.userId, at),
              at ? `Target date set to ${shortDate(at)}. ${l.email ?? "They"} will see it in the app.` : "Target date cleared.",
            );
          }}
        >
          <label>
            <span>Target exam date</span>
            <input type="date" value={target} min={dateInput(now)} onChange={(e) => setTarget(e.target.value)} />
          </label>
          <button className="secondary" type="submit" disabled={target === dateInput(l.targetAt)}>
            Save date
          </button>
        </form>
        <div className="ag-detail__actions">
          {l.email && action && (
            <a className="primary ag-btn" href={mailto(l.email, nudge(l, action, a.name))}>
              Email {l.email.split("@")[0]}
            </a>
          )}
          <button
            className="ag-danger"
            onClick={() => {
              if (!confirm(`Remove ${l.email ?? "this agent"} from ${a.name}? They keep their progress, the seat opens, and you stop seeing their summary. They can rejoin with your code.`))
                return;
              void act(() => actions.onRemove(a.id, l.userId), `Removed ${l.email ?? "the agent"}. The seat is open again.`);
            }}
          >
            Remove from agency
          </button>
        </div>
      </div>
    </div>
  );
}


function Invite({
  a,
  open,
  sample,
  say,
  actions,
  refresh,
  first = false,
}: {
  a: AgencyView;
  open: number;
  sample: boolean;
  say: (m: string) => void;
  actions: DashboardActions;
  refresh: () => Promise<void>;
  first?: boolean;
}) {
  const message = `Join ${a.name} on Readyline to study for the NJ Life exam. Sign up at https://www.readylineprep.com/app?signup, then enter this agency code: ${a.joinCode}`;
  const copy = async (text: string, done: string) => {
    try {
      await navigator.clipboard.writeText(text);
      say(done);
    } catch {
      say("Couldn't copy. Select the code and copy it yourself.");
    }
  };
  return (
    <section className={`ag-invite${first ? " ag-invite--first" : ""}`} aria-label="Add agents">
      <div>
        <h2 className="ag-invite__title">{first ? "Add your first agents" : "Add agents"}</h2>
        <p className="ag-lede">
          New hires sign up, then enter your code. {open > 0 ? `${open} of ${a.seats} seats open.` : "All seats are taken, so the code won't accept anyone new."}
        </p>
      </div>
      <div className="ag-invite__code">
        <code>{a.joinCode}</code>
        <button className={first ? "primary" : "secondary"} onClick={() => void copy(message, "Copied an invite message with the code. Paste it into an email or text.")}>
          Copy invite message
        </button>
        <button className="ag-link" onClick={() => void copy(a.joinCode, "Copied the code.")}>
          Copy code only
        </button>
        <button
          className="ag-link"
          onClick={async () => {
            if (sample) return say("This is sample data, so nothing was changed.");
            if (!confirm("Replace the code? The current one stops working right away. Agents who already joined stay on your team.")) return;
            const e = await actions.onRotate(a.id);
            if (e) say(e);
            else {
              say("New code is ready. The old one no longer works.");
              await refresh();
            }
          }}
        >
          Replace code
        </button>
      </div>
    </section>
  );
}
