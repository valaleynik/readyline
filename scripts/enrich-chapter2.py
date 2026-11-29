"""Deepens Chapter II lessons using only existing verified facts. Run after author-chapter2.py (and author-chapter1.py for II.2-01)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enrich_lib import P, chat, harder, enrich

# ---------- II.1 riders ----------
enrich("II.1-01-riders", length="long",
 after_story=[chat("Sofia's first question", "Sofia", "My policy says one thing and this rider says another. Which one counts?", "The rider. That's the point of it.",
   P("When a rider and the original policy conflict, which controls?", ["The rider", "The original policy", "Whichever favors the insurer"], 0,
     "Right. A rider takes precedence over the policy's original provisions.", "Not quite. The rider takes precedence.", ["II1-20"]))],
 before_checks=[
  {"type": "traps", "item": "II1-21a", "traps": [
    {"option": 1, "tag": "Most picked", "why": "Family riders are term coverage, not whole life."},
    {"option": 2, "tag": "Made up", "why": "Family riders don't invest anything. They're term."},
    {"option": 3, "tag": "Sounds flexible", "why": "Not universal life either. A family rider provides term insurance."}]},
  harder(
    P("Sofia develops a disability named in her waiver of premium rider. What happens to her premiums?", ["She can stop paying and the policy stays in force", "They're refunded", "They double"], 0,
      "Right. That's exactly what waiver of premium does.", "Not quite. She can stop paying premiums and keep the coverage.", ["II1-10"]),
    P("Can a rider take coverage away instead of adding it?", ["Yes, riders can add, subtract or modify coverage", "No, riders only add"], 0,
      "Right. Add, subtract or modify.", "Not quite. A rider can add, subtract or modify coverage.", ["II1-20"]))])

enrich("II.1-02-pay-more-buy-more",
 before_checks=[harder(
    P("A $150,000 policy has a triple indemnity rider. The insured dies in a covered accident. The payout:", ["$450,000", "$300,000", "$150,000"], 0,
      "Right. Three times the death benefit.", "Not quite. Triple indemnity pays three times: $450,000.", ["II1-11"]),
    P("Same policy. The insured dies of a heart attack instead. The payout:", ["$150,000", "$450,000", "$300,000"], 0,
      "Right. The accidental death rider only pays more if death is accidental.", "Not quite. Illness isn't accidental death; the base $150,000 is paid.", ["II1-11"]))],
 numbers=["$150,000", "$450,000", "$300,000"])

enrich("II.1-03-living-benefits", length="long",
 after_story=[chat("His daughter's question", "Harold's daughter", "If the long-term care rider pays for Dad's care, where does that money come from?", "From the policy itself.",
   P("A long-term care rider pays for care using:", ["Part of the death benefit", "A separate health policy", "The insurer's own funds, on top of the death benefit"], 0,
     "Right. It lets the insured use part of the death benefit.", "Not quite. It uses part of the death benefit.", ["II1-13"]), me_who="You, Harold's producer")],
 before_checks=[
  {"type": "traps", "item": "II1-14a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "It isn't reserved for medical bills. It doesn't have to go toward care."},
    {"option": 1, "tag": "Too narrow", "why": "No nursing home limit. The money can be used for anything."},
    {"option": 3, "tag": "Made up", "why": "The beneficiary's consent isn't needed."}]},
  harder(
    P("Harold is terminally ill. Which rider's money can he spend on anything, not just care?", ["The accelerated death benefit", "The long-term care rider"], 0,
      "Right. Terminal-illness accelerated benefits don't have to go toward care.", "Not quite. Accelerated death benefit money for terminal illness doesn't have to be used for care.", ["II1-14"]),
    P("Harold can still dress and bathe himself, but he wants the long-term care rider to start paying. Usually:", ["It hasn't been triggered yet", "It pays on request"], 0,
      "Right. The usual trigger is being unable to perform activities of daily living.", "Not quite. It's usually triggered by inability to perform certain activities of daily living.", ["II1-13"]))])

enrich("II.1-04-annuity-waivers",
 after_story=[chat("The family's question", "Walter's wife", "If I'm the one who ends up in a nursing home, does Walter's waiver help us?", "Yes. Spouses are on the list.",
   P("Walter's wife, his spouse, is confined to a nursing home. Can the nursing home waiver apply?", ["Yes", "No, only Walter"], 0,
     "Right. The owner's or annuitant's spouse or civil union partner is covered.", "Not quite. It includes the owner's or annuitant's spouse or civil union partner.", ["II1-40"]), me_who="You, Walter's producer")],
 before_checks=[harder(
    P("Walter's neighbor owns an annuity that names her civil union partner as annuitant. The partner enters a nursing home. Can the waiver apply?", ["Yes", "No"], 0,
      "Right. The annuitant is on the list.", "Not quite. Confinement of the annuitant qualifies.", ["II1-40"]),
    P("Walter's brother moves into a nursing home. Can the waiver apply?", ["No", "Yes"], 0,
      "Right. A brother isn't on the list.", "Not quite. It's limited to the owner, the annuitant, and their spouses or civil union partners.", ["II1-40"]))])

# ---------- II.2 provisions ----------
enrich("II.2-01-grace-period",
 before_checks=[harder(
    P("An insurer uses the 'one month' grace period option. The premium is due February 1, a 28-day month. The grace period can end:", ["No earlier than 30 days after the due date", "February 28"], 0,
      "Right. One month, but of at least 30 days.", "Not quite. The month option still needs at least 30 days.", ["II2-01"]))],
 numbers=["February 1", "28-day", "February 28"])

enrich("II.2-02-contract-and-clock",
 before_checks=[harder(
    P("To deny Kevin's claim, the insurer points to notes from his producer that were never attached to the policy. Are they part of the contract?", ["No, only the policy and the attached application", "Yes, anything in the insurer's file counts"], 0,
      "Right. The policy plus the application, if a copy is attached, is the entire contract.", "Not quite. The entire contract is the policy plus the attached application.", ["II2-05"]),
    P("A policy gives owners 6 years to bring a lawsuit. Allowed?", ["Yes, it's at least 5", "No, it must be exactly 5"], 0,
      "Right. The limit can't be less than 5 years. More is fine.", "Not quite. The rule is a minimum: no less than 5 years.", ["II2-24"]))],
 numbers=["6 years"])

enrich("II.2-03-misstated-age", length="long",
 after_story=[chat("The beneficiary's question", "Carol's son", "She wrote the wrong age. Does that cancel everything?", "No. New Jersey adjusts the benefit instead.",
   P("The usual result of a misstated age is:", ["The benefit is adjusted to the correct age", "The policy is voided", "Premiums are refunded"], 0,
     "Right. Benefits become what the premium would have bought at the correct age.", "Not quite. The benefit is adjusted to what the premium would have bought at the true age.", ["II2-07"]), me_who="You, Carol's producer")],
 before_checks=[
  {"type": "traps", "item": "II2-07a", "traps": [
    {"option": 1, "tag": "Most picked", "why": "A misstated age isn't treated as grounds to deny. The benefit is adjusted."},
    {"option": 2, "tag": "Too generous", "why": "The face amount isn't paid as written. It's recalculated at the true age."},
    {"option": 3, "tag": "Not allowed", "why": "New Jersey forbids rescind-and-refund for misstated age."}]},
  harder(
    P("Frank said he was 60, but he was really 57. Compared with his face amount, the adjusted benefit is:", ["Higher, since his premium buys more at 57", "Lower", "The same"], 0,
      "Right. A younger true age means the premium buys more coverage.", "Not quite. At the correct, younger age, the premium buys more.", ["II2-07"]))],
 numbers=["60", "57"])

enrich("II.2-04-policy-loans",
 before_checks=[harder(
    P("Mia's brother has a 20-year term policy. Must it offer a policy loan?", ["No, the loan provision doesn't apply to term", "Yes, after 3 years"], 0,
      "Right. Term insurance is excluded.", "Not quite. The required loan provision doesn't apply to term insurance.", ["II2-13"]),
    P("Mia's loan balance reaches her loan value. The policy ends:", ["Only after at least 30 days' mailed notice", "Immediately", "At the next anniversary"], 0,
      "Right. 30 days' mailed notice first.", "Not quite. It terminates only after at least 30 days' mailed notice.", ["II2-12"]),
    P("Mia misses a premium while her loans are large. Can the insurer skip the grace period and end the policy for excessive loans?", ["No, the grace period still applies", "Yes"], 0,
      "Right. The grace period can't be cut short for excessive loans.", "Not quite. The grace period is in addition to the loan protections.", ["II2-52"]))],
 numbers=["20-year"])

enrich("II.2-05-variable-loan-rates", length="long",
 after_story=[chat("A client's question", "Client", "My loan rate is variable. Can they change it every week?", "No. There's a schedule, and you'll be told.",
   P("How often must a variable loan rate be redetermined?", ["At least every 12 months, at most every 3 months", "Whenever the insurer wants", "Only once, at issue"], 0,
     "Right. No less often than 12 months, no more often than 3.", "Not quite. At least every 12 months and no more often than every 3 months.", ["II2-55"]))],
 before_checks=[
  {"type": "traps", "item": "II2-55a", "traps": [
    {"option": 0, "tag": "Too slow", "why": "24 months is too long. The rate must be redetermined at least every 12."},
    {"option": 2, "tag": "Too often", "why": "Monthly is too often. The shortest gap is 3 months."},
    {"option": 3, "tag": "Way off", "why": "Five years isn't close. It's 3 to 12 months."}]},
  harder(
    P("An insurer wants to reset its variable loan rate every 2 months. Allowed?", ["No, no more often than every 3 months", "Yes"], 0,
      "Right. Too often.", "Not quite. No more often than every 3 months.", ["II2-55"]),
    P("Another wants to reset it every 18 months. Allowed?", ["No, at least every 12 months", "Yes"], 0,
      "Right. Too rarely.", "Not quite. It must be redetermined at least every 12 months.", ["II2-55"]),
    P("A client takes a cash loan on June 1. The insurer must tell her the initial rate in writing by:", ["July 1, within 30 days", "June 11", "Her next anniversary"], 0,
      "Right. No later than 30 days after a cash loan.", "Not quite. Within 30 days after the loan.", ["II2-61"]))],
 numbers=["2 months", "18 months", "June 1", "July 1", "June 11", "24 months"])

enrich("II.2-06-lapse-and-reinstatement",
 before_checks=[{"type": "check", "item": "II2-15a"}, harder(
    P("Derek's cousin surrendered his lapsed policy for cash last year. Can he reinstate it?", ["No, a surrendered policy can't be reinstated", "Yes, within 3 years"], 0,
      "Right. Surrender for cash is one of the exceptions.", "Not quite. A policy surrendered for cash can't be reinstated.", ["II2-14"]),
    P("Derek's friend let his policy run on extended term, which has now expired. Can he reinstate?", ["No", "Yes, within 3 years"], 0,
      "Right. Expired extended term is another exception.", "Not quite. Once extended term has expired, reinstatement isn't available.", ["II2-14"]),
    P("Derek owes a policy loan from before the lapse. To reinstate, he must:", ["Repay or reinstate it, with interest", "Nothing, the lapse cancels it"], 0,
      "Right. Policy debt is repaid or reinstated, with interest.", "Not quite. Any policy debt must be repaid or reinstated, with interest.", ["II2-15"]))])

enrich("II.2-07-nonforfeiture",
 before_checks=[harder(
    P("Two people choose extended term with the same cash value. One is 40, the other 70. Whose coverage lasts longer?", ["Likely the 40-year-old's: length depends on cash value and age", "The same for both"], 0,
      "Right. Age is part of the formula; term costs more at 70.", "Not quite. How long it lasts depends on the cash value and the insured's age.", ["II2-40"]),
    P("A client has paid premiums for 2 full years and stops. Must a cash surrender value be available?", ["Not yet: 3 full years are required", "Yes"], 0,
      "Right. 3 full years of premiums first.", "Not quite. For ordinary insurance, it's required after at least 3 full years.", ["II2-22"]),
    P("Gloria's reduced paid-up policy has an anniversary on June 1. She surrenders. The insurer must pay by:", ["July 1", "June 1", "December 1"], 0,
      "Right. Within 30 days after the anniversary.", "Not quite. Within 30 days after a policy anniversary: July 1.", ["II2-27"]))],
 numbers=["40", "70", "2 full years", "June 1", "July 1", "December 1"])

enrich("II.2-08-dividends", length="long",
 after_story=[chat("A client's question", "Client", "My policy pays dividends, but all the options confuse me. Can I just take the money?", "Always. Cash is required to be one of the options.",
   P("Every participating policy must let the owner take dividends:", ["In cash", "Only as paid-up additions", "Only to reduce premiums"], 0,
     "Right. Cash is always an option.", "Not quite. Every participating policy must offer cash.", ["II2-08"]))],
 before_checks=[
  {"type": "traps", "item": "II2-23a", "traps": [
    {"option": 0, "tag": "Too harsh", "why": "The dividend isn't forfeited. The policy names a default option."},
    {"option": 1, "tag": "Sounds safe", "why": "It doesn't sit waiting for a request. A default option applies."},
    {"option": 3, "tag": "Made up", "why": "The insurer doesn't pick each year. The policy states the default."}]},
  harder(
    P("A dividend is due June 1. The owner has until at least when to elect an option?", ["July 1", "June 1", "June 15"], 0,
      "Right. At least 30 days after it's due.", "Not quite. At least 30 days after the dividend is due: July 1.", ["II2-54"]),
    P("A participating ordinary policy is issued in 2026. Annual surplus apportionment can start as late as:", ["The end of the third policy year", "The tenth year"], 0,
      "Right. No later than the end of year three.", "Not quite. No later than the end of the third policy year.", ["II2-09"]))],
 numbers=["June 1", "July 1", "June 15", "2026"])

enrich("II.2-09-death-claims",
 before_checks=[harder(
    P("Proof of death arrives June 10, and the claim needs more investigation. The insurer must send written notice, with the reason, by:", ["July 25, the 45th day", "August 9", "June 25"], 0,
      "Right. Written notice by the 45th day.", "Not quite. By the 45th day: July 25.", ["II2-18"]),
    P("An insurer pays a death claim on day 75 with no investigation needed. Besides the benefit, it owes:", ["Interest for the overdue period", "Nothing extra"], 0,
      "Right. Overdue claims bear interest at the Cash Management Fund's average return.", "Not quite. Overdue payments bear interest.", ["II2-19", "II2-17"]),
    P("The 60-day clock starts when the insurer receives:", ["Due proof of death and any required documents", "The phone call reporting the death"], 0,
      "Right. Proof and required documents.", "Not quite. It starts at receipt of due proof of death and any required documents.", ["II2-70"]))],
 numbers=["June 10", "July 25", "August 9", "June 25", "75"])

enrich("II.2-10-settlement-options", length="long",
 after_story=[chat("The beneficiary's question", "Nina", "My husband left $200,000. I don't want to blow it. What are my choices?", "You'll get a written explanation of every option with the claim form.",
   P("When must the insurer describe all settlement options to Nina?", ["With the claim form", "Only if she asks", "After she's paid"], 0,
     "Right. Every beneficiary gets it with the claim form.", "Not quite. With the claim form, in easy-to-understand language.", ["II2-75"]), me_who="You, the family's producer")],
 before_checks=[
  {"type": "traps", "item": "II2-44a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "Fixed amount sets the payment size. Here the time is set, 10 years."},
    {"option": 1, "tag": "Never ends", "why": "Interest only keeps the principal and pays interest. It doesn't pay out over 10 years."},
    {"option": 3, "tag": "Wrong length", "why": "Life income lasts her lifetime, not exactly 10 years."}]},
  harder(
    P("Nina wants $2,000 a month for as long as the money lasts.", ["Fixed amount", "Fixed period", "Life income"], 0,
      "Right. The amount is set; the length follows.", "Not quite. A set amount each period is the fixed amount option.", ["II2-44"]))],
 numbers=["$200,000", "$2,000", "10 years"])

enrich("II.2-11-universal-life-fine-print",
 before_checks=[harder(
    P("A universal life policy's value hits zero on May 1. The grace period lasts at least until:", ["May 31", "May 1", "May 10"], 0,
      "Right. At least 30 days after the value hits zero.", "Not quite. At least 30 days after the policy value hits zero.", ["II2-51"]))],
 numbers=["May 1", "May 31", "May 10"])

# ---------- II.3 exclusions ----------
enrich("II.3-01-suicide-and-contest",
 before_checks=[harder(
    P("An insured dies by suicide three years after issue, under a two-year clause. The policy pays:", ["The full death benefit", "Premiums only"], 0,
      "Right. After the period, suicide is covered like any other death.", "Not quite. After the exclusion period, it's covered like any other death.", ["II3-11"]),
    P("A policy was backdated to January 1 to save age, and issued February 15. The suicide and contestable periods start:", ["February 15", "January 1"], 0,
      "Right. Backdating to save age doesn't move the clock earlier.", "Not quite. The earliest-date rule excludes backdating to save age.", ["II3-20"]))],
 numbers=["three years", "January 1", "February 15"])

enrich("II.3-02-war-and-other-exclusions", length="long",
 after_story=[chat("A client's question", "Client", "I go skydiving most weekends. Can a policy refuse to cover that?", "It can exclude it, and you must be told.",
   P("Are avocation exclusions, like for skydiving, permitted in New Jersey individual life policies?", ["Yes", "No"], 0,
     "Right. Aviation, avocation and war risk exclusions are permitted.", "Not quite. Avocation exclusions are permitted.", ["II3-30"]))],
 before_checks=[
  {"type": "traps", "item": "II3-32a", "traps": [
    {"option": 0, "tag": "Too short", "why": "Six months is the military rule after service ends. Civilian is two years from issue."},
    {"option": 1, "tag": "Most picked", "why": "One year is too short. It's two years from the issue date."},
    {"option": 3, "tag": "Too long", "why": "Five years isn't allowed. Two years is the limit."}]},
  harder(
    P("A civilian is killed by war while abroad, three years after issue. Can a civilian war exclusion apply?", ["No, only within two years of issue", "Yes"], 0,
      "Right. Two years, and only outside the home area.", "Not quite. It may apply only within two years from issue.", ["II3-32"]),
    P("A war risk exclusion must be shown how?", ["Stamped across the face of the policy", "Mentioned in a cover letter"], 0,
      "Right. Stamped across the face, and the owner must be notified.", "Not quite. It must be stamped across the face of the policy.", ["II3-34"]))],
 numbers=["three years"])
print("enriched")
