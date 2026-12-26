/**
 * lead-mail: the quiz follow-up emails.
 *   POST with header x-cron-secret: sends every follow-up email that is due (run every 15 minutes by pg_cron).
 *   POST ?u=<token>: unsubscribes (called by www.readylineprep.com/unsubscribe and by Gmail/Yahoo one-click unsubscribe).
 * Secrets: RESEND_API_KEY, MAILING_ADDRESS (required by CAN-SPAM; nothing is sent without it), MAIL_FROM (optional).
 * The cron secret lives in Supabase Vault (lead_mail_cron) and is read through public.lead_mail_cron_secret(), service role only.
 */
import { DELAY_DAYS, compose, render, type Lead } from "./emails";
declare const Deno: { env: { get(k: string): string | undefined }; serve(h: (r: Request) => Response | Promise<Response>): void };

const SUPABASE_URL = Deno.env.get("SUPABASE_URL")!;
const SERVICE = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
const RESEND = Deno.env.get("RESEND_API_KEY");
const ADDRESS = Deno.env.get("MAILING_ADDRESS");
const FROM = Deno.env.get("MAIL_FROM") ?? "Readyline <hello@readylineprep.com>";
const SITE = "https://www.readylineprep.com";
const SELF = `${SUPABASE_URL}/functions/v1/lead-mail`;

async function rest(path: string, init: RequestInit = {}) {
  const r = await fetch(`${SUPABASE_URL}/rest/v1/${path}`, {
    ...init,
    headers: { apikey: SERVICE, Authorization: `Bearer ${SERVICE}`, "Content-Type": "application/json", Prefer: "return=representation", ...(init.headers ?? {}) },
  });
  if (!r.ok) throw new Error(`${path}: ${r.status} ${await r.text()}`);
  return r.status === 204 ? null : await r.json();
}

async function sendDue(): Promise<{ sent: number; failed: number }> {
  if (!RESEND || !ADDRESS) throw new Error("RESEND_API_KEY and MAILING_ADDRESS must be set before follow-up emails can go out");
  const now = new Date().toISOString();
  const due: Lead[] = await rest(
    `leads?select=id,email,score,total,weak,token,step,quiz,answers&unsubscribed_at=is.null&step=lt.${DELAY_DAYS.length}&next_at=lte.${now}&order=next_at&limit=50`,
  );
  let sent = 0;
  let failed = 0;
  for (const lead of due) {
    const unsub = `${SITE}/unsubscribe?u=${lead.token}`;
    const oneClick = `${SELF}?u=${lead.token}`;
    const { html, text } = render(compose(lead, lead.step), unsub, ADDRESS);
    const res = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { Authorization: `Bearer ${RESEND}`, "Content-Type": "application/json", "Idempotency-Key": `lead-${lead.id}-step-${lead.step}` },
      body: JSON.stringify({
        from: FROM,
        to: [lead.email],
        subject: compose(lead, lead.step).subject,
        html,
        text,
        headers: { "List-Unsubscribe": `<${oneClick}>`, "List-Unsubscribe-Post": "List-Unsubscribe=One-Click" },
      }),
    });
    if (res.ok) {
      const nextStep = lead.step + 1;
      const days = DELAY_DAYS[nextStep] ?? 0;
      await rest(`leads?id=eq.${lead.id}`, {
        method: "PATCH",
        body: JSON.stringify({ step: nextStep, next_at: new Date(Date.now() + days * 864e5).toISOString(), last_error: null }),
      });
      sent++;
    } else {
      const err = `${res.status} ${(await res.text()).slice(0, 300)}`;
      await rest(`leads?id=eq.${lead.id}`, {
        method: "PATCH",
        body: JSON.stringify({ last_error: err, next_at: new Date(Date.now() + 36e5).toISOString() }),
      });
      failed++;
    }
  }
  // Fresh answer reviews for people who took the quiz again (see retake_quiz).
  const retakes: Lead[] = await rest(
    `leads?select=id,email,score,total,weak,token,step,quiz,answers,review_requested_at&unsubscribed_at=is.null&review_requested_at=not.is.null&limit=50`,
  );
  for (const lead of retakes) {
    const e = compose(lead, 0, true);
    const { html, text } = render(e, `${SITE}/unsubscribe?u=${lead.token}`, ADDRESS);
    const res = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { Authorization: `Bearer ${RESEND}`, "Content-Type": "application/json", "Idempotency-Key": `lead-${lead.id}-retake-${lead.review_requested_at}` },
      body: JSON.stringify({
        from: FROM,
        to: [lead.email],
        subject: e.subject,
        html,
        text,
        headers: { "List-Unsubscribe": `<${SELF}?u=${lead.token}>`, "List-Unsubscribe-Post": "List-Unsubscribe=One-Click" },
      }),
    });
    if (res.ok) {
      await rest(`leads?id=eq.${lead.id}`, { method: "PATCH", body: JSON.stringify({ review_requested_at: null, review_sent_at: new Date().toISOString(), last_error: null }) });
      sent++;
    } else {
      await rest(`leads?id=eq.${lead.id}`, { method: "PATCH", body: JSON.stringify({ last_error: `retake ${res.status} ${(await res.text()).slice(0, 300)}` }) });
      failed++;
    }
  }
  return { sent, failed };
}

let secret: string | null = null;
async function cronSecret(): Promise<string | null> {
  if (secret) return secret;
  const r = await fetch(`${SUPABASE_URL}/rest/v1/rpc/lead_mail_cron_secret`, {
    method: "POST",
    headers: { apikey: SERVICE, Authorization: `Bearer ${SERVICE}`, "Content-Type": "application/json" },
    body: "{}",
  });
  if (!r.ok) return null;
  secret = (await r.json()) as string;
  return secret;
}

const CORS = { "Access-Control-Allow-Origin": SITE, "Access-Control-Allow-Methods": "POST, OPTIONS", "Access-Control-Allow-Headers": "content-type" };

Deno.serve(async (req) => {
  try {
    const url = new URL(req.url);
    const token = url.searchParams.get("u");
    if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
    if (token) {
      // POST only: the website's unsubscribe page and Gmail/Yahoo one-click unsubscribe. Link scanners use GET.
      if (req.method !== "POST" || !/^[0-9a-f-]{36}$/i.test(token)) return Response.json({ ok: false }, { status: 400, headers: CORS });
      await rest(`leads?token=eq.${token}&unsubscribed_at=is.null`, {
        method: "PATCH",
        body: JSON.stringify({ unsubscribed_at: new Date().toISOString() }),
      });
      return Response.json({ ok: true }, { headers: CORS });
    }
    const given = req.headers.get("x-cron-secret");
    if (req.method !== "POST" || !given || given !== (await cronSecret())) {
      return new Response("Not found", { status: 404 });
    }
    return Response.json(await sendDue());
  } catch (e) {
    return Response.json({ error: String(e instanceof Error ? e.message : e) }, { status: 500 });
  }
});
