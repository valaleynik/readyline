import type { ReactNode } from "react";
import AuthHashRedirect from "./AuthHashRedirect";

export function SiteHeader() {
  return (
    <header className="ws-head">
      <div className="ws-wrap">
        <a href="/" className="ws-logo" aria-label="Readyline home">
          <img src="/brand/readyline-logo.svg" alt="Readyline" width={100} height={26} />
        </a>
        <nav className="ws-nav" aria-label="Main">
          <a href="/quiz" className="ws-hide-sm">Free quiz</a>
          <a href="/nj-life-exam" className="ws-hide-sm">The exam</a>
          <a href="/for-agencies" className="ws-hide-sm">For agencies</a>
          <a href="/app" className="ws-signin">Sign in</a>
          <a href="/app?signup" className="ws-btn ws-btn--go ws-btn--sm">Start free</a>
        </nav>
      </div>
    </header>
  );
}

export function SiteFooter() {
  return (
    <footer className="ws-foot">
      <div className="ws-wrap">
        <p>
          Readyline is independent study software. It isn't affiliated with PSI or the New Jersey Department of
          Banking and Insurance.
        </p>
        <nav aria-label="Footer">
          <a href="/nj-life-exam">The NJ Life exam</a>
          <a href="/for-agencies">For agencies</a>
          <a href="/app">Sign in</a>
          <a href="/privacy">Privacy</a>
          <a href="/terms">Terms</a>
        </nav>
      </div>
    </footer>
  );
}

export function Site({ children }: { children: ReactNode }) {
  return (
    <div className="ws">
      <AuthHashRedirect />
      <SiteHeader />
      <main>{children}</main>
      <SiteFooter />
    </div>
  );
}
