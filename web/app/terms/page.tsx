import type { Metadata } from "next";
import { Site } from "../../components/marketing/Chrome";
import { PageHero } from "../../components/marketing/Poster";
import { CONTACT_EMAIL, LEGAL_UPDATED } from "../../lib/site";

export const metadata: Metadata = {
  title: "Terms of use",
  description: "The rules for using Readyline during the free beta.",
  alternates: { canonical: "/terms" },
};

export default function Terms() {
  return (
    <Site>
      <PageHero
        micro={["Terms of use", `Last updated ${LEGAL_UPDATED}`]}
        lines={["Terms", "of use."]}
        lede="By creating an account or using Readyline, you agree to these terms."
      />
      <section className="hx-sec">
        <div className="hx-wrap hx-legal ws-legal">
          <h2>What Readyline is</h2>
          <p>
            Readyline is study software for the New Jersey Life Producer exam. It is independent and isn't affiliated with, endorsed by or
            approved by PSI, the New Jersey Department of Banking and Insurance, or any insurer.
          </p>
          <p>
            Readyline is exam prep only. It is not a prelicensing education course and doesn&rsquo;t replace the prelicensing course New
            Jersey requires before you can take the exam. Completing Readyline doesn&rsquo;t count toward that requirement.
          </p>

          <h2>The beta</h2>
          <p>
            Readyline is free during the beta. Features may change, and things may occasionally break. We'll tell you before any paid plan
            starts, and you won't be charged without choosing a plan.
          </p>

          <h2>No guarantee of passing</h2>
          <p>
            Your pass chance and mock exam scores are estimates from your own answers, not promises. Exam content and rules can change.
            Check PSI's candidate bulletin for the official exam details before you book.
          </p>

          <h2>Study material, not legal advice</h2>
          <p>
            Lessons and questions are written from New Jersey and federal law, regulations and official insurance guides, and we work to
            keep them accurate. They're for exam preparation only. They aren't legal, tax or insurance advice, and laws change. If you find
            an error, tell us and we'll fix it.
          </p>

          <h2>Your account</h2>
          <ul>
            <li>You must be 18 or older and give a real email address.</li>
            <li>Keep your password private. You're responsible for what happens under your account.</li>
            <li>One person per account. Don't share accounts.</li>
          </ul>

          <h2>Agencies</h2>
          <p>
            An agency that gets a join code agrees to share it only with people it is licensing or employing, and to use the dashboard
            only to support their studying. When you join an agency, you agree that its managers can see the progress summary described in
            our <a href="/privacy">privacy policy</a>. You can leave at any time.
          </p>

          <h2>Fair use</h2>
          <p>Don't:</p>
          <ul>
            <li>copy, scrape, publish or resell the questions, lessons or explanations;</li>
            <li>use bots or automated tools to access the service;</li>
            <li>try to break, overload or get around the security of the service;</li>
            <li>use Readyline to break the law or the rules of your licensing exam.</li>
          </ul>

          <h2>Ownership</h2>
          <p>
            The lessons, questions, explanations, software and design belong to Readyline. Laws and regulations quoted in them belong to
            everyone. Your study data is yours; you let us use it to run the service as our privacy policy describes.
          </p>

          <h2>Ending your account</h2>
          <p>
            You can stop using Readyline at any time and ask us to delete your account. We may suspend accounts that break these terms.
          </p>

          <h2>Disclaimers and limits</h2>
          <p>
            Readyline is provided "as is" and "as available," without warranties of any kind, to the extent the law allows. To the extent
            the law allows, we aren't liable for indirect or consequential losses, such as exam fees or lost income, and our total
            liability for any claim is limited to the amount you paid us in the 12 months before it, which during the free beta is $0.
          </p>

          <h2>Changes</h2>
          <p>
            If we change these terms in a way that matters, we'll update the date above and tell you in the app or by email. Using
            Readyline after that means you accept the new terms.
          </p>

          <h2>Law</h2>
          <p>These terms are governed by the laws of the State of New Jersey.</p>

          <h2>Contact</h2>
          <p>
            <a href={`mailto:${CONTACT_EMAIL}`}>{CONTACT_EMAIL}</a>
          </p>
        </div>
      </section>
    </Site>
  );
}
