"use client";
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
  if (state === "done") return <h1 className="ws-quiz">You're unsubscribed. You won't get more study emails from Readyline.</h1>;
  return (
    <section className="ws-quiz">
      <h1>Stop getting Readyline study emails?</h1>
      {state === "error" ? (
        <p className="ws-form-note ws-form-note--err" role="alert">
          That link didn't work. Email support@readylineprep.com with the subject "unsubscribe" and we&apos;ll remove you by hand.
        </p>
      ) : null}
      <div className="ws-ctas">
        <button type="button" className="ws-btn ws-btn--go" disabled={state === "sending"} onClick={go}>
          {state === "sending" ? "Unsubscribing..." : "Unsubscribe"}
        </button>
      </div>
    </section>
  );
}
