-- pg_net moves out of the public schema (security advisor). Its functions stay in the net schema, so the cron job is unchanged.
drop extension if exists pg_net;
create extension pg_net with schema extensions;
