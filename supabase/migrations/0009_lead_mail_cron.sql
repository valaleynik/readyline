-- Sends the quiz follow-up emails every 15 minutes by calling the lead-mail edge function.
-- The shared secret is generated here, kept in Vault, and never leaves the database except to the function.
create extension if not exists pg_cron;
create extension if not exists pg_net;

select vault.create_secret(encode(extensions.gen_random_bytes(32), 'hex'), 'lead_mail_cron', 'Shared secret between pg_cron and the lead-mail edge function');

create function public.lead_mail_cron_secret() returns text
language sql stable security definer set search_path = '' as $$
  select decrypted_secret from vault.decrypted_secrets where name = 'lead_mail_cron';
$$;
revoke all on function public.lead_mail_cron_secret() from public, anon, authenticated;
grant execute on function public.lead_mail_cron_secret() to service_role;

select cron.schedule(
  'lead-mail',
  '*/15 * * * *',
  $$
  select net.http_post(
    url := 'https://tszpanlxwshwvxemtrvc.supabase.co/functions/v1/lead-mail',
    headers := jsonb_build_object('Content-Type', 'application/json', 'x-cron-secret', public.lead_mail_cron_secret()),
    body := '{}'::jsonb,
    timeout_milliseconds := 30000
  );
  $$
);
