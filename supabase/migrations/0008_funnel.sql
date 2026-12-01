-- Marketing funnel: email leads from the free quiz, the follow-up email queue, and referrals.

-- Leads: anyone may add one (with consent); nobody can read them through the API.
-- The lead-mail edge function (service role) sends the follow-up emails and handles unsubscribes.
create table public.leads (
  id               bigint generated always as identity primary key,
  email            text not null check (length(email) between 3 and 254 and email like '%@%'),
  consent          boolean not null check (consent),
  score            smallint check (score between 0 and 50),
  total            smallint check (total between 1 and 50),
  weak             text[] not null default '{}' check (cardinality(weak) <= 10),
  source           jsonb not null default '{}' check (pg_column_size(source) <= 2000),
  ref              text check (ref ~ '^[a-f0-9]{8}$'),
  token            uuid not null default gen_random_uuid(),
  step             smallint not null default 0,
  next_at          timestamptz not null default now(),
  last_error       text,
  unsubscribed_at  timestamptz,
  created_at       timestamptz not null default now()
);
create unique index leads_email_key on public.leads (lower(email));
create index leads_due on public.leads (next_at) where unsubscribed_at is null and step < 4;

alter table public.leads enable row level security;
create policy "anyone can sign up with consent" on public.leads
  for insert to anon, authenticated with check (consent);
revoke all on public.leads from anon, authenticated;
grant insert (email, consent, score, total, weak, source, ref) on public.leads to anon, authenticated;

-- Referrals: a new account records the code of the person who invited it (once).
-- A referral code is the first 8 hex characters of the referrer's user id.
create table public.referrals (
  referred    uuid primary key default auth.uid() references auth.users (id) on delete cascade,
  code        text not null check (code ~ '^[a-f0-9]{8}$'),
  created_at  timestamptz not null default now()
);
alter table public.referrals enable row level security;
create policy "record who invited me" on public.referrals
  for insert to authenticated
  with check (referred = auth.uid() and code <> substr(replace(auth.uid()::text, '-', ''), 1, 8));
revoke all on public.referrals from anon, authenticated;
grant insert (code) on public.referrals to authenticated;

-- How many people signed up with my link. Counts only; never who.
create function public.my_referral_count() returns integer
language sql stable security definer set search_path = public as $$
  select count(*)::integer from public.referrals
  where code = substr(replace(auth.uid()::text, '-', ''), 1, 8);
$$;
revoke all on function public.my_referral_count() from public, anon;
grant execute on function public.my_referral_count() to authenticated;
