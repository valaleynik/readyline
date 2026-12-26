-- Retaking the quiz with an email that's already a lead: keep the new answers and send a fresh answer review,
-- without restarting the follow-up series. At most one review every 10 minutes per address.
alter table public.leads
  add column review_requested_at timestamptz,
  add column review_sent_at timestamptz;

create function public.retake_quiz(p_email text, p_score smallint, p_total smallint, p_weak text[], p_quiz text[], p_answers smallint[])
returns void language sql security definer set search_path = public as $$
  update public.leads set
    score = p_score, total = p_total, weak = p_weak, quiz = p_quiz, answers = p_answers,
    -- a lead whose first email hasn't gone out yet just gets it with the new answers
    review_requested_at = case when step > 0 then now() else review_requested_at end
  where lower(email) = lower(p_email)
    and unsubscribed_at is null
    and (review_sent_at is null or review_sent_at < now() - interval '10 minutes')
    and (review_requested_at is null or review_requested_at < now() - interval '10 minutes');
$$;
revoke all on function public.retake_quiz from public;
grant execute on function public.retake_quiz to anon, authenticated;
