-- Export for the lesson effectiveness report. Run in the Supabase SQL editor (or by Claude through the
-- Supabase connection), save the single JSON value as reports/lesson-effect-input.json, then run
--   npm run lesson-effect
-- Contains no emails: learners are opaque ids.
select json_build_object(
  'events', coalesce((select json_agg(json_build_object(
      'userId', user_id, 'itemKey', item_key, 'correct', correct, 'at', at, 'context', context) order by user_id, id)
    from public.answer_events), '[]'::json),
  'lessons', coalesce((select json_object_agg(user_id, coalesce(lessons, '{}'::jsonb))
    from public.study_settings), '{}'::json)
) as export;
