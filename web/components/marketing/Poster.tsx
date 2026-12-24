/**
 * Shared pieces of the poster-scale site design: the kinetic headline, the page hero,
 * the two-column section with a sticky heading, and the solid ink closing band.
 */
import type { ReactNode } from "react";

/** A very large headline whose lines slide up one after another on load. */
export function PosterTitle({ lines, id, as: Tag = "h1", size = "page" }: { lines: string[]; id?: string; as?: "h1" | "h2"; size?: "home" | "page" | "mid" }) {
  return (
    <Tag id={id} className={`hx-title hx-title--${size}`}>
      {lines.map((l) => (
        <span className="hx-line" key={l}>
          <span>{l}</span>
        </span>
      ))}
    </Tag>
  );
}

export function PageHero({
  micro,
  lines,
  lede,
  children,
  aside,
}: {
  micro: [string, string];
  lines: string[];
  lede?: ReactNode;
  children?: ReactNode;
  aside?: ReactNode;
}) {
  return (
    <section className="hx-hero hx-hero--page" aria-labelledby="page-title">
      <div className="hx-hero__grid">
        <p className="hx-micro hx-micro--a">{micro[0]}</p>
        <p className="hx-micro hx-micro--b">{micro[1]}</p>
        <PosterTitle lines={lines} id="page-title" />
        {(lede || children) && (
          <div className={`hx-hero__copy${aside ? "" : " hx-hero__copy--wide"}`}>
            {lede && <p className="hx-lede">{lede}</p>}
            {children}
          </div>
        )}
        {aside && <div className="hx-hero__aside">{aside}</div>}
      </div>
    </section>
  );
}

/** Heading on the left that stays in view while the content on the right scrolls. */
export function SplitSection({ id, title, children, tint = false, intro }: { id: string; title: string; children: ReactNode; tint?: boolean; intro?: ReactNode }) {
  return (
    <section className={`hx-sec${tint ? " hx-sec--sheet" : ""}`} aria-labelledby={id}>
      <div className="hx-wrap hx-split">
        <div className="hx-split__head">
          <h2 id={id} className="hx-h2" data-reveal>
            {title}
          </h2>
          {intro && <div className="hx-split__intro" data-reveal>{intro}</div>}
        </div>
        <div className="hx-split__body" data-reveal>
          {children}
        </div>
      </div>
    </section>
  );
}

export function CloseBand({ title, text, href, label, extra }: { title: string; text: string; href: string; label: string; extra?: ReactNode }) {
  return (
    <section className="hx-close" aria-labelledby="close-title">
      <div className="hx-wrap">
        <h2 id="close-title" className="hx-close__title" data-reveal>
          {title}
        </h2>
        <div className="hx-close__row" data-reveal>
          <div>
            <p>{text}</p>
            {extra}
          </div>
          <a href={href} className="ws-btn ws-btn--go hx-cta__btn" data-magnetic>
            {label}
          </a>
        </div>
      </div>
    </section>
  );
}
