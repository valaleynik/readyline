import type { ReactNode } from "react";
import AuthHashRedirect from "./AuthHashRedirect";
import Motion from "./Motion";
import SiteNav from "./SiteNav";

/** One list of destinations, used by the header, the phone menu and the footer, so they never disagree. */
export const NAV = [
  { href: "/quiz", label: "Free quiz" },
  { href: "/nj-life-exam", label: "The exam" },
  { href: "/for-agencies", label: "For agencies" },
];

/** The site wordmark: three scanner timing marks and the name, set in the headline face. */
export function Wordmark() {
  return (
    <>
      <span className="ws-logo__marks" aria-hidden="true">
        <i />
        <i />
        <i />
      </span>
      <span className="ws-logo__word">
        ready<b>line</b>
      </span>
    </>
  );
}

/** focus: logo only, for pages built around one task (the quiz) */
export function SiteHeader({ focus = false }: { focus?: boolean }) {
  return (
    <header className="ws-head">
      <div className="ws-wrap">
        <a href="/" className="ws-logo" aria-label="Readyline home">
          <Wordmark />
        </a>
        {!focus && <SiteNav links={NAV} />}
      </div>
    </header>
  );
}

export function SiteFooter() {
  return (
    <footer className="ws-foot">
      <div className="ws-wrap">
        <p>
          Readyline is independent exam prep. It doesn't replace the prelicensing course New Jersey requires, and it isn't
          affiliated with PSI or the New Jersey Department of Banking and Insurance.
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

export function Site({ children, focus = false }: { children: ReactNode; focus?: boolean }) {
  return (
    <div className="ws">
      <AuthHashRedirect />
      <Motion />
      <SiteHeader focus={focus} />
      <main id="main" className="hx">
        {children}
      </main>
      <SiteFooter />
    </div>
  );
}
