"""Deepens Chapter V lessons using only existing verified facts. Run after author-chapter5.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enrich_lib import P, chat, harder, enrich

def T(item, *traps):
    return {"type": "traps", "item": item, "traps": [{"option": o, "tag": t, "why": w} for o, t, w in traps]}

# ---------- V.1, V.2 ----------
enrich("V.1-01-authority", length="long",
 after_story=[chat("A client's question", "Client", "An insurer I found online isn't approved in New Jersey, but it's legit in its home state. Can it insure me here?", "Not unless New Jersey authorizes it.",
   P("An insurer without a current New Jersey certificate of authority is:", ["Unauthorized", "Authorized if licensed in its home state", "Domestic"], 0,
     "Right. No certificate of authority, unauthorized.", "Not quite. Without a current certificate of authority from the commissioner, it's unauthorized.", ["V1-01"]))],
 before_checks=[
  T("V1-02a", (0, "Most picked", "Collecting premiums is transacting insurance, even without selling."), (1, "Wrong state", "Home-state licensing doesn't authorize business in New Jersey."), (3, "Made up", "The rule covers all insurance, not just life.")),
  harder(
    P("An insurer's first quarter ends March 31. Its quarterly statement is due within:", ["45 days, by May 15", "30 days", "By March 1 next year"], 0,
      "Right. Within 45 days after each quarter.", "Not quite. Quarterly statements are due within 45 days after the quarter.", ["V1-03"]),
    P("An unlicensed courier only hands policies to New Jersey buyers for an insurer. Is delivering a policy transacting insurance?", ["Yes, delivering a policy requires authorization", "No, he doesn't sell"], 0,
      "Right. Delivering a policy is on the list.", "Not quite. Delivering a policy is transacting insurance.", ["V1-02"]))],
 numbers=["March 31", "May 15", "30 days"])

enrich("V.2-01-domestic-foreign-alien", length="long",
 after_story=[chat("A client's question", "Client", "My insurer's big office is right here in Newark. So it's a New Jersey company, right?", "Not necessarily. It depends where it was formed.",
   P("What decides whether an insurer is domestic, foreign or alien?", ["Where it was formed", "Where its biggest office is", "Where it sells most"], 0,
     "Right. The law it was formed under.", "Not quite. It's the law the insurer was formed under.", ["V2-01", "V2-02"]))],
 before_checks=[
  T("V2-01a", (0, "Most picked", "Selling in another state doesn't make it foreign here. It was formed in New Jersey."), (1, "Wrong word", "Alien means formed outside the U.S."), (2, "Wrong idea", "Domestic, foreign and alien are about formation, not authorization.")),
  harder(
    P("An insurer formed in Texas moves its home office to Newark. In New Jersey it is:", ["Foreign: it was formed in Texas", "Domestic: its office is here"], 0,
      "Right. Formation, not office location.", "Not quite. It was formed under Texas law, so it's foreign.", ["V2-02"]),
    P("An insurer formed in Bermuda sells in New Jersey. It is:", ["Alien", "Foreign"], 0,
      "Right. Formed outside the United States.", "Not quite. Formed outside the U.S. means alien.", ["V2-03"]))],
 numbers=[])

enrich("V.2-02-what-counts", length="long",
 after_story=[chat("A client's question", "Client", "My life policy has a disability waiver. Is that a health policy hiding inside?", "No. New Jersey counts it as part of the life insurance.",
   P("A disability waiver-type provision added to a life policy is:", ["Part of the life insurance", "Separate health insurance"], 0,
     "Right. Life insurance includes disability waiver-type provisions.", "Not quite. It's included in the definition of life insurance.", ["V2-04"]))],
 before_checks=[
  T("V2-05a", (1, "Most picked", "A small, incidental death benefit doesn't turn it into life insurance."), (2, "Wrong line", "Lifetime payments aren't health insurance."), (3, "Made up", "No double filing. Incidental extras don't change what it is."))])

# ---------- V.3 licensing ----------
enrich("V.3-01-the-exam", length="long",
 after_story=[chat("A student's question", "Student", "My cousin is licensed in Pennsylvania. Does she have to take this exam too?", "This requirement is for resident individuals, unless exempt.",
   P("Who must pass New Jersey's written exam?", ["Resident individual applicants, unless exempt", "Every applicant, everywhere", "Only business entities"], 0,
     "Right. Resident individuals who aren't exempt.", "Not quite. It's resident individual applicants, unless exempt.", ["V3-02"]))],
 before_checks=[
  T("V3-02a", (0, "Too broad", "Not every applicant. It's resident individuals who aren't exempt."), (2, "Too narrow", "It's not just one line."), (3, "Wrong applicant", "Business entities aren't the ones who sit the exam.")),
  harder(
    P("You cancel your exam appointment and ask for your fee back. It's:", ["Not refunded", "Refunded minus a charge"], 0,
      "Right. The exam fee is nonrefundable.", "Not quite. The fee is nonrefundable.", ["V3-04"]))])

enrich("V.3-02-applying",
 before_checks=[harder(
    P("The aunt's unlicensed assistant starts negotiating policy terms with clients. Allowed?", ["No, negotiating requires a license for that line", "Yes, if supervised"], 0,
      "Right. Selling, soliciting or negotiating all require a license.", "Not quite. No one may negotiate insurance without a license for that line.", ["V3-01"]),
    P("Along with his application, Jordan must submit:", ["Fingerprints and written consent to a background check", "A credit report", "A character affidavit"], 0,
      "Right. Fingerprints and consent.", "Not quite. Fingerprints and written consent to a criminal history background check.", ["V3-11"]))])

enrich("V.3-03-lines-of-authority", length="long",
 after_story=[chat("A new producer's question", "New producer", "I'm getting the life line. Does that let me sell annuities and endowments?", "Yes, both are in it.",
   P("The life line of authority includes:", ["Endowment and annuity benefits", "Medical expense coverage", "Homeowners coverage"], 0,
     "Right. Insurance on human lives, plus endowments and annuities.", "Not quite. Life includes endowment and annuity benefits.", ["V3-12"]))],
 before_checks=[
  T("V3-12a", (0, "Wrong line", "Medical expense coverage isn't part of the life line."), (2, "Sounds related", "Long-term care isn't listed in the life line."), (3, "Wrong line", "Property and casualty for families is personal lines."))])

enrich("V.3-04-keeping-the-license",
 before_checks=[harder(
    P("Rachel's colleague missed his renewal 13 months ago. Can he use the 12-month reinstatement without the exam?", ["No, he's past 12 months", "Yes"], 0,
      "Right. The window is 12 months from the due date.", "Not quite. Reinstatement without the exam is within 12 months of the due date.", ["V3-16"]),
    P("A producer on long-term medical disability can't complete renewal. He can:", ["Request a waiver of renewal procedures", "Only let it lapse"], 0,
      "Right. Extenuating circumstances like long-term medical disability qualify.", "Not quite. He may request a waiver of renewal procedures.", ["V3-18"]))],
 numbers=["13 months"])

enrich("V.3-05-nonresidents-and-moving",
 before_checks=[harder(
    P("Kim's home state won't license New Jersey residents on the same basis. Can New Jersey grant her a nonresident license?", ["No", "Yes"], 0,
      "Right. New Jersey requires reciprocity.", "Not quite. It's granted only if her home state licenses New Jersey residents on the same basis.", ["V3-21"]),
    P("A client sues Kim in New Jersey. Who receives the legal papers for her?", ["The New Jersey commissioner", "Her home-state regulator"], 0,
      "Right. A licensed nonresident is deemed to appoint the commissioner.", "Not quite. The commissioner is deemed her agent to receive service of process.", ["V3-22"]),
    P("Kim's Ohio license was cancelled 100 days ago, in good standing. Is she exempt from New Jersey's exam for those lines?", ["No, the window is 90 days after cancellation", "Yes"], 0,
      "Right. 100 days is too late.", "Not quite. She'd need to apply within 90 days of cancellation.", ["V3-24"]),
    P("A New Jersey producer moving to Delaware files the change of address and certification. What fee does he pay?", ["None", "A new license fee"], 0,
      "Right. No fee or application.", "Not quite. No fee or application is required.", ["V3-23"]))],
 numbers=["100 days"])

enrich("V.3-06-temporary-licenses", length="long",
 after_story=[chat("A family's question", "Producer's daughter", "Dad was just called to active duty. Who keeps his agency running?", "Someone he names can get a temporary license.",
   P("When a producer enters active military service, a temporary license may go to:", ["A designee the producer names", "His appointing insurer", "His clients jointly"], 0,
     "Right. The producer's designee.", "Not quite. It goes to the designee of the producer entering service.", ["V3-30"]), me_who="You, the agency's manager")],
 before_checks=[
  T("V3-28a", (0, "Too short", "30 days isn't the limit. It's 180."), (1, "Most picked", "90 days is half. The limit is 180 days."), (3, "Too long", "A temporary license can't last 12 months.")),
  harder(
    P("Does the designee have to pass the licensing exam first?", ["No, a temporary license is issued without an exam", "Yes"], 0,
      "Right. No exam.", "Not quite. A temporary license may be issued without an exam.", ["V3-28"]))],
 numbers=["30 days", "90 days", "12 months"])

enrich("V.3-07-losing-a-license",
 before_checks=[harder(
    P("A candidate is caught using hidden notes during the licensing exam. Besides failing, it's:", ["A ground for action against the license", "Only a testing-center matter"], 0,
      "Right. Improper use of notes is a listed ground.", "Not quite. It's a ground for license action.", ["V3-32"]),
    P("Greg is fined by another state's insurance department. He must report it to New Jersey:", ["Within 30 days of final disposition", "At his next renewal"], 0,
      "Right. 30 days from final disposition.", "Not quite. Within 30 days of final disposition.", ["V3-41"]))])

enrich("V.3-08-commissions", length="long",
 after_story=[chat("A new producer's question", "New producer", "My friend found me the client and helped close it. Can I split the commission?", "Only if he's licensed.",
   P("Can a commission go to someone who needed a license for the work and doesn't have one?", ["No", "Yes, with disclosure"], 0,
     "Right. Never to someone who must be licensed and isn't.", "Not quite. No commission may be paid to an unlicensed person who must be licensed.", ["V3-39"]))],
 before_checks=[
  T("V3-39a", (1, "Sounds fair", "Disclosure doesn't fix it."), (2, "Made up", "There's no 10% allowance."), (3, "Wrong approver", "Insurer approval doesn't make it legal.")),
  harder(
    P("An agency pays the client herself $50 for buying a policy, calling it a 'referral fee.' Allowed?", ["No, it violates the rebating rules", "Yes, it's a fee"], 0,
      "Right. Fees are allowed unless they'd violate another law, like rebating.", "Not quite. A payment to the buyer as an inducement is a rebate.", ["V3-43"]))],
 numbers=["10%"])

# ---------- V.4 trade practices ----------
enrich("V.4-01-misleading-practices",
 before_checks=[harder(
    P("To make a sale, a producer says a policy pays double for any illness. It doesn't. That's:", ["Misrepresentation of policy terms", "Defamation"], 0,
      "Right. Misrepresenting benefits, even without a replacement.", "Not quite. Misrepresenting policy terms or benefits.", ["V4-01"]))])

enrich("V.4-02-rebating-and-discrimination",
 before_checks=[harder(
    P("Two applicants share a class and life expectancy. One is charged more for no actuarial reason. That's:", ["Unfair discrimination", "Underwriting judgment"], 0,
      "Right. Same class, equal life expectancy, different rates.", "Not quite. That's unfair discrimination.", ["V4-05"]),
    P("Theo offers a prospect a gift card if she promises not to buy from a competitor. That's:", ["Prohibited", "Allowed if she doesn't buy anything"], 0,
      "Right. Nothing of value for agreeing not to buy elsewhere.", "Not quite. A producer may not give anything of value for that agreement.", ["V4-41"]))])

enrich("V.4-03-claims-and-complaints", length="long",
 after_story=[chat("A client's question", "Client", "I want my complaint on record. Is a phone call enough?", "Put it in writing.",
   P("For an insurer's complaint record, a complaint is:", ["Any written communication primarily expressing a grievance", "Any phone call", "Only a complaint filed with the state"], 0,
     "Right. It must be written.", "Not quite. A written communication primarily expressing a grievance.", ["V4-14"]))],
 before_checks=[
  T("V4-14a", (0, "Most picked", "Oral complaints don't count for this record. It must be written."), (1, "Too narrow", "It doesn't have to be filed with the Department."), (2, "Wrong thing", "A request for information isn't a grievance.")),
  harder(
    P("An insurer makes one claim-handling mistake. Is that, by itself, an unfair claim settlement practice?", ["No, it must be frequent enough to show a general business practice", "Yes"], 0,
      "Right. Frequency matters.", "Not quite. It must happen often enough to indicate a general business practice.", ["V4-10"]),
    P("An insurer routinely denies claims without looking into them. That's:", ["An unfair claim settlement practice", "Allowed if the denial is in writing"], 0,
      "Right. Refusing without a reasonable investigation.", "Not quite. Refusing claims without a reasonable investigation is unfair.", ["V4-11"]))])

enrich("V.4-04-insurance-fraud",
 before_checks=[harder(
    P("A man collecting disability benefits goes back to work and hides it from the insurer. Under the Fraud Prevention Act, that's:", ["A violation: concealing an event that affects a benefit", "Fine, he wasn't asked"], 0,
      "Right. Concealing an event affecting the right to a benefit.", "Not quite. Knowingly failing to disclose an event that affects a benefit is a violation.", ["V4-62"]),
    P("Maya reports suspected fraud in good faith. The client sues her for libel. She's:", ["Protected from civil liability", "Liable if she's wrong"], 0,
      "Right. Good faith and no malice protect her.", "Not quite. Good-faith reports without malice are protected.", ["V4-65"]))])

# ---------- V.5 guaranty association ----------
enrich("V.5-01-guaranty-association",
 before_checks=[harder(
    P("Helen's sister has an annuity with $300,000 of cash surrender value when the insurer fails. The association's limit for it:", ["$250,000", "$300,000", "$100,000"], 0,
      "Right. $250,000 for annuity cash values.", "Not quite. Annuity cash surrender and withdrawal values are limited to $250,000.", ["V5-06"]),
    P("Her brother's life policy has $150,000 of cash value. The limit on that cash value:", ["$100,000", "$150,000", "$250,000"], 0,
      "Right. $100,000 for life cash values.", "Not quite. Life cash surrender and withdrawal values are limited to $100,000.", ["V5-05"]),
    P("An insurer stopped holding its New Jersey certificate three years ago. Is it still a member?", ["Yes, for four years after", "No"], 0,
      "Right. Membership continues four years.", "Not quite. It stays a member for four years.", ["V5-02"]),
    P("When must Helen receive the association's summary document?", ["Before or when the policy is delivered", "Only if her insurer fails"], 0,
      "Right. Prior to or at delivery.", "Not quite. Prior to or at the time the policy is delivered.", ["V5-11"]))],
 numbers=["$150,000", "three years"])

# ---------- V.6 ethics ----------
enrich("V.6-01-fiduciary",
 before_checks=[harder(
    P("Andre receives the $400 return premium on a Monday, with no holidays. He must pay or credit it by:", ["The following Monday", "Within 30 days", "At renewal"], 0,
      "Right. Five business days.", "Not quite. Within five business days: the following Monday.", ["V6-04"]),
    P("A client asks Andre in writing to hold her new policy at his office for a month while she travels. Allowed?", ["Yes, with her written agreement", "No, 10 days is absolute"], 0,
      "Right. A longer retention is fine if the insured agrees in writing.", "Not quite. The 10 days can be extended if the insured agrees in writing.", ["V6-05"]))],
 numbers=["30 days"])
print("enriched")
