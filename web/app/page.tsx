import type { Metadata } from "next";
import { Site } from "../components/marketing/Chrome";
import HeroQuestion from "../components/marketing/HeroQuestion";
import { counts, sampleQuestion, SITE_URL } from "../lib/site";

export const metadata: Metadata = {
  title: { absolute: "Readyline: New Jersey Life Producer exam prep" },
  description: `Study for the New Jersey Life Producer exam with ${counts.lessons} lessons and ${counts.questions} practice questions, each traced to New Jersey insurance law. Free during the beta.`,
  alternates: { canonical: "/" },
  openGraph: { title: "Readyline: New Jersey Life Producer exam prep", url: SITE_URL, siteName: "Readyline", type: "website" },
};

const FAQ: { q: string; a: string }[] = [
  { q: "Which exam does Readyline cover?",
    a: "The New Jersey Life Producer exam, given by PSI for the New Jersey Department of Banking and Insurance. Health, property and casualty aren't covered yet." },
  { q: "How much does it cost?",
    a: "Nothing during the beta. Create an account and every lesson, practice question and mock exam is open to you." },
  { q: "Where do the questions come from?",
    a: `Every question is written from a specific sentence of New Jersey law, a regulation, or an official insurance guide, and links back to it. Each one was also answered by an independent reviewer who never saw the answer key, so questions with two defensible answers were caught and fixed.` },
  { q: "How long does it take?",
    a: `The ${counts.lessons} lessons take about 7 hours in all. After that, most of the work is a short daily review that brings back what you're about to forget, plus full mock exams.` },
  { q: "Will it tell me if I'm ready?",
    a: "Yes, but only once it has enough of your answers to say so honestly. Until then it shows what it still needs, such as more questions in a section you haven't practiced." },
  { q: "Does it work on my phone?",
    a: "Yes. Readyline runs in your browser on a phone, tablet or computer, and your progress follows your account." },
];

export default function Home() {
  const jsonLd = [
    { "@context": "https://schema.org", "@type": "Organization", name: "Readyline", url: SITE_URL, logo: `${SITE_URL}/brand/readyline-logo.svg` },
    { "@context": "https://schema.org", "@type": "Course", name: "New Jersey Life Producer exam prep", url: SITE_URL,
      description: `${counts.lessons} lessons and ${counts.questions} practice questions for the New Jersey Life Producer exam, each traced to New Jersey insurance law.`,
      provider: { "@type": "Organization", name: "Readyline", url: SITE_URL },
      offers: { "@type": "Offer", price: "0", priceCurrency: "USD", category: "Free beta" },
      hasCourseInstance: { "@type": "CourseInstance", courseMode: "online", courseWorkload: "PT7H" } },
    { "@context": "https://schema.org", "@type": "FAQPage",
      mainEntity: FAQ.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })) },
  ];

  return (
    <Site>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />

      <section className="ws-hero">
        <div className="ws-wrap">
          <div>
            <h1>Pass the New Jersey Life exam knowing you were ready.</h1>
            <p className="ws-lede">
              Short story lessons, daily practice that brings back what you're about to forget, and a pass chance that
              only appears once your answers back it up. Every question is traced to New Jersey insurance law.
            </p>
            <div className="ws-ctas">
              <a href="/app?signup" className="ws-btn ws-btn--go">Start studying free</a>
              <a href="/quiz" className="ws-btn ws-btn--plain">Take the free 10-question quiz</a>
            </div>
            <p className="ws-fine">Free during the beta. No card needed.</p>
          </div>
          <HeroQuestion q={sampleQuestion()} />
        </div>
      </section>

      <section className="ws-sec" aria-labelledby="how">
        <div className="ws-wrap">
          <h2 id="how">Three things, every day you study</h2>
          <ol className="ws-steps">
            <li>
              <h3>Learn it through a story</h3>
              <p>
                Each lesson follows a client with a real problem, then gives you the rule, the traps the exam sets, and
                harder cases. {counts.lessons} lessons cover every topic on the exam outline.
              </p>
            </li>
            <li>
              <h3>Review before you forget</h3>
              <p>
                Your daily set mixes new questions with ones you're about to forget, timed from your own answers. Miss
                one and it comes back sooner.
              </p>
            </li>
            <li>
              <h3>Know when you're ready</h3>
              <p>
                Full mock exams follow the real exam's section mix. Your pass chance stays hidden until there's enough
                evidence, so the number means something.
              </p>
            </li>
          </ol>
        </div>
      </section>

      <section className="ws-sec ws-sec--tint" aria-labelledby="built">
        <div className="ws-wrap ws-split">
          <div>
            <h2 id="built">Built from the law, then checked by someone who didn't write it</h2>
            <p className="ws-intro">
              Prep books paraphrase other prep books. Readyline starts from the statute or regulation itself, quotes
              the exact sentence each answer rests on, and shows it to you after every question.
            </p>
          </div>
          <ul className="ws-facts">
            <li><b>{counts.questions}</b><span>practice questions, each linked to the sentence of law it tests</span></li>
            <li><b>{counts.facts}</b><span>rules from New Jersey and federal law, regulations and official insurance guides</span></li>
            <li><b>{counts.lessons}</b><span>lessons, one for every part of the exam outline</span></li>
            <li><b>0</b><span>questions copied from exam-prep sites</span></li>
          </ul>
        </div>
      </section>

      <section className="ws-sec" aria-labelledby="agencies">
        <div className="ws-wrap ws-band">
          <div>
            <h2 id="agencies">Licensing a team of new agents?</h2>
            <p>
              Give your hires one join code. You'll see who's on track, who's falling behind, their mock exam scores and
              their pass chance, without reading anyone's answers.
            </p>
          </div>
          <a href="/for-agencies" className="ws-btn ws-btn--plain">Readyline for agencies</a>
        </div>
      </section>

      <section className="ws-sec ws-sec--tint" aria-labelledby="faq">
        <div className="ws-wrap">
          <h2 id="faq">Questions people ask first</h2>
          <div className="ws-faq">
            {FAQ.map((f) => (
              <details key={f.q}>
                <summary>{f.q}</summary>
                <p>{f.a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      <section className="ws-sec" aria-labelledby="start">
        <div className="ws-wrap ws-band">
          <div>
            <h2 id="start">Start with one lesson tonight</h2>
            <p>It takes about five minutes, and your first review is ready tomorrow.</p>
          </div>
          <a href="/app?signup" className="ws-btn ws-btn--go">Start studying free</a>
        </div>
      </section>
    </Site>
  );
}
