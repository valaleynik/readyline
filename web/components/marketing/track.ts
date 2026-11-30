/** Funnel events for Vercel Web Analytics. Anonymous and cookieless; failures are ignored. */
import { track as vercelTrack } from "@vercel/analytics";

export type FunnelEvent = "signup_started" | "account_created" | "lesson_finished" | "session_finished" | "agency_request_sent";

export function track(event: FunnelEvent, props?: Record<string, string | number>) {
  try {
    vercelTrack(event, props);
  } catch {
    /* analytics must never break the app */
  }
}
