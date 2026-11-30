-- Agency access requests from the public website. Anyone may submit one; nobody can read them
-- through the API (Val reads them in the Supabase dashboard or with the service role).

create table public.agency_requests (
  id          bigint generated always as identity primary key,
  name        text not null check (length(name) between 1 and 120),
  email       text not null check (length(email) between 3 and 254 and email like '%@%'),
  agency      text not null check (length(agency) between 1 and 160),
  agents      integer check (agents between 1 and 100000),
  message     text check (length(message) <= 2000),
  created_at  timestamptz not null default now()
);

alter table public.agency_requests enable row level security;

create policy "anyone can request agency access" on public.agency_requests
  for insert to anon, authenticated with check (true);

revoke all on public.agency_requests from anon, authenticated;
grant insert (name, email, agency, agents, message) on public.agency_requests to anon, authenticated;
