"use client";
import { PosterTitle } from "./Poster";
import { useState } from "react";

/** Confirms before unsubscribing, so inbox link scanners that open every link can't unsubscribe anyone. */
type State = "ask" | "sending" | "done" | "error";

export default function Unsubscribe() {
  const [state, setState] = useState<State>("ask");
  async function go() {
    const token = new URLSearchParams(window.location.search).get("u") ?? "";
    const base = process.env.NEXT_PUBLIC_SUPABASE_URL;
    if (!base || !/^[0-9a-f-]{36}$/i.test(token)) return setState("error");
    setState("sending");
    try {
      const r = await fetch(`${base}/functions/v1/lead-mail?u=${encodeURIComponent(token)}`, { method: "POST" });
      setState(r.ok ? "done" : "error");
    } catch {
      setState("error");
    }
  }
  if (state === "done")
    return (
      <section className="ws-quiz">
        <PosterTitle size="mid" lines={["Done.", "You're out."]} />
        <p className="hx-lede">You won&apos;t get more study emails from Readyline.</p>
      </section>
    );
  return (
    <section className="ws-quiz">
      <p className="hx-micro">Email preferences</p>
      <PosterTitle size="mid" lines={["Stop the", "study emails?"]} />
      {state === "error" ? (
        <p className="ws-form-note ws-form-note--err" role="alert">
          That link didn't work. Email support@readylineprep.com with the subject "unsubscribe" and we&apos;ll remove you by hand.
        </p>
      ) : null}
      <div className="ws-ctas">
        <button type="button" className="ws-btn ws-btn--go hx-cta__btn" disabled={state === "sending"} onClick={go}>
          {state === "sending" ? "Unsubscribing..." : "Unsubscribe"}
        </button>
      </div>
    </section>
  );
}
