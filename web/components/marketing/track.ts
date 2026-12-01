/** Funnel events: Vercel Web Analytics (anonymous, cookieless) plus the Meta pixel when it is switched on. Failures are ignored. */
import { track as vercelTrack } from "@vercel/analytics";
import { sourceLabel } from "./attribution";

export type FunnelEvent =
  | "quiz_started"
  | "quiz_finished"
  | "lead_captured"
  | "signup_started"
  | "account_created"
  | "referral_link_copied"
  | "lesson_finished"
  | "session_finished"
  | "agency_request_sent";

/** Meta's standard event names for the steps an ad campaign optimizes toward. */
const META: Partial<Record<FunnelEvent, string>> = { lead_captured: "Lead", account_created: "CompleteRegistration" };

type Fbq = (cmd: string, name: string, params?: Record<string, unknown>) => void;

export function track(event: FunnelEvent, props?: Record<string, string | number>) {
  try {
    vercelTrack(event, { source: sourceLabel(), ...props });
  } catch {
    /* analytics must never break the app */
  }
  try {
    const fbq = (globalThis as { fbq?: Fbq }).fbq;
    const name = META[event];
    if (fbq) {
      if (name) fbq("track", name);
      else fbq("trackCustom", event);
    }
  } catch {
    /* ignore */
  }
}
