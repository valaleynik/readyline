"""Deepens Chapter IV lessons using only existing verified facts. Run after author-chapter4.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enrich_lib import P, chat, harder, enrich

enrich("IV.1-01-insurable-interest",
 before_checks=[harder(
    P("Renee's neighbor wants to insure Renee's life. He has no financial stake in her at all. Insurable interest?", ["No, he wouldn't suffer a loss from her death", "Yes, anyone can"], 0,
      "Right. No expected financial advantage, no loss, no insurable interest.", "Not quite. Insurable interest needs a financial loss from the death.", ["IV1-10"]),
    P("Tom must pay support for his son. Can Tom buy a policy on his son?", ["Yes, he's liable for the child's support", "No, only on adults"], 0,
      "Right. Someone liable for supporting a child may insure that child.", "Not quite. A person liable for supporting a child may buy a policy on the child.", ["IV1-11"]))])

enrich("IV.1-02-assignment", length="long",
 after_story=[chat("Owen's question", "Owen", "If I sign the policy over to the bank, is it theirs forever?", "Only as long as the assignment lasts. Then it's on you to tell the insurer.",
   P("After the loan is paid, the insurer may keep dealing with the bank until:", ["It gets written notice at its home office", "Owen calls his producer", "The policy anniversary"], 0,
     "Right. Written notice at the home office ends it.", "Not quite. Until it receives written notice at its home office that the assignment ended.", ["IV1-01"]), me_who="You, Owen's producer")],
 before_checks=[
  {"type": "traps", "item": "IV1-01a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "The insurer doesn't ignore the assignment. It may deal with the bank until notified."},
    {"option": 1, "tag": "Made up", "why": "No court approval is needed."},
    {"option": 2, "tag": "Wrong effect", "why": "The beneficiary designation isn't suspended. The assignee's rights come first."}]},
  harder(
    P("Owen wants to give his policy outright to his brother, not just pledge it. Can an assignment do that?", ["Yes, by transfer of title", "No, assignments are only pledges"], 0,
      "Right. Pledge or transfer of title.", "Not quite. A policy may be assigned by pledge or by transfer of title.", ["IV1-02"]),
    P("Owen emails his producer that the loan is paid off. Has the insurer received the notice it needs?", ["No, it needs written notice at its home office", "Yes"], 0,
      "Right. The producer's inbox isn't the insurer's home office.", "Not quite. Written notice must reach the insurer's home office.", ["IV1-01"]))])

enrich("IV.2-01-group-term-tax",
 before_checks=[harder(
    P("Priya's coworker has exactly $50,000 of group term coverage. Her taxable amount:", ["$0", "The full cost"], 0,
      "Right. Only coverage above $50,000 creates taxable income.", "Not quite. Nothing is taxable until coverage exceeds $50,000.", ["IV2-01"]),
    P("The employer actually pays $300 a year for Priya's excess coverage, but the IRS table cost is $180. Her taxable amount starts from:", ["$180, the table cost", "$300, the actual premium"], 0,
      "Right. The IRS uniform premium table, not the employer's real cost.", "Not quite. It's figured from the IRS table, not the employer's actual premium.", ["IV2-03"]))],
 numbers=["$300", "$180"])

enrich("IV.3-01-retirement-withdrawals",
 before_checks=[harder(
    P("Luis's coworker, 57 and still employed, takes a $20,000 taxable distribution with no exception. The additional tax:", ["$2,000", "$0", "$5,000"], 0,
      "Right. 10% of the taxable amount. Still working, the 55 exception doesn't apply.", "Not quite. 10% of $20,000 is $2,000; the age-55 exception needs leaving the job.", ["IV3-01", "IV3-03"]),
    P("A retiree reaches 72 in 2026. The applicable age for his required minimum distributions:", ["73", "72", "70½"], 0,
      "Right. Reaching 72 after 2022 and 73 before 2033 means 73.", "Not quite. It's 73 for people who reach 72 after 2022 and 73 before 2033.", ["IV3-05"]))],
 numbers=["$20,000", "$2,000", "$5,000", "2026", "70½", "$0"])

enrich("IV.4-01-business-insurance",
 before_checks=[harder(
    P("Hartwell agrees to buy back a shareholder's stock if she dies. Does it have an insurable interest in her life?", ["Yes, to carry out the buy-back agreement", "No, she's an owner, not an employee"], 0,
      "Right. A buy-back agreement creates insurable interest.", "Not quite. A corporation has an insurable interest in a shareholder's life to carry out a share buy-back.", ["IV4-02"]),
    P("Notice and consent were proper. Sam left Hartwell and died 14 months later, with no other exception. The tax-free amount:", ["Only the premiums and other amounts Hartwell paid", "All of it"], 0,
      "Right. 14 months is outside the 12-month window.", "Not quite. He wasn't an employee within 12 months of death, so the exclusion is limited.", ["IV4-11", "IV4-10"]))],
 numbers=["14 months"])

enrich("IV.5-01-social-security", length="long",
 after_story=[chat("A client's question", "Client", "I'm 61. Can I start my Social Security now?", "Not on your own record. One year to go.",
   P("The earliest a worker can start benefits on her own record:", ["62", "60", "65"], 0,
     "Right. 62 for a worker's own old-age benefit.", "Not quite. 62 for a worker's own benefit.", ["IV5-04"]))],
 before_checks=[
  {"type": "traps", "item": "IV5-04a", "traps": [
    {"option": 0, "tag": "Too early", "why": "55 isn't a Social Security age. A worker's own benefit starts at 62."},
    {"option": 1, "tag": "Most picked", "why": "60 is the widow's or widower's age. A worker's own benefit starts at 62."},
    {"option": 3, "tag": "Too late", "why": "65 isn't the earliest. Reduced benefits can start at 62."}]},
  harder(
    P("A widower is 61. Can he start his widower's benefit now?", ["Yes, it can start at 60", "No, he must wait until 62"], 0,
      "Right. 60 for a widow's or widower's benefit.", "Not quite. A widow's or widower's benefit can start at 60.", ["IV5-04"]))],
 numbers=["61", "55"])

enrich("IV.6-01-death-benefit-taxes",
 before_checks=[harder(
    P("A buyer pays $20,000 for a $100,000 policy and later pays $5,000 in premiums. At death, his taxable amount:", ["$75,000", "$0", "$100,000"], 0,
      "Right. $100,000 minus the $25,000 excluded.", "Not quite. He excludes $25,000 (price plus premiums); $75,000 is taxable.", ["IV6-02"]),
    P("A business pays premiums on a policy where the business is the beneficiary. Are the premiums deductible?", ["No, the taxpayer is a beneficiary", "Yes, as a business expense"], 0,
      "Right. No deduction when the taxpayer is directly or indirectly a beneficiary.", "Not quite. No deduction is allowed when the taxpayer is a beneficiary.", ["IV6-09"]))],
 numbers=["$20,000", "$100,000", "$5,000", "$75,000", "$25,000"])

enrich("IV.6-02-exchanges-and-mecs",
 before_checks=[harder(
    P("Walt's sister exchanges her annuity for a qualified long-term care contract. Tax-free?", ["Yes", "No"], 0,
      "Right. An annuity can go to another annuity or qualified long-term care.", "Not quite. Annuity to qualified long-term care is allowed.", ["IV6-04"]),
    P("Walt exchanges his life policy for an endowment. Tax-free?", ["Yes", "No"], 0,
      "Right. Life can go to life, an endowment, an annuity or qualified long-term care.", "Not quite. Life to an endowment qualifies.", ["IV6-03"]))])

enrich("IV.6-03-annuity-penalty", length="long",
 after_story=[chat("Nora's question", "Nora", "I'm 50. If I pull money out, is the 10% charged on everything I take?", "Only on the part that's taxable.",
   P("The 10% additional tax applies to:", ["The portion included in gross income", "The whole withdrawal", "Only the principal"], 0,
     "Right. Just the taxable portion.", "Not quite. It's 10% of the portion included in gross income.", ["IV6-05"]))],
 before_checks=[
  {"type": "traps", "item": "IV6-10a", "traps": [
    {"option": 0, "tag": "Not an exception", "why": "Tuition isn't one of the exceptions: 59½, death or disability."},
    {"option": 2, "tag": "Not an exception", "why": "A first-home purchase isn't one either."},
    {"option": 3, "tag": "Wrong idea", "why": "Surrender charges are separate. They don't remove the 10%."}]},
  harder(
    P("Nora becomes disabled at 52 and takes annuity distributions because of it. The 10% penalty:", ["Doesn't apply", "Applies until 59½"], 0,
      "Right. Distributions attributable to disability are exempt.", "Not quite. The penalty doesn't apply to distributions attributable to becoming disabled.", ["IV6-10"]),
    P("Nora's husband withdraws $8,000 of taxable earnings at 60. His penalty:", ["$0", "$800"], 0,
      "Right. On or after 59½, no penalty.", "Not quite. At 60 he's past 59½, so no penalty.", ["IV6-06"]))],
 numbers=["52", "$8,000", "$800", "60"])

enrich("IV.7-01-living-benefits-and-viaticals",
 before_checks=[harder(
    P("Grace's policy defines terminal illness as a life expectancy of 12 months or less. Allowed in New Jersey?", ["Yes, it's within 6 to 24 months", "No"], 0,
      "Right. The policy can set it between 6 and 24 months.", "Not quite. Anything from 6 to 24 months, as the policy specifies, is allowed.", ["IV7-20"]),
    P("Another policy defines it as 36 months or less. Allowed?", ["No, the most is 24 months", "Yes"], 0,
      "Right. 24 months is the outside limit.", "Not quite. It can't be more than 24 months.", ["IV7-20"]),
    P("Besides terminal illness, can a policy trigger acceleration for a major organ transplant?", ["Yes, as extraordinary medical intervention", "No, only terminal illness"], 0,
      "Right. That's one of the other permitted triggers.", "Not quite. Extraordinary medical intervention, like a major organ transplant, can be a trigger.", ["IV7-22"]))],
 numbers=["36 months"])

enrich("IV.7-02-surrender-or-lien",
 before_checks=[harder(
    P("A $200,000 policy with $40,000 of cash value accelerates 25% under the surrender approach. The remaining cash value:", ["$30,000", "$10,000", "$40,000"], 0,
      "Right. Cash value drops by the same 25%.", "Not quite. It's reduced by the same percentage: $40,000 minus 25% is $30,000.", ["IV7-24"]))],
 numbers=["$200,000", "$40,000", "25%", "$30,000", "$10,000"])

enrich("IV.8-01-endowments", length="long",
 after_story=[chat("A client's question", "Client", "This policy grows like an investment. Is it really life insurance for taxes?", "Only if it passes the federal tests.",
   P("To be life insurance for tax purposes, a contract must meet:", ["The cash value accumulation test, or guideline premiums plus the corridor", "Any state's definition", "The 7-pay test"], 0,
     "Right. One of those two paths.", "Not quite. The cash value accumulation test, or the guideline premium requirements plus the cash value corridor.", ["IV8-03"]))],
 before_checks=[
  {"type": "traps", "item": "IV8-02a", "traps": [
    {"option": 0, "tag": "Sounds logical", "why": "Not premiums paid. It's capped at the smallest death benefit."},
    {"option": 1, "tag": "Made up", "why": "Cash value at 65 isn't the test."},
    {"option": 2, "tag": "Backwards", "why": "It's capped low, at the smallest death benefit, not doubled."}]},
  harder(
    P("A contract meets the guideline premium requirements but fails the cash value corridor. Is it life insurance for tax purposes?", ["No, that path needs both", "Yes"], 0,
      "Right. Guideline premiums plus the corridor, together.", "Not quite. The guideline path requires both the premium limits and the corridor.", ["IV8-03"]),
    P("For the tests, a contract's maturity date is deemed no later than age:", ["100", "121", "95"], 0,
      "Right. No earlier than 95, no later than 100.", "Not quite. Between 95 and 100.", ["IV8-01"]))],
 numbers=["65", "7-pay"])
print("enriched")
