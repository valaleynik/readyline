"use client";
import { usePathname } from "next/navigation";
import { useEffect, useRef } from "react";

/**
 * Header navigation. Wide screens show the links inline; phones get a standard menu button.
 * The current page is marked, so visitors always know where they are.
 */
export default function SiteNav({ links }: { links: { href: string; label: string }[] }) {
  const path = usePathname();
  const menu = useRef<HTMLDetailsElement>(null);
  useEffect(() => {
    if (menu.current) menu.current.open = false;
  }, [path]);
  // Close the phone menu on a tap outside it or on Escape, like any standard menu.
  useEffect(() => {
    const close = (e: Event) => {
      const d = menu.current;
      if (!d?.open) return;
      if (e instanceof KeyboardEvent ? e.key === "Escape" : !d.contains(e.target as Node)) d.open = false;
    };
    document.addEventListener("click", close);
    document.addEventListener("keydown", close);
    return () => {
      document.removeEventListener("click", close);
      document.removeEventListener("keydown", close);
    };
  }, []);
  const current = (href: string) => (path === href ? ("page" as const) : undefined);

  return (
    <nav className="ws-nav" aria-label="Main">
      {links.map((l) => (
        <a key={l.href} href={l.href} className="ws-nav__link" aria-current={current(l.href)}>
          {l.label}
        </a>
      ))}
      <a href="/app" className="ws-nav__link ws-signin">
        Sign in
      </a>
      <a href="/app?signup" className="ws-btn ws-btn--go ws-btn--sm">
        Start free
      </a>
      <details className="ws-menu" ref={menu}>
        <summary aria-label="Menu">
          <svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true">
            <path d="M3 6h16M3 11h16M3 16h16" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
          </svg>
        </summary>
        <div className="ws-menu__panel">
          {links.map((l) => (
            <a key={l.href} href={l.href} aria-current={current(l.href)}>
              {l.label}
            </a>
          ))}
          <a href="/app">Sign in</a>
        </div>
      </details>
    </nav>
  );
}
