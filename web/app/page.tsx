import type { Metadata } from "next";
import { Site } from "../components/marketing/Chrome";
import HeroQuestion from "../components/marketing/HeroQuestion";
import Motion from "../components/marketing/Motion";
import { blueprint, counts, lawQuote, sampleQuestion, SITE_URL, topicNames } from "../lib/site";

export const metadata: Metadata = {
  title: { absolute: "Readyline: New Jersey Life Producer exam prep" },
  description: `Don't book the NJ Life exam on a hunch. ${counts.lessons} lessons and ${counts.questions} practice questions, each traced to New Jersey insurance law, and a pass chance that only shows when it's earned. Free during the beta.`,
  alternates: { canonical: "/" },
  openGraph: { title: "Readyline: New Jersey Life Producer exam prep", url: SITE_URL, siteName: "Readyline", type: "website" },
};

const FAQ: { q: string; a: string }[] = [
  { q: "Which exam does Readyline cover?",
    a: "The New Jersey Life Producer exam, given by PSI for the New Jersey Department of Banking and Insurance. Health, property and casualty aren't covered yet." },
  { q: "Does it replace the prelicensing course?",
    a: "No. New Jersey requires an approved prelicensing course before the exam. Readyline is exam prep you use alongside it, to learn the material and check you're ready." },
  { q: "How much does it cost?",
    a: "Nothing during the beta. Create an account and every lesson, practice question and mock exam is open to you." },
  { q: "Where do the questions come from?",
    a: "Every question is written from a specific sentence of New Jersey law, a regulation, or an official insurance guide, and links back to it. Each one was also answered by an independent reviewer who never saw the answer key, so questions with two defensible answers were caught and fixed." },
  { q: "How long does it take?",
    a: `The ${counts.lessons} lessons take about 7 hours in all. After that, most of the work is a short daily review that brings back what you're about to forget, plus full mock exams.` },
  { q: "Does it work on my phone?",
    a: "Yes. Readyline runs in your browser on a phone, tablet or computer, and your progress follows your account." },
];

const STEPS = [
  { title: "Learn it through a client's problem.",
    body: `Each of the ${counts.lessons} lessons opens with a client in a real situation, then gives you the rule, the traps the exam sets around it, and harder cases. Rules stick when they're attached to a person.` },
  { title: "Review it right before you'd forget it.",
    body: "Your daily set mixes new questions with the ones you're about to lose, timed from your own answers. Miss one and it comes back sooner. Get it right and it waits longer." },
  { title: "Book the exam when the numbers say so.",
    body: `Mock exams follow the real ${blueprint.scoredItems}-question mix. Your pass chance stays locked until there's enough evidence behind it, so when it shows up, it means something.` },
];

export default function Home() {
  const law = lawQuote("II2-06");
  const sections = blueprint.sections.length;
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
      <Motion />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />

      <div className="hx">
        {/* HERO: one sentence, very large, with the answer sheet laid over its corner */}
        <section className="hx-hero" aria-labelledby="hx-title">
          <div className="hx-hero__grid">
            <p className="hx-micro hx-micro--a">New Jersey Life Producer exam prep</p>
            <p className="hx-micro hx-micro--b">Free during the beta</p>
            <h1 id="hx-title" className="hx-title">
              <span className="hx-line"><span>Don&rsquo;t book</span></span>
              <span className="hx-line"><span>the exam</span></span>
              <span className="hx-line"><span>on a hunch.</span></span>
            </h1>
            <div className="hx-hero__copy">
              <p className="hx-lede">
                Readyline teaches every rule on the NJ Life exam, drills the ones you&rsquo;re about to forget, and tells you
                when you&rsquo;re ready, only once your answers prove it.
              </p>
              <div className="hx-cta">
                <a href="/app?signup" className="ws-btn ws-btn--go hx-cta__btn" data-magnetic>
                  Start studying free
                </a>
                <a href="/quiz" className="hx-textlink">Or take the 10-question quiz</a>
              </div>
            </div>
            <div className="hx-hero__sheet">
              <HeroQuestion q={sampleQuestion()} />
            </div>
          </div>
        </section>

        {/* TOPIC BAND: every topic on the exam outline, moving past */}
        <div className="hx-band" aria-label={`Covers all ${topicNames.length} topics on the exam outline`}>
          <div className="hx-band__track" aria-hidden="true">
            {[0, 1].map((copy) => (
              <span className="hx-band__set" key={copy}>
                {topicNames.map((t) => (
                  <span className="hx-band__item" key={`${copy}-${t}`}>
                    {t}
                  </span>
                ))}
              </span>
            ))}
          </div>
        </div>

        {/* HOW IT WORKS: a sticky bubble fills as you scroll through the three steps */}
        <section className="hx-steps" aria-labelledby="hx-how">
          <div className="hx-steps__grid">
            <div className="hx-steps__pin">
              <h2 id="hx-how" className="hx-h2">Three habits that get people through.</h2>
              <div className="hx-dial" data-steps data-active="1" aria-hidden="true">
                <span className="hx-dial__n hx-dial__n--1">1</span>
                <span className="hx-dial__n hx-dial__n--2">2</span>
                <span className="hx-dial__n hx-dial__n--3">3</span>
              </div>
            </div>
            <ol className="hx-steps__list">
              {STEPS.map((s, i) => (
                <li key={s.title} className={`hx-step${i === 0 ? " is-active" : ""}`} data-step={i + 1}>
                  <p className="hx-micro">Step {i + 1} of 3</p>
                  <h3>{s.title}</h3>
                  <p>{s.body}</p>
                </li>
              ))}
            </ol>
          </div>
        </section>

        {/* PROOF: a bento of what's inside, at different sizes */}
        <section className="hx-proof" aria-labelledby="hx-proof">
          <div className="hx-wrap">
            <h2 id="hx-proof" className="hx-h2" data-reveal>
              Written from the law. Not from other prep books.
            </h2>
            <div className="hx-bento">
              <article className="hx-tile hx-tile--law" data-reveal>
                <p className="hx-micro">Every answer shows its source</p>
                <blockquote className="hx-quote">
                  <p>&ldquo;{law.quote}&rdquo;</p>
                  <footer>{law.citation}</footer>
                </blockquote>
                <p className="hx-tile__foot">
                  After each question you see the exact sentence of law it tests. {counts.questions} questions, every one
                  traced.
                </p>
              </article>
              <article className="hx-tile hx-tile--num" data-reveal>
                <b className="hx-big">{counts.lessons}</b>
                <p>lessons, one for every topic on the exam outline. About 7 hours in all.</p>
              </article>
              <article className="hx-tile hx-tile--lock" data-reveal>
                <div className="hx-meter" aria-hidden="true">
                  <span />
                </div>
                <h3>Your pass chance stays locked until it&rsquo;s honest.</h3>
                <p>It appears only after you&rsquo;ve covered the exam and its predictions match your real answers.</p>
              </article>
              <article className="hx-tile hx-tile--num2" data-reveal>
                <b className="hx-big">{counts.facts}</b>
                <p>rules from New Jersey and federal law, regulations and official insurance guides.</p>
              </article>
              <article className="hx-tile hx-tile--review" data-reveal>
                <h3>Checked by a reviewer who never saw the answers.</h3>
                <p>
                  Each question was answered blind. Any question with two defensible answers was caught and rewritten.
                </p>
              </article>
              <article className="hx-tile hx-tile--mix" data-reveal>
                <p className="hx-micro">Same mix as the real exam</p>
                <div className="hx-mix" role="img" aria-label={`${blueprint.scoredItems} scored questions across ${sections} sections`}>
                  {blueprint.sections.map((s) => (
                    <span key={s.code} style={{ flexGrow: s.items }} title={`${s.name}: ${s.items} questions`}>
                      <i>{s.code}</i>
                      <em>{s.items}</em>
                    </span>
                  ))}
                </div>
                <p>
                  {blueprint.scoredItems} scored questions, {blueprint.timeMinutes / 60} hours, {blueprint.passPercent}% to pass.
                </p>
              </article>
            </div>
          </div>
        </section>

        {/* AGENCIES: offset band */}
        <section className="hx-agency" aria-labelledby="hx-agency">
          <div className="hx-wrap hx-agency__grid" data-reveal>
            <h2 id="hx-agency" className="hx-h2">
              Training a class of new agents?
            </h2>
            <div>
              <p>
                One join code for your hires. One dashboard that tells you who&rsquo;s stalled, who&rsquo;s behind, and
                who&rsquo;s ready to book, with an email ready to send. You never see anyone&rsquo;s answers.
              </p>
              <a href="/for-agencies/sample" className="ws-btn ws-btn--plain">
                Try the sample dashboard
              </a>
            </div>
          </div>
        </section>

        {/* FAQ: the heading stays put while the answers scroll */}
        <section className="hx-faq" aria-labelledby="hx-faq">
          <div className="hx-wrap hx-faq__grid">
            <h2 id="hx-faq" className="hx-h2 hx-faq__head">Before you start</h2>
            <div className="ws-faq hx-faq__list">
              {FAQ.map((f) => (
                <details key={f.q}>
                  <summary>{f.q}</summary>
                  <p>{f.a}</p>
                </details>
              ))}
            </div>
          </div>
        </section>

        {/* CLOSE */}
        <section className="hx-close" aria-labelledby="hx-close">
          <div className="hx-wrap">
            <h2 id="hx-close" className="hx-close__title" data-reveal>
              Start tonight.
            </h2>
            <div className="hx-close__row" data-reveal>
              <p>The first lesson takes about five minutes. Your first review is waiting tomorrow.</p>
              <a href="/app?signup" className="ws-btn ws-btn--go hx-cta__btn" data-magnetic>
                Start studying free
              </a>
            </div>
          </div>
        </section>
      </div>
    </Site>
  );
}
