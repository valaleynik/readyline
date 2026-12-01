"use client";
import { useEffect } from "react";
import { captureSource } from "./attribution";

/**
 * Runs on every page: records where the visitor came from, and loads the Meta pixel only when
 * NEXT_PUBLIC_META_PIXEL_ID is set (ads running) and the browser hasn't sent a Global Privacy Control signal.
 */
/** Meta pixel "Readyline" (ad account 2579714372389710). Not a secret; the env var overrides it. Production builds only. */
const PIXEL_ID = process.env.NEXT_PUBLIC_META_PIXEL_ID || (process.env.NODE_ENV === "production" ? "2282651322317733" : undefined);

export default function SiteScripts() {
  useEffect(() => {
    try {
      captureSource();
    } catch {
      /* best effort */
    }
    const gpc = (navigator as Navigator & { globalPrivacyControl?: boolean }).globalPrivacyControl === true;
    if (!PIXEL_ID || !/^\d{6,20}$/.test(PIXEL_ID) || gpc) return;
    const w = window as unknown as { fbq?: unknown; _fbq?: unknown };
    if (w.fbq) return;
    type Q = { (...a: unknown[]): void; callMethod?: (...a: unknown[]) => void; queue: unknown[]; push?: unknown; loaded?: boolean; version?: string };
    const n = function (...a: unknown[]) {
      if (n.callMethod) n.callMethod(...a);
      else n.queue.push(a);
    } as Q;
    n.queue = [];
    n.push = n;
    n.loaded = true;
    n.version = "2.0";
    w.fbq = n;
    w._fbq = n;
    const s = document.createElement("script");
    s.async = true;
    s.src = "https://connect.facebook.net/en_US/fbevents.js";
    document.head.appendChild(s);
    n("init", PIXEL_ID);
    n("track", "PageView");
  }, []);
  return null;
}
