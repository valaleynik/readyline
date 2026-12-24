import type { Metadata } from "next";
import { Site } from "../../components/marketing/Chrome";
import AgencyRequestForm from "../../components/marketing/AgencyRequestForm";
import { PageHero, SplitSection } from "../../components/marketing/Poster";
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
      <PageHero
        micro={["Readyline for agencies", "Free during the beta"]}
        lines={["Know who'll pass", "before they book."]}
        lede="Your new hires study on their own schedule. You get one dashboard that tells you who's stalled, who's behind and who's ready, before anyone books the New Jersey Life exam."
      >
        <div className="hx-cta">
          <a href="/for-agencies/sample" className="ws-btn ws-btn--go hx-cta__btn" data-magnetic>
            See the sample dashboard
          </a>
          <a href="#request" className="hx-textlink">
            Or request agency access
          </a>
        </div>
      </PageHero>

      <section className="hx-sec" aria-labelledby="how">
        <div className="hx-wrap">
          <h2 id="how" className="hx-h2" data-reveal>
            One code in. One dashboard out.
          </h2>
          <ol className="hx-stagger">
            <li data-reveal>
              <h3>Share one join code.</h3>
              <p>We set up your agency with a code. New hires enter it once, and they&rsquo;re on your team.</p>
            </li>
            <li data-reveal>
              <h3>Everyone studies the same material.</h3>
              <p>
                Every agent gets the full course: {counts.lessons} lessons, {counts.questions} practice questions traced to New
                Jersey law, daily reviews and mock exams.
              </p>
            </li>
            <li data-reveal>
              <h3>The dashboard tells you who needs you.</h3>
              <p>
                Each week it lists who&rsquo;s stalled, behind or not ready for a close exam date, with an email ready to send. It
                shows who&rsquo;s ready to book, and the topics the whole team keeps missing.
              </p>
            </li>
          </ol>
        </div>
      </section>

      <SplitSection id="privacy" title="You see progress. Never their answers." tint>
        <p>
          The dashboard shows summaries: status, coverage, accuracy by exam section, scores and pass chance. Individual answers
          stay private to the agent, which keeps practice honest. People guess less when nobody is grading every miss.
        </p>
        <p>
          Pass chance only appears once an agent has answered enough questions across the exam&rsquo;s sections. Until then the
          dashboard says how many more answers it needs.
        </p>
      </SplitSection>

      <SplitSection
        id="request"
        title="Request agency access"
        intro="Readyline is free during the beta, for agencies too. Tell us about your team and we'll set up your agency and its join code."
      >
        <div className="hx-card">
          <AgencyRequestForm />
        </div>
      </SplitSection>
    </Site>
  );
}
