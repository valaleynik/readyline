"""Deepens Chapter III lessons using only existing verified facts. Run after author-chapter3.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enrich_lib import P, chat, harder, enrich

enrich("III.1-01-the-application",
 before_checks=[harder(
    P("Nadia notices Marcus misspelled his employer's name in an answer. Can she correct it herself?", ["No, not without his written consent", "Yes, spelling isn't a real change"], 0,
      "Right. Any alteration by someone else needs his written consent.", "Not quite. No one but the applicant may alter it without written consent, spelling included.", ["III1-01"]),
    P("A different applicant said he'd never smoked. He had, and the insurer would have declined him. He dies in the contestable period. Can the false answer bar recovery?", ["Yes, it materially affected acceptance of the risk", "No, never"], 0,
      "Right. Material misstatements can bar recovery.", "Not quite. A false statement bars recovery if it materially affected acceptance of the risk.", ["III1-03"]),
    P("The insurer kept Marcus's original application in its files but never attached a copy to the policy. In a lawsuit, it's:", ["Not admissible as evidence", "Admissible, since the insurer has the original"], 0,
      "Right. Only an application attached to or endorsed on the policy at issue counts.", "Not quite. It's admissible only if a copy was attached or endorsed when issued.", ["III1-04"]))])

enrich("III.1-02-minors", length="long",
 after_story=[chat("Leo's question", "Leo", "I'm 15. Can I buy a policy on my little sister?", "Maybe. It depends on one thing besides your age.",
   P("At 15, Leo may contract for insurance on his own life, or on:", ["Someone he has an insurable interest in", "Anyone he chooses", "Only his parents"], 0,
     "Right. Same insurable interest rule as anyone.", "Not quite. On his own life or someone in whom he has an insurable interest.", ["III1-06"]), me_who="You, the family's producer")],
 before_checks=[
  {"type": "traps", "item": "III1-07a", "traps": [
    {"option": 0, "tag": "Too low", "why": "$500 is too low. The limit is $2,000 a year."},
    {"option": 1, "tag": "Most picked", "why": "Half the real number. It's $2,000 a year."},
    {"option": 3, "tag": "Too high", "why": "$5,000 is too much. The limit is $2,000."}]},
  harder(
    P("At 15, can Leo buy an annuity on his own life?", ["Yes, annuities are included", "No, only life insurance"], 0,
      "Right. Insurance or annuities.", "Not quite. A minor 15 or older may contract for insurance or annuities.", ["III1-06"]),
    P("Ava, 17, has a court-appointed guardian. Does her $2,000-a-year receipt rule apply?", ["No, it applies only when no guardian has been appointed", "Yes"], 0,
      "Right. The rule assumes no guardian.", "Not quite. It applies if no guardian has been appointed.", ["III1-07"]))],
 numbers=["15", "$500", "$5,000"])

enrich("III.1-03-replacement",
 before_checks=[harder(
    P("Why might replacing Frank's 22-year-old policy cost him more than it looks?", ["He may pay the selling and issuing costs all over again", "His old death benefit shrinks when he applies"], 0,
      "Right. Early premiums went to those costs once already.", "Not quite. Selling and issuing costs paid on the old policy may be paid again on a new one.", ["III1-21"]),
    P("Frank's new policy arrives and he's happy with it. Can he cancel the old one now?", ["Yes, the new policy has been received", "No, never"], 0,
      "Right. Received is the trigger.", "Not quite. Once the new policy has been received, it's safe to cancel.", ["III1-20"]))])

enrich("III.1-04-replacement-insurers", length="long",
 after_story=[chat("A client's question", "Client", "My old insurer just sent me a letter about my policy's values. Why?", "Because you're replacing it. They're required to tell you.",
   P("After getting replacement notice, the existing insurer must tell the owner in writing, within five business days, about:", ["The right to information on the existing policy's values", "Keeping up premiums", "The new policy's free look"], 0,
     "Right. The right to see the old policy's values.", "Not quite. The right to receive information on the existing policy's values.", ["III1-37"]))],
 before_checks=[
  {"type": "traps", "item": "III1-37a", "traps": [
    {"option": 0, "tag": "Wrong recipient", "why": "The duty is to the owner, not the replacing insurer."},
    {"option": 1, "tag": "Sounds helpful", "why": "It's not about premiums. It's the right to see the old policy's values."},
    {"option": 2, "tag": "Most picked", "why": "Wrong deadline and wrong topic. Five business days, about the existing values."}]},
  harder(
    P("The new insurer receives a completed replacement application on a Monday, with no holidays that week or the next. It must notify the existing insurer by:", ["The following Monday", "That Friday", "30 days later"], 0,
      "Right. Five business days.", "Not quite. Within five business days: the following Monday.", ["III1-34"]),
    P("Frank replaces his policy with one from an unrelated insurer. Does the rule crediting time already served apply?", ["No, it's for the same or an affiliated insurer", "Yes, always"], 0,
      "Right. That rule covers the same or affiliated insurers.", "Not quite. It applies when the replacing insurer is the same as or affiliated with the existing one.", ["III1-36"]))])

enrich("III.2-01-consumer-reports",
 before_checks=[harder(
    P("The insurer first requests Elena's investigative report on a Monday. The written disclosure must go out by:", ["Thursday, within 3 days", "The following Monday", "Within 30 days"], 0,
      "Right. No later than 3 days after it's first requested.", "Not quite. Within 3 days: Thursday.", ["III2-01"]),
    P("The insurer declines Elena partly because of the report. Must it notify her of the adverse action?", ["Yes, even if the report was only part of the reason", "Only if it was the sole reason"], 0,
      "Right. In whole or in part.", "Not quite. Adverse action based in whole or part on a report requires notice.", ["III2-04"]),
    P("Elena asks for her free copy 75 days after the notice. Is she inside the free-copy window?", ["No, it's 60 days", "Yes"], 0,
      "Right. The notice describes a 60-day period.", "Not quite. The free-copy request period is 60 days.", ["III2-06"]))],
 numbers=["Monday", "Thursday", "75 days"])

enrich("III.2-02-fair-discrimination", length="long",
 after_story=[chat("A client's question", "Client", "I'm blind. Can an insurer charge me more just for that?", "Not just for that. It needs a real basis.",
   P("Rating someone higher solely because of blindness is unfair discrimination unless:", ["It's based on sound actuarial principles or actual or reasonably expected experience", "The insurer discloses it", "The applicant agrees"], 0,
     "Right. It needs an actuarial or experience basis.", "Not quite. Unless based on sound actuarial principles or actual or reasonably anticipated experience.", ["III2-30"]))],
 before_checks=[
  {"type": "traps", "item": "III2-21a", "traps": [
    {"option": 0, "tag": "Myth", "why": "Agents can't negotiate a different rate within the same class."},
    {"option": 1, "tag": "Too strict", "why": "Not everyone pays the same: different risk classes can be rated differently."},
    {"option": 2, "tag": "Sounds fair", "why": "Disclosure doesn't fix unfair discrimination within a class."}]},
  harder(
    P("An insurer charges smokers more than nonsmokers of the same age. Is that unfair discrimination?", ["No, they're different risk classes", "Yes"], 0,
      "Right. Rating different risk classes differently is allowed.", "Not quite. Different risk classes may be rated differently.", ["III2-21"]),
    P("A smoker is reclassified as a nonsmoker. Which underwriting rules apply?", ["The insurer's rules at the time of reclassification", "The rules from the original issue date"], 0,
      "Right. The rules in effect at that time.", "Not quite. It's based on the insurer's underwriting rules at the time.", ["III2-40"]))])

enrich("III.3-01-free-look",
 before_checks=[harder(
    P("Jamal's employer also gives him group life coverage. Does the 10-day individual free look apply to it?", ["No, group life is excluded", "Yes"], 0,
      "Right. Group life is excluded.", "Not quite. Group life insurance is excluded from the individual free look requirement.", ["III3-05"]),
    P("Jamal calls his producer on day 5 and says 'cancel it.' Is that enough?", ["No, he must return the policy with a written request", "Yes, a call is enough"], 0,
      "Right. Mail or surrender the policy with a written request.", "Not quite. He returns the policy to the insurer with a written cancellation request.", ["III3-04"]),
    P("Jamal's mother bought a directly solicited annuity and cancels in the free look. She gets back:", ["The account value, including fees and charges", "Her premium minus fees"], 0,
      "Right. Account value, fees and charges included.", "Not quite. A refund of the account value, including fees and charges.", ["III3-06"]))],
 numbers=["day 5"])

enrich("III.4-01-do-not-call",
 before_checks=[harder(
    P("A client says 'stop calling me.' The agency's latest deadline to honor it is:", ["10 business days", "30 days", "Next quarter"], 0,
      "Right. A reasonable time, not more than 10 business days.", "Not quite. Not more than 10 business days.", ["III4-16"]),
    P("A registered prospect signed a form agreeing to receive Jess's calls. Can she call?", ["Yes, express written agreement allows it", "No, the registry wins"], 0,
      "Right. Express written agreement.", "Not quite. Express written agreement permits the call.", ["III4-03"]),
    P("A prospect emails Jess: 'Please call me tomorrow about a policy.' Is that call a telephone solicitation under the rules?", ["No, it's by prior express invitation", "Yes"], 0,
      "Right. A call with prior express invitation or permission isn't a solicitation.", "Not quite. Calls with prior express invitation or permission aren't telephone solicitations.", ["III4-13"]),
    P("Jess wants to call a Chicago prospect at 9:15 p.m. her time in Newark, which is 8:15 p.m. in Chicago. Allowed?", ["Yes, it's before 9 p.m. where the prospect is", "No, it's after 9 p.m. for Jess"], 0,
      "Right. The called person's clock counts.", "Not quite. It's 8:15 p.m. where the prospect is, so it's inside the window.", ["III4-11"]))],
 numbers=["9:15 p.m.", "8:15 p.m.", "30 days"])
print("enriched")
