import type { Metadata } from "next";
import { Site } from "../../components/marketing/Chrome";
import AgencyRequestForm from "../../components/marketing/AgencyRequestForm";
import { counts } from "../../lib/site";

export const metadata: Metadata = {
  title: "For agencies",
  description:
    "Get new agents through the New Jersey Life Producer exam. One join code for your team, and a dashboard showing who's on track, mock exam scores and pass chance.",
  alternates: { canonical: "/for-agencies" },
};

export default function ForAgencies() {
  return (
    <Site>
      <section className="ws-page-head">
        <div className="ws-wrap">
          <h1>Get your new agents licensed, and see who's on track before exam day.</h1>
          <p className="ws-lede">
            Your hires study on their own schedule. You see one dashboard with each agent's progress, mock exam scores
            and pass chance, so you know who needs a nudge before they book the New Jersey Life exam.
          </p>
          <div className="ws-ctas">
            <a href="/for-agencies/sample" className="ws-btn ws-btn--go">
              See a sample dashboard
            </a>
          </div>
          <p className="ws-fine">
            Fictional agents, the real dashboard. Ready to start? <a href="#request" className="ws-link">Request agency access</a>.
          </p>
        </div>
      </section>

      <section className="ws-sec" aria-labelledby="how">
        <div className="ws-wrap">
          <h2 id="how">How it works for your team</h2>
          <ol className="ws-steps">
            <li>
              <h3>Share one join code</h3>
              <p>We set up your agency with a code. New hires enter it once, and they're on your team.</p>
            </li>
            <li>
              <h3>They study the same material</h3>
              <p>
                Every agent gets the full course: {counts.lessons} lessons, {counts.questions} practice questions traced to
                New Jersey law, daily reviews and mock exams.
              </p>
            </li>
            <li>
              <h3>The dashboard tells you who needs you</h3>
              <p>
                Each week it lists who's stalled, behind or not ready for a close exam date, with an email ready to send.
                It shows who's ready to book, and the topics the whole team keeps missing.
              </p>
            </li>
          </ol>
        </div>
      </section>

      <section className="ws-sec ws-sec--tint" aria-labelledby="privacy">
        <div className="ws-wrap ws-split">
          <div>
            <h2 id="privacy">You see progress, not their answers</h2>
          </div>
          <div className="ws-prose">
            <p>
              The dashboard shows summaries: status, coverage, accuracy by exam section, scores and pass chance. Individual answers stay private to
              the agent, which keeps practice honest. People guess less when nobody is grading every miss.
            </p>
            <p>
              Pass chance only appears once an agent has answered enough questions across the exam's sections. Until
              then the dashboard says how many more answers it needs.
            </p>
          </div>
        </div>
      </section>

      <section className="ws-sec" aria-labelledby="request">
        <div className="ws-wrap ws-split">
          <div>
            <h2 id="request">Request agency access</h2>
            <p className="ws-intro">
              Readyline is free during the beta, for agencies too. Tell us about your team and we'll set up your agency
              and its join code.
            </p>
          </div>
          <AgencyRequestForm />
        </div>
      </section>
    </Site>
  );
}
