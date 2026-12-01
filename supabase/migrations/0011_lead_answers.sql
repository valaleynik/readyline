-- The quiz answers go into the first email (the answer review), so the lead keeps which questions it saw and what it chose.
alter table public.leads
  add column quiz text[] not null default '{}' check (cardinality(quiz) <= 20),
  add column answers smallint[] not null default '{}' check (cardinality(answers) <= 20);
grant insert (quiz, answers) on public.leads to anon, authenticated;
