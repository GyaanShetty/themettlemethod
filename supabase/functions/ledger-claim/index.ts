// The Ledger, free for the first hundred members.
// A signed-in member's page calls this once after sign-in: it takes a copy while copies remain
// and mails the link. With the cron secret it instead mails every claim not yet mailed.
import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import { createClient } from "jsr:@supabase/supabase-js@2";

const env = (k: string) => Deno.env.get(k) ?? "";
const SITE = "https://themettlemethod.vercel.app";
const CORS = {
  "Access-Control-Allow-Origin": SITE,
  "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-client-info",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { ...CORS, "Content-Type": "application/json" } });

function safeEqual(a: string, b: string): boolean {
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}
const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");

function letter(name: string | null, no: number, url: string) {
  const hello = name ? `${name.split(" ")[0]},` : "Initiate,";
  const n = String(no).padStart(3, "0");
  const text = `${hello}\n\nYou are one of the first hundred. The Ledger, the Notion edition of the order, is yours. Copy No. ${n} of 100.\n\n` +
    `Open this link, then press Duplicate at the top right to keep it in your own Notion:\n${url}\n\n` +
    `Inside: every lesson of the four pillars, the temple, the ranks, the Codex, the vows and the decision journal.\n\n` +
    `The site still gives one lesson a day: ${SITE}/library/today/\n\nThe Mettle Method. Obey the process.`;
  const html = `<div style="max-width:520px;margin:0 auto;padding:36px 20px;background:#0D0D0C;color:#EDEBE5;font:400 17px/1.6 Helvetica,Arial,sans-serif">` +
    `<p style="margin:0 0 6px;font:400 12px/1 Georgia,serif;letter-spacing:.2em;color:#94928B">THE METTLE METHOD · COPY No. ${n} OF 100</p>` +
    `<h1 style="margin:0 0 22px;font:400 34px/1.1 Georgia,serif;color:#EDEBE5">The Ledger is yours.</h1>` +
    `<p style="margin:0 0 16px">${esc(hello)}</p>` +
    `<p style="margin:0 0 16px">You are one of the first hundred. The Ledger, the Notion edition of the order, is yours to keep.</p>` +
    `<p style="margin:0 0 24px"><a href="${esc(url)}" style="display:inline-block;padding:13px 22px;border:1px solid #EDEBE5;color:#EDEBE5;text-decoration:none">Open The Ledger</a></p>` +
    `<p style="margin:0 0 16px;color:#94928B">Then press Duplicate at the top right to keep it in your own Notion. Inside: every lesson of the four pillars, the temple, the ranks, the Codex, the vows and the decision journal.</p>` +
    `<p style="margin:0 0 16px;color:#94928B">The site still gives one lesson a day: <a href="${SITE}/library/today/" style="color:#D86A5F">today's lesson</a>.</p>` +
    `<p style="margin:28px 0 0;font:400 13px/1 Georgia,serif;letter-spacing:.18em;color:#94928B">OBEY THE PROCESS</p></div>`;
  return { subject: "The Ledger is yours", text, html };
}

// Resend when a domain is set up; Brevo works with a single verified sender address.
async function send(to: string, m: { subject: string; text: string; html: string }): Promise<boolean> {
  const from = env("EMAIL_FROM");
  if (!from) return false;
  const brevo = env("BREVO_API_KEY"), resend = env("RESEND_API_KEY");
  if (!brevo && !resend) return false;
  const mm = from.match(/^\s*(.*?)\s*<(.+)>\s*$/);
  const sender = mm ? { name: mm[1] || "The Mettle Method", email: mm[2] } : { name: "The Mettle Method", email: from.trim() };
  for (let attempt = 0; attempt < 3; attempt++) {
    try {
      const r = brevo
        ? await fetch("https://api.brevo.com/v3/smtp/email", {
          method: "POST", signal: AbortSignal.timeout(15000),
          headers: { "api-key": brevo, "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify({ sender, to: [{ email: to }], subject: m.subject, htmlContent: m.html, textContent: m.text }),
        })
        : await fetch("https://api.resend.com/emails", {
          method: "POST", signal: AbortSignal.timeout(15000),
          headers: { Authorization: `Bearer ${resend}`, "Content-Type": "application/json" },
          body: JSON.stringify({ from, to, ...m }),
        });
      if (r.ok) return true;
      if (r.status < 500 && r.status !== 429) return false;
    } catch { /* retry */ }
    await new Promise((res) => setTimeout(res, 1000 * 2 ** attempt));
  }
  return false;
}

const admin = () => createClient(env("SUPABASE_URL"), env("SUPABASE_SERVICE_ROLE_KEY"), { auth: { persistSession: false } });

async function ledgerUrl(db: ReturnType<typeof admin>): Promise<string | null> {
  const { data } = await db.from("config").select("value").eq("key", "ledger_url").maybeSingle();
  const v = data?.value;
  return typeof v === "string" && /^https:\/\//.test(v) ? v : null;
}

async function mailOne(db: ReturnType<typeof admin>, userId: string, email: string | undefined, no: number, url: string) {
  if (!email) return false;
  const { data: p } = await db.from("profiles").select("display_name").eq("id", userId).maybeSingle();
  const ok = await send(email, letter(p?.display_name ?? null, no, url));
  if (ok) await db.from("ledger_claims").update({ emailed_at: new Date().toISOString() }).eq("user_id", userId).is("emailed_at", null);
  return ok;
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: CORS });
  if (req.method !== "POST") return json({ error: "method" }, 405);
  const db = admin();

  // sweep: mail every claim not yet mailed (run once the link or the mail provider is set)
  const secret = env("CRON_SECRET");
  if (secret && safeEqual(req.headers.get("x-cron-secret") ?? "", secret)) {
    const url = await ledgerUrl(db);
    if (!url) return json({ mailed: 0, reason: "no ledger link yet" });
    const { data: rows } = await db.from("ledger_claims").select("user_id,claim_no").is("emailed_at", null).limit(100);
    let mailed = 0;
    for (const r of rows ?? []) {
      const { data: u } = await db.auth.admin.getUserById(r.user_id);
      if (await mailOne(db, r.user_id, u?.user?.email, r.claim_no, url)) mailed++;
    }
    return json({ mailed, pending: (rows?.length ?? 0) - mailed });
  }

  // a signed-in member
  const token = (req.headers.get("authorization") ?? "").replace(/^Bearer\s+/i, "");
  const { data: who, error } = await db.auth.getUser(token);
  if (error || !who?.user) return json({ error: "sign in first" }, 401);
  const user = who.user;

  const { data: no, error: e2 } = await db.rpc("claim_ledger_for", { p_user: user.id });
  if (e2) return json({ error: "try again" }, 500);
  if (no == null) return json({ claimed: false });

  const url = await ledgerUrl(db);
  const { data: row } = await db.from("ledger_claims").select("emailed_at").eq("user_id", user.id).maybeSingle();
  let emailed = !!row?.emailed_at;
  if (!emailed && url) emailed = await mailOne(db, user.id, user.email, no as number, url);
  return json({ claimed: true, no, url, emailed });
});
