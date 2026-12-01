-- A target exam date a manager sets for each learner. The learner sees it in their own app.
alter table public.memberships add column target_at timestamptz;

create function public.set_learner_target(org uuid, learner uuid, target timestamptz) returns void
language plpgsql security definer set search_path = '' as $$
begin
  if org not in (select public.managed_orgs()) then raise exception 'not a manager of this agency' using errcode = '42501'; end if;
  update public.memberships set target_at = target where org_id = org and user_id = learner and role = 'learner';
  if not found then raise exception 'That learner is not in this agency.' using errcode = 'P0002'; end if;
end $$;
revoke all on function public.set_learner_target(uuid, uuid, timestamptz) from public, anon;
grant execute on function public.set_learner_target(uuid, uuid, timestamptz) to authenticated;
