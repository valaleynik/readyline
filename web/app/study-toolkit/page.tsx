import type { Metadata } from "next";
import { Site } from "../../components/marketing/Chrome";
import { PageHero } from "../../components/marketing/Poster";
import PrintButton from "../../components/marketing/PrintButton";
import { keyNumbers, studyPlan, toolkitBlueprint as bp } from "../../lib/toolkit";

export const metadata: Metadata = {
  title: "NJ Life Exam Study Toolkit",
  description: "How the New Jersey Life Producer exam is built, the key numbers to know, and a 14-day study plan.",
  robots: { index: false, follow: true },
};

const PSI_BULLETIN = "https://test-takers.psiexams.com/njins";

export default function Toolkit() {
  const total = bp.sections.reduce((n, s) => n + s.items, 0);
  return (
    <Site>
      <PageHero
        micro={["NJ Life Exam Study Toolkit", "Free to keep"]}
        lines={["Everything", "worth a point."]}
        lede="The exam layout, the numbers people forget and a 14-day plan, all from the same verified New Jersey law and federal rules Readyline's lessons are built on. Bookmark it or save it as a PDF."
      >
        <div className="hx-cta">
          <PrintButton />
        </div>
      </PageHero>
      <div className="hx-sec">
      <article className="hx-wrap ws-kit hx-kit">

        <section aria-labelledby="k-exam">
          <h2 id="k-exam">1. How the exam is built</h2>
          <p>
            {bp.scoredItems} scored multiple-choice questions, {bp.timeMinutes} minutes, and a passing score of {bp.passPercent}%.
            Spend your time where the questions are.
          </p>
          <table className="ws-table ws-quiz__table">
            <thead>
              <tr>
                <th scope="col">Section</th>
                <th scope="col">Questions</th>
                <th scope="col">Share</th>
              </tr>
            </thead>
            <tbody>
              {bp.sections.map((s) => (
                <tr key={s.code}>
                  <td>{s.name}</td>
                  <td>{s.items}</td>
                  <td>{Math.round((s.items / total) * 100)}%</td>
                </tr>
              ))}
            </tbody>
          </table>
        </section>

        <section aria-labelledby="k-numbers">
          <h2 id="k-numbers">2. Key numbers to know</h2>
          <p>Deadlines, ages and dollar limits are easy points on exam day. Each one below comes with the law it's from.</p>
          {keyNumbers().map((g) => (
            <div key={g.title} className="ws-kit__group">
              <h3>{g.title}</h3>
              <ul>
                {g.facts.map((f) => (
                  <li key={f.statement}>
                    {f.statement} <span className="ws-kit__cite">{f.citation}</span>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </section>

        <section aria-labelledby="k-plan">
          <h2 id="k-plan">3. A 14-day study plan</h2>
          <p>Study days are split in proportion to how many questions each section has. Adjust if your quiz showed a weak spot.</p>
          <table className="ws-table ws-kit__plan">
            <tbody>
              {studyPlan().map((p) => (
                <tr key={p.days}>
                  <td>{p.days}</td>
                  <td>{p.focus}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </section>

        <section aria-labelledby="k-how">
          <h2 id="k-how">4. How to study so it sticks</h2>
          <ul>
            <li>Learn the rule, not the question. Exam questions retell the same rule as a new client story.</li>
            <li>After each practice question, say the rule behind it in one sentence. If you can't, you don't know it yet.</li>
            <li>Mix sections in practice once you've covered them. Switching topics feels harder and helps you remember more.</li>
            <li>Watch for "except" and "not" in the question, and for answers that are true but don't answer what was asked.</li>
          </ul>
        </section>

        <section aria-labelledby="k-day">
          <h2 id="k-day">5. Before exam day</h2>
          <p>
            PSI's candidate bulletin is the official source for ID rules, fees, rescheduling and what you can bring. Read it before you
            book: <a href={PSI_BULLETIN} rel="noopener">PSI New Jersey insurance exams</a>.
          </p>
        </section>

        <aside className="ws-quiz__next">
          <h2>Want the full course?</h2>
          <p>A lesson for every topic, adaptive practice and a pass prediction. Free during the beta.</p>
          <a className="ws-btn ws-btn--go" href="/app?signup">Create a free account</a>
        </aside>
      </article>
      </div>
    </Site>
  );
}
