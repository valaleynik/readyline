-- Learn tab: lesson check answers are tagged "learn"; lesson progress and the weekly goal live
-- with the learner's settings (same row, same row-level security as the rest of study_settings).
alter table public.answer_events drop constraint answer_events_context_check;
alter table public.answer_events add constraint answer_events_context_check
  check (context in ('baseline', 'session', 'mock', 'learn'));

alter table public.study_settings
  add column lessons jsonb not null default '{}'::jsonb check (jsonb_typeof(lessons) = 'object'),
  add column weekly_goal smallint check (weekly_goal between 1 and 7);
