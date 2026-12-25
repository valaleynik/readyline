import type { Metadata } from "next";
import { Site } from "../../components/marketing/Chrome";
import { CloseBand, PageHero, SplitSection } from "../../components/marketing/Poster";
import { blueprint, counts } from "../../lib/site";

export const metadata: Metadata = {
  title: "The New Jersey Life Producer exam: what's on it",
  description:
    "The six sections of the New Jersey Life Producer exam, the topics in each, how many questions each section has, and the passing score.",
  alternates: { canonical: "/nj-life-exam" },
};

const PSI_BULLETIN = "https://test-takers.psiexams.com/njins";

export default function ExamGuide() {
  const total = blueprint.sections.reduce((n, s) => n + s.items, 0);
  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "Article",
    headline: "The New Jersey Life Producer exam: what's on it",
    about: "New Jersey Life Producer licensing exam",
    publisher: { "@type": "Organization", name: "Readyline" },
  };
  const maxItems = Math.max(...blueprint.sections.map((s) => s.items));
  return (
    <Site>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />
      <PageHero
        micro={["The New Jersey Life Producer exam", "Given by PSI for NJ DOBI"]}
        lines={[`${blueprint.sections.length} sections.`, `${total} questions.`, `${blueprint.passPercent}% to pass.`]}
        lede="Here's what the exam covers and how the questions are split across its sections, so you can put your study time where the points are."
      />

      <SplitSection id="format" title="The format">
        <div className="hx-stats">
          <div>
            <b>{blueprint.scoredItems}</b>
            <span>scored multiple-choice questions</span>
          </div>
          <div>
            <b>{blueprint.timeMinutes / 60}h</b>
            <span>to finish ({blueprint.timeMinutes} minutes)</span>
          </div>
          <div>
            <b>{blueprint.passPercent}%</b>
            <span>passing score</span>
          </div>
        </div>
        <p style={{ marginTop: 28 }}>
          Exam prep providers report these numbers. PSI&rsquo;s candidate bulletin adds that 5 to 19 extra questions may appear
          that aren&rsquo;t scored, and you won&rsquo;t know which ones they are.
        </p>
        <p>
          PSI&rsquo;s bulletin is the official word on format, fees and scheduling. Check it before you book:{" "}
          <a href={PSI_BULLETIN} rel="noopener">PSI New Jersey insurance exams</a>.
        </p>
        <p className="hx-disclaimer">
          Readyline is exam prep only. It doesn&rsquo;t replace the prelicensing course New Jersey requires before the exam, and it
          isn&rsquo;t affiliated with PSI or the New Jersey Department of Banking and Insurance.
        </p>
      </SplitSection>

      <section className="hx-sec hx-sec--sheet" aria-labelledby="sections">
        <div className="hx-wrap">
          <h2 id="sections" className="hx-h2" data-reveal>
            Where the {total} questions come from
          </h2>
          <p className="hx-split__intro" style={{ marginTop: 20, marginBottom: 40 }} data-reveal>
            Section V, New Jersey law common to every line, is the largest: {blueprint.sections.find((s) => s.code === "V")?.items} of the{" "}
            {total} scored questions.
          </p>
          <ol className="hx-sections">
            {blueprint.sections.map((s) => (
              <li key={s.code} data-reveal>
                <span className="hx-sections__n" aria-hidden="true">
                  {s.code}
                </span>
                <div>
                  <h3>
                    <span className="ws-sr">Section {s.code}: </span>
                    {s.name}
                  </h3>
                  <p>{s.topics.map((t) => t.name).join(", ")}</p>
                </div>
                <div className="hx-sections__count">
                  <b>{s.items}</b>
                  <small>{Math.round((100 * s.items) / total)}% of the exam</small>
                  <span className="hx-sections__bar" aria-hidden="true">
                    <i style={{ width: `${(100 * s.items) / maxItems}%` }} />
                  </span>
                </div>
              </li>
            ))}
          </ol>
        </div>
      </section>

      <CloseBand
        title="Study every section."
        text={`${counts.lessons} lessons and ${counts.questions} practice questions cover every topic above, each traced to the New Jersey law it comes from. Free during the beta.`}
        href="/app?signup"
        label="Start studying free"
        extra={
          <p className="hx-close__alt">
            Or <a href="/quiz">try the free quiz</a> first.
          </p>
        }
      />
    </Site>
  );
}
