/**
 * First-touch attribution: where a visitor came from (UTM tags, referrer site, referral code).
 * Kept in this browser only (localStorage), sent with a quiz signup and attached to analytics events.
 */
export interface Source {
  utm_source?: string;
  utm_medium?: string;
  utm_campaign?: string;
  utm_content?: string;
  referrer?: string;
  landing?: string;
  at?: number;
}

const KEY = "readyline.source.v1";
const REF_KEY = "readyline.ref.v1";
const UTM = ["utm_source", "utm_medium", "utm_campaign", "utm_content"] as const;

const clip = (s: string | null | undefined, n = 80) => (s ? s.slice(0, n) : undefined);
/** Referral codes are the first 8 hex characters of the referrer's account id. */
export const isRefCode = (s: string | null | undefined): s is string => !!s && /^[a-f0-9]{8}$/.test(s);

function read<T>(k: string): T | null {
  try {
    const v = globalThis.localStorage?.getItem(k);
    return v ? (JSON.parse(v) as T) : null;
  } catch {
    return null;
  }
}
function write(k: string, v: unknown) {
  try {
    globalThis.localStorage?.setItem(k, JSON.stringify(v));
  } catch {
    /* storage blocked: attribution is best effort */
  }
}

/** Call once per page load. Keeps the first source seen; a new UTM-tagged visit replaces it. */
export function captureSource(loc: Location = window.location, ref: string = document.referrer) {
  const q = new URLSearchParams(loc.search);
  const tagged = UTM.some((k) => q.get(k));
  const code = q.get("ref")?.toLowerCase();
  if (isRefCode(code)) write(REF_KEY, code);
  if (!tagged && read<Source>(KEY)) return;
  let external: string | undefined;
  try {
    external = ref && new URL(ref).host !== loc.host ? new URL(ref).host : undefined;
  } catch {
    external = undefined;
  }
  const s: Source = { landing: clip(loc.pathname), at: Date.now() };
  for (const k of UTM) {
    const v = clip(q.get(k));
    if (v) s[k] = v;
  }
  if (external) s.referrer = clip(external);
  write(KEY, s);
}

export const getSource = (): Source => read<Source>(KEY) ?? {};
export const getRef = (): string | null => {
  const r = read<string>(REF_KEY);
  return isRefCode(r) ? r : null;
};
export const clearRef = () => {
  try {
    globalThis.localStorage?.removeItem(REF_KEY);
  } catch {
    /* ignore */
  }
};

/** Short label for analytics: "facebook / paid", "reddit.com", "direct". */
export function sourceLabel(s: Source = getSource()): string {
  if (s.utm_source) return [s.utm_source, s.utm_medium].filter(Boolean).join(" / ");
  if (s.referrer) return s.referrer;
  return "direct";
}
