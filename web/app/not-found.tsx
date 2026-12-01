import type { Metadata } from "next";
import { Site } from "../components/marketing/Chrome";

export const metadata: Metadata = { title: "Page not found", robots: { index: false, follow: true } };

export default function NotFound() {
  return (
    <Site>
      <section className="ws-page-head ws-404">
        <div className="ws-wrap">
          <h1>That page isn't here.</h1>
          <p className="ws-lede">The link may be old or mistyped. Here's where most people are headed:</p>
          <div className="ws-ctas">
            <a href="/quiz" className="ws-btn ws-btn--go">
              Take the free quiz
            </a>
          </div>
          <p className="ws-fine">
            Or go to the <a className="ws-link" href="/">home page</a>, <a className="ws-link" href="/app">sign in</a>, or see{" "}
            <a className="ws-link" href="/nj-life-exam">what's on the exam</a>.
          </p>
        </div>
      </section>
    </Site>
  );
}
