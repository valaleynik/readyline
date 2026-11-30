"""Final lesson pass: every lesson is long and ends with two bank checks. Run after all author and enrich scripts."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enrich_lib import P, harder, enrich

def T(item, *traps):
    return {"type": "traps", "item": item, "traps": [{"option": o, "tag": t, "why": w} for o, t, w in traps]}
def C(item): return {"type": "check", "item": item}

# second bank check for lessons that ended with one
for lid, item in [("I.1-02-paying-for-whole-life", "I1-04b"), ("II.1-03-living-benefits", "II1-13b"),
                  ("III.1-02-minors", "III1-06b"), ("IV.1-02-assignment", "IV1-02b"), ("V.2-02-what-counts", "V2-04b"),
                  ("III.2-02-fair-discrimination", "III2-40b"), ("V.4-04-insurance-fraud", "V4-64b")]:
    enrich(lid, before_checks=[C(item)])

# the two short lessons become full lessons
enrich("II.1-04-annuity-waivers", length="long", before_checks=[
  T("II1-41b",
    (0, "Allowed", "Limiting the benefit to the owner's or annuitant's illness is required, not forbidden."),
    (1, "Allowed", "A second opinion is fine, as long as the insurer pays for it."),
    (3, "Allowed", "Other family members' illnesses don't qualify. That limit is required.")),
  harder(
    P("The insurer waived a surrender charge for the owner's terminal illness. Can it bill that charge later if she lives longer than expected?", ["No, a waived charge can't be recovered later", "Yes, if she recovers"], 0,
      "Right. A waived surrender charge can't be assessed retroactively.", "Not quite. The insurer may not later recover a charge it waived.", ["II1-43"]),
    P("The insurer wants a third medical opinion to confirm the owner's terminal illness. Who pays for it?", ["The insurer", "The owner"], 0,
      "Right. Any second or third opinion it requires is at its expense.", "Not quite. The insurer pays for any extra opinions it requires.", ["II1-42"]), part="Check the details"),
  C("II1-43b"), C("II1-40a")])

enrich("II.2-11-universal-life-fine-print", length="long", numbers=["90"], before_checks=[
  T("II2-51a",
    (0, "Mixed up", "30 days is the other method, counted from the date the value equals zero."),
    (1, "Made up", "31 days isn't either method."),
    (3, "Too long", "The method sets at least 60 days, not 90.")),
  harder(
    P("A universal life policy's form lets the insurer refuse a premium whenever it chooses, for no reason. Allowed in New Jersey?", ["No, arbitrary refusal isn't allowed", "Yes, it's the insurer's choice"], 0,
      "Right. A form can't let the insurer arbitrarily refuse premiums.", "Not quite. Forms may not permit the insurer to arbitrarily refuse premium payments.", ["II2-64"]),
    P("A universal life policy's value hits zero. Under the grace period method counted from that date, coverage continues for at least how long?", ["30 days", "60 days"], 0,
      "Right. At least 30 days after the value hits zero.", "Not quite. That method gives at least 30 days after the value reaches zero; the 60-day method counts from the first deduction it can't cover.", ["II2-51"])),
  C("II2-51b"), C("II2-51c")])
