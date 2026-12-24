import type { Metadata } from "next";
import { Site } from "../../components/marketing/Chrome";
import AgencyRequestForm from "../../components/marketing/AgencyRequestForm";
import { counts } from "../../lib/site";
import { sampleAgency } from "../../lib/agencySample";
import data from "../../data/bank.json";
import type { ExportedBank } from "../../../src/content/export";
import { byUrgency, flags, INACTIVE_DAYS, READY, SLOW_START_DAYS, SOON_DAYS } from "../../../src/agency/team";

export const metadata: Metadata = {
  title: "For agencies",
  description:
    "Get new agents through the New Jersey Life Producer exam. One join code for your team, and a dashboard showing who's on track, mock exam scores and pass chance.",
  alternates: { canonical: "/for-agencies" },
};

const bank = data as unknown as ExportedBank;
const bp = bank.blueprint;
const pass = bp.passPercent;
const pct = (n: number) => `${Math.round(n * 100)}%`;

/** The top of the sample team's "Needs you this week" list, from the same rules the dashboard uses. */
function excerpt() {
  const now = Date.now();
  const a = sampleAgency(bp, new Set(bank.items.map((i) => i.factId)).size, now);
  return [...a.learners]
    .sort(byUrgency(now, pass))
    .map((l) => ({ who: l.email ?? "Agent", flag: flags(l, now, pass).find((f) => f.level > 0) }))
    .filter((r) => r.flag)
    .slice(0, 4)
    .map((r) => ({ who: r.who, level: r.flag!.level, text: r.flag!.text }));
}

const LEVEL = ["Good news", "Act now", "This week", "Keep an eye on"];

const CHECKS: { q: string; a: string }[] = [
  { q: "Who has stopped studying?", a: `Anyone with no practice in ${INACTIVE_DAYS} days or more.` },
  { q: "Who signed up and never started?", a: `Anyone who joined ${SLOW_START_DAYS} or more days ago and hasn't answered a question.` },
  { q: "Who booked too soon?", a: `Anyone whose exam is ${SOON_DAYS} days out or less with a pass chance under ${pass}%, or not enough practice to estimate one.` },
  { q: "Who is falling behind?", a: "Anyone studying too slowly to cover every topic before their exam date." },
  { q: "Who is ready to book?", a: `Anyone with a pass chance of ${pct(READY)} or higher.` },
  { q: "Where is the whole team weak?", a: "Accuracy by exam section over the last 30 days, and the five topics to cover at your next team meeting." },
];

const FAQ: { q: string; a: string }[] = [
  { q: "What does it cost?", a: "Nothing during the beta, for your agents or for you. There's no card on file, so nothing can be charged." },
  { q: "Does it replace the prelicensing course?", a: "No. New Jersey requires the prelicensing course before the exam. Readyline is the exam prep your agents do alongside it and after it." },
  { q: "What do agents need?", a: "An email address and a browser. It works on a phone, so they can study between other onboarding." },
  { q: "Which exam does it cover?", a: "The New Jersey Life Producer exam, given by PSI. Accident and Health isn't covered yet." },
  { q: "Can I see how an agent answered a question?", a: "No. You see summaries only. Keeping answers private keeps practice honest, because agents guess less when nobody grades each miss." },
  { q: "What if an agent leaves the agency?", a: "Remove them from the dashboard. They keep their own progress, you stop seeing their summary, and the seat opens for someone else." },
];

export default function ForAgencies() {
  const rows = excerpt();
  return (
    <Site>
      <section className="bz-hero" aria-labelledby="bz-title">
        <div className="hx-wrap bz-hero__grid">
          <div>
            <p className="hx-micro">Readyline for agencies</p>
            <h1 id="bz-title" className="bz-title">
              Get new agents licensed, and know who&rsquo;s on track before exam day.
            </h1>
            <p className="bz-lede">
              Your new hires study for the New Jersey Life exam on their own schedule. You get one dashboard that tells you who
              needs a call this week and who&rsquo;s ready to book.
            </p>
            <div className="bz-ctas">
              <a href="#request" className="ws-btn ws-btn--go">
                Request agency access
              </a>
              <a href="/for-agencies/sample" className="ws-btn bz-btn--line">
                Open the sample dashboard
              </a>
            </div>
          </div>

          <aside className="bz-sheet bz-terms" aria-label="At a glance">
            <h2 className="bz-sheet__title">At a glance</h2>
            <dl>
              <div>
                <dt>Price</dt>
                <dd>Free during the beta</dd>
              </div>
              <div>
                <dt>Exam</dt>
                <dd>New Jersey Life Producer (PSI)</dd>
              </div>
              <div>
                <dt>Setup</dt>
                <dd>One join code. Nothing to install.</dd>
              </div>
              <div>
                <dt>Course</dt>
                <dd>
                  {counts.lessons} lessons, {counts.questions} practice questions, mock exams
                </dd>
              </div>
              <div>
                <dt>You see</dt>
                <dd>Status, coverage, section accuracy, mock scores, pass chance</dd>
              </div>
              <div>
                <dt>You don&rsquo;t see</dt>
                <dd>Individual answers</dd>
              </div>
            </dl>
          </aside>
        </div>
      </section>

      <section className="bz-sec" aria-labelledby="bz-week">
        <div className="hx-wrap bz-two">
          <div className="bz-two__head">
            <h2 id="bz-week" className="bz-h2">
              Monday morning, in one list.
            </h2>
            <p>
              The dashboard sorts your team by who needs you most, explains why in one line, and drafts the email. This is the top of
              the sample team&rsquo;s list.
            </p>
            <a href="/for-agencies/sample" className="bz-link">
              See the full sample dashboard
            </a>
          </div>
          <div className="bz-sheet bz-queue">
            <h3 className="bz-sheet__title">Needs you this week</h3>
            <ol>
              {rows.map((r) => (
                <li key={r.who}>
                  <span className={`bz-stamp bz-stamp--${r.level}`}>{LEVEL[r.level]}</span>
                  <div>
                    <b>{r.who}</b>
                    <p>{r.text}</p>
                  </div>
                </li>
              ))}
            </ol>
            <p className="bz-sheet__foot">Fictional agents. Dates are relative to today.</p>
          </div>
        </div>
      </section>

      <section className="bz-sec" aria-labelledby="bz-checks">
        <div className="hx-wrap">
          <h2 id="bz-checks" className="bz-h2">
            The questions it answers, and the rule behind each.
          </h2>
          <table className="bz-ledger">
            <thead>
              <tr>
                <th scope="col">Your question</th>
                <th scope="col">How the dashboard decides</th>
              </tr>
            </thead>
            <tbody>
              {CHECKS.map((c) => (
                <tr key={c.q}>
                  <th scope="row">{c.q}</th>
                  <td>{c.a}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <p className="bz-note">
            Pass chance appears only once an agent has answered enough questions across the exam&rsquo;s sections. Until then the
            dashboard says how many more answers it needs. You can also export the whole team to CSV.
          </p>
        </div>
      </section>

      <section className="bz-sec" aria-labelledby="bz-setup">
        <div className="hx-wrap bz-two">
          <div className="bz-two__head">
            <h2 id="bz-setup" className="bz-h2">
              Setup takes one email.
            </h2>
            <p>Nothing to integrate or install.</p>
          </div>
          <ol className="bz-steps">
            <li>
              <b>Request access below.</b>
              <p>Tell us your agency and how many agents you&rsquo;re licensing. We set up your dashboard and send your join code.</p>
            </li>
            <li>
              <b>Send the code to your new hires.</b>
              <p>
                They sign up and enter it once. The dashboard has a ready-made invite message you can copy.
              </p>
            </li>
            <li>
              <b>Check the list each week.</b>
              <p>Reach out to whoever it flags. Everyone else is on pace.</p>
            </li>
          </ol>
        </div>
      </section>

      <section className="bz-sec" aria-labelledby="bz-privacy">
        <div className="hx-wrap">
          <h2 id="bz-privacy" className="bz-h2">
            What you see, and what stays with the agent.
          </h2>
          <div className="bz-split">
            <div className="bz-sheet">
              <h3 className="bz-sheet__title">On your dashboard</h3>
              <ul className="bz-list bz-list--yes">
                <li>Status: not started, studying, ready to book, passed</li>
                <li>Exam date or target date, and days left</li>
                <li>How much of the outline they&rsquo;ve covered</li>
                <li>Accuracy by exam section</li>
                <li>Mock exam scores and pass chance</li>
                <li>Days studied in the last two weeks</li>
              </ul>
            </div>
            <div className="bz-sheet">
              <h3 className="bz-sheet__title">Private to the agent</h3>
              <ul className="bz-list bz-list--no">
                <li>How they answered any single question</li>
                <li>Which questions they missed</li>
                <li>How sure they said they were</li>
              </ul>
              <p className="bz-sheet__foot">
                Agents can leave your team at any time and keep their own progress.
              </p>
            </div>
          </div>
        </div>
      </section>

      <section className="bz-sec" aria-labelledby="bz-faq">
        <div className="hx-wrap bz-two">
          <div className="bz-two__head">
            <h2 id="bz-faq" className="bz-h2">
              Questions managers ask
            </h2>
          </div>
          <div className="ws-faq bz-faq">
            {FAQ.map((f) => (
              <details key={f.q}>
                <summary>{f.q}</summary>
                <p>{f.a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      <section className="bz-sec bz-sec--request" id="request" aria-labelledby="bz-request">
        <div className="hx-wrap bz-two">
          <div className="bz-two__head">
            <h2 id="bz-request" className="bz-h2">
              Request agency access
            </h2>
            <p>Free during the beta, for agencies too.</p>
          </div>
          <div className="bz-sheet bz-form">
            <AgencyRequestForm />
          </div>
        </div>
      </section>
    </Site>
  );
}
