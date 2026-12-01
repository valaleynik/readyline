import type { Metadata } from "next";
import { Site } from "../../components/marketing/Chrome";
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
  return (
    <Site>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />
      <section className="ws-page-head">
        <div className="ws-wrap">
          <h1>The New Jersey Life Producer exam, section by section</h1>
          <p className="ws-lede">
            The exam is given by PSI for the New Jersey Department of Banking and Insurance. Here's what it covers and how
            the questions are split, so you can plan your studying.
          </p>
        </div>
      </section>

      <section className="ws-sec" aria-labelledby="format">
        <div className="ws-wrap">
          <h2 id="format">The format</h2>
          <div className="ws-prose" style={{ marginTop: 20 }}>
            <p>
              Exam prep providers report {blueprint.scoredItems} scored multiple-choice questions, a passing score of{" "}
              {blueprint.passPercent}% and a time limit of {blueprint.timeMinutes} minutes. PSI's candidate bulletin adds
              that 5 to 19 extra questions may appear that aren't scored, and you won't know which ones they are.
            </p>
            <p>
              PSI's bulletin is the official word on format, fees and scheduling. Check it before you book:{" "}
              <a href={PSI_BULLETIN} rel="noopener">PSI New Jersey insurance exams</a>.
            </p>
          </div>
        </div>
      </section>

      <section className="ws-sec ws-sec--tint" aria-labelledby="sections">
        <div className="ws-wrap">
          <h2 id="sections">The six sections</h2>
          <p className="ws-intro">
            Section V, New Jersey law common to every line, is the largest: {blueprint.sections.find((s) => s.code === "V")?.items} of
            the {total} scored questions.
          </p>
          <table className="ws-table">
            <thead>
              <tr>
                <th scope="col">Section</th>
                <th scope="col">What it covers</th>
                <th scope="col">Questions</th>
              </tr>
            </thead>
            <tbody>
              {blueprint.sections.map((s) => (
                <tr key={s.code}>
                  <td>{s.code}</td>
                  <td>
                    <strong>{s.name}</strong>
                    <p className="ws-topics">{s.topics.map((t) => t.name).join(", ")}</p>
                  </td>
                  <td>{s.items}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      <section className="ws-sec" aria-labelledby="study">
        <div className="ws-wrap ws-band">
          <div>
            <h2 id="study">Study every section with Readyline</h2>
            <p>
              {counts.lessons} lessons and {counts.questions} practice questions cover every topic above, each traced to
              the New Jersey law it comes from. Free during the beta.
            </p>
          </div>
          <div>
            <a href="/app?signup" className="ws-btn ws-btn--go">Start studying free</a>
            <p className="ws-fine">
              Or <a href="/quiz" className="ws-link">try the free quiz</a> first.
            </p>
          </div>
        </div>
      </section>
    </Site>
  );
}
