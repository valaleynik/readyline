import type { Metadata } from "next";
import { Site } from "../components/marketing/Chrome";
import { PageHero } from "../components/marketing/Poster";

export const metadata: Metadata = { title: "Page not found", robots: { index: false, follow: true } };

export default function NotFound() {
  return (
    <Site>
      <PageHero
        micro={["Error 404", "Page not found"]}
        lines={["Wrong", "bubble."]}
        lede="That page isn't here. The link may be old or mistyped. Here's where most people are headed:"
      >
        <div className="hx-cta">
          <a href="/quiz" className="ws-btn ws-btn--go hx-cta__btn" data-magnetic>
            Take the free quiz
          </a>
        </div>
        <p className="ws-fine">
          Or go to the <a className="ws-link" href="/">home page</a>, <a className="ws-link" href="/app">sign in</a>, or see{" "}
          <a className="ws-link" href="/nj-life-exam">what's on the exam</a>.
        </p>
      </PageHero>
    </Site>
  );
}
