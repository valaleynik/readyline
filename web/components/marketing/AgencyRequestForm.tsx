"use client";
import { useState, type FormEvent } from "react";
import { supabase } from "../../lib/sync";
import { track } from "./track";

type Status = { kind: "idle" } | { kind: "sending" } | { kind: "sent" } | { kind: "error"; message: string };

export default function AgencyRequestForm() {
  const [status, setStatus] = useState<Status>({ kind: "idle" });

  async function submit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const f = new FormData(e.currentTarget);
    const agents = Number(f.get("agents"));
    const row = {
      name: String(f.get("name") ?? "").trim(),
      email: String(f.get("email") ?? "").trim(),
      agency: String(f.get("agency") ?? "").trim(),
      agents: Number.isFinite(agents) && agents > 0 ? Math.round(agents) : null,
      message: String(f.get("message") ?? "").trim() || null,
    };
    const db = supabase();
    if (!db) {
      setStatus({ kind: "error", message: "This preview build can't send requests. Use the live site at www.readylineprep.com." });
      return;
    }
    setStatus({ kind: "sending" });
    const { error } = await db.from("agency_requests").insert(row);
    if (error) setStatus({ kind: "error", message: "Your request didn't go through. Check the fields and send it again." });
    else {
      track("agency_request_sent");
      setStatus({ kind: "sent" });
    }
  }

  if (status.kind === "sent") {
    return (
      <p className="ws-form-note ws-form-note--ok" role="status">
        Request received. We'll email you within two business days to set up your agency and its join code.
      </p>
    );
  }

  return (
    <form className="ws-form" onSubmit={submit}>
      <div className="ws-row">
        <label>
          Your name
          <input name="name" required maxLength={120} autoComplete="name" />
        </label>
        <label>
          Work email
          <input name="email" type="email" required maxLength={254} autoComplete="email" />
        </label>
      </div>
      <div className="ws-row">
        <label>
          Agency
          <input name="agency" required maxLength={160} autoComplete="organization" />
        </label>
        <label>
          <span>Agents to license <span className="ws-opt">(about)</span></span>
          <input name="agents" type="number" min={1} max={100000} inputMode="numeric" />
        </label>
      </div>
      <label>
        <span>Anything we should know <span className="ws-opt">(optional)</span></span>
        <textarea name="message" maxLength={2000} />
      </label>
      {status.kind === "error" ? <p className="ws-form-note ws-form-note--err" role="alert">{status.message}</p> : null}
      <div>
        <button type="submit" className="ws-btn ws-btn--go" disabled={status.kind === "sending"}>
          {status.kind === "sending" ? "Sending request..." : "Request agency access"}
        </button>
      </div>
    </form>
  );
}
