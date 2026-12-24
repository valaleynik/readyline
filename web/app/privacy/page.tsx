import type { Metadata } from "next";
import { Site } from "../../components/marketing/Chrome";
import { PageHero } from "../../components/marketing/Poster";
import { CONTACT_EMAIL, LEGAL_UPDATED } from "../../lib/site";

export const metadata: Metadata = {
  title: "Privacy policy",
  description: "What Readyline collects, why, who can see it, and how to get it deleted.",
  alternates: { canonical: "/privacy" },
};

export default function Privacy() {
  return (
    <Site>
      <PageHero
        micro={["Privacy policy", `Last updated ${LEGAL_UPDATED}`]}
        lines={["Privacy", "policy."]}
        lede="The short version: we keep what you need to study, we don't sell it, and you can have it deleted."
      />
      <section className="hx-sec">
        <div className="hx-wrap hx-legal ws-legal">
          <h2>What we collect</h2>
          <ul>
            <li><strong>Your account:</strong> your email address and a password. The password is stored only as a secure hash by our authentication provider; we never see it.</li>
            <li><strong>Your studying:</strong> the questions you answer, whether you got them right, how sure you said you were, and when. Also the lessons you finish, your exam date, your mock exams, your weekly goal, and the exam result you report.</li>
            <li><strong>Quiz signups:</strong> if you ask for your quiz results by email, your email address, your quiz answers, score and the sections you missed, and where you came from (campaign tags in the link, or the site that sent you).</li>
            <li><strong>Referrals:</strong> if you sign up with a friend's invite link, we record that their link brought you. They see only how many people joined with their link, never who.</li>
            <li><strong>Agency requests:</strong> if you fill in the agency form, your name, work email, agency name, the number of agents and your message.</li>
            <li><strong>Technical basics:</strong> our hosting provider keeps standard server logs (such as IP address, browser type and the page requested) to run and secure the site.</li>
            <li><strong>Usage counts:</strong> Vercel Web Analytics counts page visits and a few steps, like creating an account or finishing a lesson. It uses no cookies and doesn't identify you.</li>
          </ul>
          <p>
            We don't collect payment details. We advertise on Meta (Facebook and Instagram), so our website loads Meta's pixel. It tells
            Meta which of our pages you visit and when you finish a step, like signing up for the quiz emails or creating an account, and
            Meta may use a cookie to connect that to your Meta account. That lets us show our ads to people likely to find Readyline useful
            and count what the ads lead to. We don't send Meta your email address, your quiz answers or your study progress. We don't
            load the pixel for browsers that send a Global Privacy Control signal: turning that on is how you opt out of this targeted
            advertising. The app saves your sign-in and a copy of your study data in your browser's local storage so it works quickly and
            offline.
          </p>

          <h2>Why we use it</h2>
          <ul>
            <li>To run your account and sync your progress across devices.</li>
            <li>To schedule your reviews, pick questions, and estimate your pass chance. These run on your own answers.</li>
            <li>To send account emails: confirming your address and resetting your password.</li>
            <li>To send study emails only if you ask for them on the quiz: your answer review and study toolkit, then up to three short emails over about two weeks. Every one has an unsubscribe link.</li>
            <li>To answer agency requests and set up agencies.</li>
            <li>To fix problems and improve the questions and lessons, using answer data in aggregate.</li>
          </ul>

          <h2>Who can see it</h2>
          <p>
            <strong>If you join an agency</strong> with a join code, that agency's managers can see your email address and a summary of
            your progress: whether you're on track for your exam date, how much of the material you've covered, how many questions you've
            answered, your mock exam scores, your pass chance once it's shown, the exam result you report, the share of questions you got right in each exam section and topic over the last 30 days, and how many questions you answered each day. Managers can also set a target exam date that you'll see in the app. They can't see your
            individual answers. If you leave the agency, they stop seeing anything new.
          </p>
          <p>
            <strong>Service providers</strong> process data for us to run Readyline: Supabase (database and sign-in, hosted in the United
            States), Vercel (website hosting and analytics) and Resend (account and study emails). They may use it only to provide their service to us.
          </p>
          <p>
            We don't sell or rent your personal information. Apart from the Meta pixel described above, which you can turn off with Global
            Privacy Control, we don't share it for advertising. We'll disclose information if the law
            requires it.
          </p>

          <h2>How long we keep it</h2>
          <p>
            We keep your account and study data while your account exists. When you ask us to delete your account, we delete your account
            and study data within 30 days, apart from anything the law requires us to keep. Agency requests are kept until the request is
            handled and then for up to a year.
          </p>

          <h2>Your choices</h2>
          <ul>
            <li>See, correct or delete your data: email us from your account's address and we'll do it within 30 days.</li>
            <li>Leave an agency at any time from your account.</li>
            <li>Clear the copy in your browser by signing out and clearing site data.</li>
          </ul>

          <h2>Security</h2>
          <p>
            Data travels over encrypted connections. Each person's answers can be read only by that person; agency managers see summaries
            computed on our server. No system is perfectly secure, so use a password you don't use anywhere else.
          </p>

          <h2>Age</h2>
          <p>Readyline is meant for adults preparing for a licensing exam. It isn't directed to anyone under 18.</p>

          <h2>Changes</h2>
          <p>If we change this policy in a way that matters, we'll update the date above and tell you in the app or by email.</p>

          <h2>Contact</h2>
          <p>
            Questions or requests: <a href={`mailto:${CONTACT_EMAIL}`}>{CONTACT_EMAIL}</a>.
          </p>
        </div>
      </section>
    </Site>
  );
}
