import type { ReactNode } from "react";
import AuthHashRedirect from "./AuthHashRedirect";
import SiteNav from "./SiteNav";

/** One list of destinations, used by the header, the phone menu and the footer, so they never disagree. */
export const NAV = [
  { href: "/quiz", label: "Free quiz" },
  { href: "/nj-life-exam", label: "The exam" },
  { href: "/for-agencies", label: "For agencies" },
];

export function SiteHeader() {
  return (
    <header className="ws-head">
      <div className="ws-wrap">
        <a href="/" className="ws-logo" aria-label="Readyline home">
          <img src="/brand/readyline-logo.svg" alt="Readyline" width={100} height={26} />
        </a>
        <SiteNav links={NAV} />
      </div>
    </header>
  );
}

export function SiteFooter() {
  return (
    <footer className="ws-foot">
      <div className="ws-wrap">
        <p>
          Readyline is independent study software. It isn't affiliated with PSI or the New Jersey Department of Banking and
          Insurance.
        </p>
        <nav aria-label="Footer">
          {NAV.map((l) => (
            <a key={l.href} href={l.href}>
              {l.label}
            </a>
          ))}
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
      <main id="main">{children}</main>
      <SiteFooter />
    </div>
  );
}
