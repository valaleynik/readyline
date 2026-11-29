"""Chapter VI lessons (credit life, group life, marketing practices, the contract). Written at full depth."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "exams", "nj-life", "lessons")

def P(question, options, answer, right, wrong, facts):
    return {"question": question, "options": options, "answer": answer, "right": right, "wrong": wrong, "facts": facts}
def me(text): return {"who": "You", "me": True, "text": text}
def T(item, *traps):
    return {"type": "traps", "item": item, "traps": [{"option": o, "tag": t, "why": w} for o, t, w in traps]}
def save(L):
    json.dump(L, open(os.path.join(D, f"{L['id']}.json"), "w"), indent=2, ensure_ascii=False)

# ======================= VI.1 credit life =======================
save({"id": "VI.1-01-credit-life", "exam": "nj-life", "topic": "VI.1", "order": 1, "title": "Credit life: insuring the loan", "length": "long",
 "facts": ["VI1-01", "VI1-02", "VI1-05", "VI1-08", "VI1-09"],
 "storyNumbers": ["$28,000", "$12,000", "$15,000", "$3,000", "$27,000"],
 "blocks": [
  {"type": "story", "title": "Credit life: insuring the loan", "paragraphs": [
    "Marisol is buying a $28,000 car. At signing, the dealer's finance office offers credit life insurance that would pay off the loan if she dies.",
    "The finance manager says the dealership's own insurance partner handles it. Marisol already owns a life policy and wonders whether she needs this at all."]},
  {"type": "chat", "part": "Part 1 · Marisol asks", "lines": [
    {"who": "Marisol", "text": "Whose life does this even cover? Mine or the bank's?"},
    {"who": "You, her producer", "me": True, "text": "Yours, tied to this one loan."}],
   "ask": P("Credit life insurance insures:", ["The borrower's life, for a specific loan", "The lender against default", "The car itself"], 0,
     "Right. It's insurance on the debtor's life in connection with a specific loan.", "Not quite. It insures the debtor's life, tied to a specific loan or credit transaction.", ["VI1-01"])},
  {"type": "rule", "big": "Term, on the debtor", "paragraphs": [
    "Credit life is insurance on a debtor's life in connection with a specific loan or credit transaction.",
    "It may be issued only on the term plan: as individual policies to debtors, or as group policies to creditors.",
    "If credit insurance is required as security for a loan, the debtor may use existing policies or any insurer authorized in New Jersey."],
   "facts": ["VI1-01", "VI1-02", "VI1-09"]},
  {"type": "predict", "part": "Part 2 · The lender's requirement", "title": "Marisol's credit union requires life coverage as security for the loan.",
   "question": "Must she buy it through the dealer's insurance partner?", "options": ["No, she can use her existing policy or any authorized insurer", "Yes, the lender picks the insurer", "Yes, unless she pays cash"], "answer": 0,
   "right": "Right. The debtor chooses: existing policies or any insurer authorized in New Jersey.", "wrong": "Not quite. She may furnish it through existing policies or any insurer authorized in New Jersey.", "facts": ["VI1-09"]},
  T("VI1-02a", (0, "Most picked", "Whole life isn't allowed for credit life. Term only."), (1, "Sounds flexible", "Universal life isn't allowed either."), (2, "Old-fashioned", "Endowments aren't allowed. It's term.")),
  {"type": "rule", "title": "Who gets paid", "paragraphs": [
    "Benefits go to the creditor to reduce or pay off the debt.",
    "Any excess goes to a beneficiary named by the debtor, never the creditor, or to the debtor's estate.",
    "And the creditor can't be the insurer's claim representative for adjusting credit insurance claims."],
   "facts": ["VI1-05", "VI1-08"]},
  {"type": "cases", "part": "Part 3 · Do the math", "cases": [
    P("Marisol dies owing $12,000. The credit life benefit is $15,000. Who gets what?", ["$12,000 to the lender, $3,000 to her named beneficiary or estate", "$15,000 to the lender", "$15,000 to her beneficiary"], 0,
      "Right. The debt is paid; the excess goes to her side.", "Not quite. The creditor gets the $12,000 debt; the $3,000 excess goes to her named beneficiary or estate.", ["VI1-05"]),
    P("Can the lender name itself as beneficiary of that excess?", ["No, the debtor names the beneficiary", "Yes, it's the lender's policy"], 0,
      "Right. A beneficiary named by the debtor, not the creditor.", "Not quite. The excess goes to a beneficiary the debtor names, not the creditor.", ["VI1-05"]),
    P("The dealer wants its finance office to adjust credit life claims for the insurer. Allowed?", ["No", "Yes, if the insurer agrees"], 0,
      "Right. The creditor may not be the insurer's claim representative.", "Not quite. The creditor may not be designated as claim representative.", ["VI1-08"]),
    P("A bank buys one policy covering all its borrowers' loans. Is that a permitted form of credit life?", ["Yes, a group policy to the creditor", "No, it must be individual"], 0,
      "Right. Individual policies to debtors or group policies to creditors.", "Not quite. Group policies issued to creditors are permitted.", ["VI1-02"])]},
  {"type": "check", "item": "VI1-01a"},
  {"type": "check", "item": "VI1-05a"},
  {"type": "wrapup", "story": me("Marisol, the lender can require coverage, but you can use your own policy or any authorized insurer. If you do buy credit life, any money beyond the loan goes to your family."),
   "client": "Credit life pays off a specific loan if you die. Anything left over goes to the beneficiary you name, never the lender."}]})

save({"id": "VI.1-02-credit-life-limits", "exam": "nj-life", "topic": "VI.1", "order": 2, "title": "Credit life: the limits", "length": "long",
 "facts": ["VI1-03", "VI1-04", "VI1-06", "VI1-07"],
 "storyNumbers": ["$18,000", "$11,000", "$12,500", "$240", "$40", "$280", "June 30", "July 15", "July 30", "two years", "$25,000", "60 days"],
 "blocks": [
  {"type": "story", "title": "Credit life: the limits", "paragraphs": [
    "Darnell borrowed $18,000 for a truck, repayable in monthly installments, with credit life attached. He's behind on payments.",
    "Today his scheduled unpaid balance is $11,000, but because he's behind, he actually owes $12,500."]},
  {"type": "chat", "part": "Part 1 · Darnell asks", "lines": [
    {"who": "Darnell", "text": "If I died tomorrow, would the insurance cover what I really owe, or what I was supposed to owe?"},
    {"who": "You, his producer", "me": True, "text": "Whichever is bigger."}],
   "ask": P("On installment debt, credit life coverage may not exceed:", ["The greater of the scheduled or actual unpaid balance", "The original loan amount always", "The scheduled balance only"], 0,
     "Right. The greater of the two.", "Not quite. It may not exceed the greater of the scheduled or actual unpaid balance.", ["VI1-03"])},
  {"type": "rule", "big": "Never more than owed", "paragraphs": [
    "Credit life may not exceed the total amount repayable. On installment debt, it may not exceed the greater of the scheduled or actual unpaid balance.",
    "It may not run more than 15 days past the debt's scheduled maturity, unless extended at no extra cost to the debtor."],
   "facts": ["VI1-03", "VI1-04"]},
  {"type": "predict", "part": "Part 2 · Do the math", "question": "Scheduled balance $11,000, actual $12,500. Darnell's coverage can be as much as:",
   "options": ["$12,500", "$11,000", "$18,000"], "answer": 0,
   "right": "Right. The greater of the two balances.", "wrong": "Not quite. The greater of scheduled ($11,000) or actual ($12,500): $12,500.", "facts": ["VI1-03"]},
  T("VI1-04a", (1, "Most picked", "30 days is too long. It's 15 days past maturity."), (2, "Too long", "60 days isn't allowed."), (3, "Way off", "Six months is far past the limit.")),
  {"type": "rule", "title": "Charges and refunds", "paragraphs": [
    "What the debtor is charged for credit insurance may not exceed the premium the insurer charges.",
    "If credit insurance ends before the debt's scheduled maturity, any refund of what the debtor paid must be paid or credited promptly."],
   "facts": ["VI1-07", "VI1-06"]},
  {"type": "cases", "part": "Part 3 · Harder cases", "cases": [
    P("Darnell's loan is scheduled to mature June 30. Without a free extension, his coverage can last until:", ["July 15", "July 30", "June 30 exactly"], 0,
      "Right. No more than 15 days past maturity.", "Not quite. 15 days past June 30 is July 15.", ["VI1-04"]),
    P("The insurer's premium is $240. The lender charges Darnell $280, keeping $40 as a 'service fee.' Allowed?", ["No, the charge can't exceed the insurer's premium", "Yes, if disclosed"], 0,
      "Right. The debtor's charge may not exceed the premium.", "Not quite. The amount charged may not exceed the insurer's premium.", ["VI1-07"]),
    P("Darnell pays off the truck two years early and his coverage ends. He'd prepaid for coverage through the full term. He's owed:", ["A prompt refund or credit", "Nothing, premiums are earned at signing"], 0,
      "Right. Paid or credited promptly.", "Not quite. Any refund must be paid or credited promptly.", ["VI1-06"]),
    P("Could Darnell's lender give him $25,000 of credit life on this $18,000 loan?", ["No, never more than the total repayable", "Yes, extra is a bonus"], 0,
      "Right. Credit life can't exceed what's repayable.", "Not quite. It may not exceed the total amount repayable.", ["VI1-03"])]},
  {"type": "numbers", "title": "Credit life limits", "rows": [
    {"value": "15 days", "label": "Longest coverage may run past maturity, without a free extension", "fact": "VI1-04"},
    {"value": "The greater", "label": "Of scheduled or actual unpaid balance, on installment debt", "fact": "VI1-03"}]},
  {"type": "check", "item": "VI1-03a"},
  {"type": "check", "item": "VI1-07a"},
  {"type": "wrapup", "story": me("Darnell, your coverage follows the bigger of your two balances, so you're covered for the $12,500 you actually owe."),
   "client": "Credit life can never be more than what you owe, and you can't be charged more than the insurer's premium for it."}]})

# ======================= VI.2 group life =======================
save({"id": "VI.2-01-group-conversion", "exam": "nj-life", "topic": "VI.2", "order": 1, "title": "Leaving the job: converting group life", "length": "long",
 "facts": ["VI2-01", "VI2-02", "VI2-03", "VI2-04", "VI2-05", "VI2-06"],
 "storyNumbers": ["$200,000", "$50,000", "$150,000", "April 1", "May 2", "10 days", "52", "38", "three years", "May 20", "$100,000", "$300,000"],
 "blocks": [
  {"type": "story", "title": "Leaving the job: converting group life", "paragraphs": [
    "Teresa, 52, left her job on April 1. Her employer's group life gave her $200,000 of coverage, and she was diagnosed with diabetes last year.",
    "She's worried no insurer will sell her a new policy now."]},
  {"type": "chat", "part": "Part 1 · Teresa's worry", "lines": [
    {"who": "Teresa", "text": "With my health, am I just uninsured now?"},
    {"who": "You, her producer", "me": True, "text": "No. You can convert, with no health questions, if you move fast."}],
   "ask": P("To convert without evidence of insurability, Teresa must apply and pay the first premium within:", ["31 days", "60 days", "15 days"], 0,
     "Right. 31 days after the group coverage ends.", "Not quite. Within 31 days.", ["VI2-03"])},
  {"type": "rule", "big": "31 days, no health questions", "paragraphs": [
    "When group coverage ends because employment or eligible membership ends, the person may convert to an individual policy without evidence of insurability by applying and paying the first premium within 31 days.",
    "The converted policy can't exceed the group coverage that ended, minus any new group coverage the person becomes eligible for within 31 days.",
    "Its premium is the insurer's customary rate for the form, amount, risk class and the person's attained age when the individual policy takes effect."],
   "facts": ["VI2-03", "VI2-05", "VI2-04"]},
  {"type": "predict", "part": "Part 2 · A new job", "title": "Within two weeks Teresa starts a new job that offers $50,000 of group life.",
   "question": "The most she can convert without evidence of insurability:", "options": ["$150,000", "$200,000", "$50,000"], "answer": 0,
   "right": "Right. $200,000 minus the $50,000 of new group coverage.", "wrong": "Not quite. The old amount minus new group coverage within 31 days: $150,000.", "facts": ["VI2-05"]},
  T("VI2-05a", (0, "Too low", "Nothing limits him to $50,000. He can convert the full amount that ended."), (1, "Made up", "Nothing cuts it to $100,000. He can convert the full amount that ended."), (3, "Too high", "He can't convert more than the coverage that ended.")),
  {"type": "rule", "title": "If nobody told her", "paragraphs": [
    "If a person isn't told of the conversion right at least 15 days before the period ends, the period extends to 15 days after notice, but never more than 60 days past the original deadline."],
   "facts": ["VI2-06"]},
  {"type": "cases", "part": "Part 3 · Harder cases", "cases": [
    P("Teresa's coverage ended April 1. To convert without health questions, she must apply and pay by:", ["May 2", "May 1", "June 1"], 0,
      "Right. 31 days after April 1.", "Not quite. Count 31 days from April 1: May 2.", ["VI2-03"]),
    P("Her converted premium is based on:", ["Her age now, 52, when the policy takes effect", "Her age when she joined the plan, 38", "The group's average age"], 0,
      "Right. Attained age when the individual policy takes effect.", "Not quite. It's her attained age when the individual policy takes effect.", ["VI2-04"]),
    P("Her employer only told her about conversion 10 days before the deadline. What happens?", ["The period extends to 15 days after the notice", "She loses the right", "She gets a full new 31 days"], 0,
      "Right. Less than 15 days' notice extends the period.", "Not quite. It extends to 15 days after notice, capped at 60 days past the original deadline.", ["VI2-06"]),
    P("Teresa's former employer misses a premium on the group policy. The group's coverage during the grace period:", ["Continues for the 31-day grace period", "Stops immediately"], 0,
      "Right. A 31-day grace period, with death benefits continuing.", "Not quite. Group life gets a 31-day grace period with coverage continuing.", ["VI2-01"]),
    P("A group policy has been in force three years. Can its validity be contested, other than for nonpayment?", ["No, it's incontestable after two years", "Yes"], 0,
      "Right. Two years from issue.", "Not quite. It becomes incontestable after two years in force.", ["VI2-02"])]},
  {"type": "numbers", "title": "Group life numbers", "rows": [
    {"value": "31 days", "label": "Grace period for group premiums", "fact": "VI2-01"},
    {"value": "31 days", "label": "To convert without evidence of insurability", "fact": "VI2-03"},
    {"value": "15 days", "label": "Notice needed before the conversion period ends", "fact": "VI2-06"},
    {"value": "60 days", "label": "Most the conversion period can extend past the deadline", "fact": "VI2-06"}]},
  {"type": "check", "item": "VI2-03a"},
  {"type": "check", "item": "VI2-06a"},
  {"type": "wrapup", "story": me("Teresa, apply and pay the first premium by May 2. No health questions. You can convert up to $150,000 now that your new job gives you $50,000."),
   "client": "When you leave a job, you usually have 31 days to turn your group life into your own policy with no health questions."}]})

# ======================= VI.3 marketing =======================
save({"id": "VI.3-01-misleading-sales", "exam": "nj-life", "topic": "VI.3", "order": 1, "title": "Selling honestly: names, numbers and titles", "length": "long",
 "facts": ["VI3-01", "VI3-02", "VI3-03", "VI3-04", "VI3-31", "VI3-55"],
 "storyNumbers": ["10-year", "8%", "half"],
 "blocks": [
  {"type": "story", "title": "Selling honestly: names, numbers and titles", "paragraphs": [
    "Kyle is a new producer who wants to stand out. His business card says 'Financial Consultant,' though he's paid only by commission on policy sales.",
    "His company sells a 10-year term policy branded 'Lifetime Wealth Builder,' and Kyle likes to say its policies 'have paid 8% dividends every year,' which isn't true."]},
  {"type": "chat", "part": "Part 1 · The business card", "lines": [
    {"who": "Kyle", "text": "Everyone calls themselves a consultant. What's the harm?"},
    {"who": "You, his manager", "me": True, "text": "It tells clients something about how you're paid that isn't true."}],
   "ask": P("A commission-only producer using a title like 'Financial Consultant' to imply advisory work with pay unrelated to sales is:", ["Prohibited", "Permitted, it's just a title", "Permitted with a securities license"], 0,
     "Right. Not unless that's actually the case.", "Not quite. It's prohibited unless he really runs that kind of advisory business.", ["VI3-31"])},
  {"type": "rule", "big": "Say what it is", "paragraphs": [
    "Using a policy name or title that misrepresents the policy's true nature is prohibited.",
    "False or misleading statements about dividends or surplus previously paid on similar policies are prohibited.",
    "A producer can't use titles like financial planner or investment advisor to imply an advisory business with pay unrelated to sales, unless that's true. Nor a self-conferred, nonexistent or unearned senior-specific designation to imply special expertise with seniors."],
   "facts": ["VI3-03", "VI3-02", "VI3-31", "VI3-55"]},
  T("VI3-03a", (1, "Most picked", "Marketing names still can't misrepresent what the policy is."), (2, "Wrong word", "Twisting is about inducing a lapse or replacement. This is a misleading name."), (3, "Fine print myth", "Accurate fine print doesn't fix a misleading title.")),
  {"type": "predict", "part": "Part 2 · The dividend pitch", "question": "Kyle tells a prospect the line of policies 'has paid 8% dividends every year.' It hasn't. That's:",
   "options": ["Prohibited: misleading statements about past dividends", "Fine, dividends aren't guaranteed anyway", "Fine with an illustration"], "answer": 0,
   "right": "Right. False statements about dividends previously paid are prohibited.", "wrong": "Not quite. False or misleading statements about past dividends are prohibited.", "facts": ["VI3-02"]},
  {"type": "rule", "title": "Twisting and rebating", "paragraphs": [
    "Twisting: misleading representations or incomplete or fraudulent comparisons to induce someone to lapse, surrender, terminate, retain or convert a policy or annuity.",
    "Rebating includes giving a client any part of the agent's, solicitor's or broker's commission as an inducement."],
   "facts": ["VI3-01", "VI3-04"]},
  {"type": "cases", "part": "Part 3 · Harder cases", "cases": [
    P("To close a sale, Kyle offers the client half his commission. That's:", ["An illegal rebate", "Commission splitting", "A marketing allowance"], 0,
      "Right. Any part of the commission, given as an inducement.", "Not quite. Giving a client any part of the commission as an inducement is rebating.", ["VI3-04"]),
    P("Kyle prints 'Certified Senior Advisor' on his card. He made the title up. That's:", ["Prohibited", "Allowed if he works mostly with seniors"], 0,
      "Right. Self-conferred senior designations can't imply special expertise.", "Not quite. A self-conferred or unearned senior designation is prohibited.", ["VI3-55"])]},
  {"type": "check", "item": "VI3-01b"},
  {"type": "check", "item": "VI3-04a"},
  {"type": "wrapup", "story": me("Kyle, call the term policy term, quote only real dividend history, and put your actual title on the card."),
   "client": "A producer must describe the policy, its past dividends and their own role honestly."}]})

save({"id": "VI.3-02-disclosures-and-illustrations", "exam": "nj-life", "topic": "VI.3", "order": 2, "title": "Disclosures and illustrations", "length": "long",
 "facts": ["VI3-30", "VI3-40", "VI3-50", "VI3-51", "VI3-52", "VI3-53", "VI3-54"],
 "storyNumbers": ["10 years", "2030", "one year", "30-day", "2031", "2033", "2035"],
 "blocks": [
  {"type": "story", "title": "Disclosures and illustrations", "paragraphs": [
    "Priya sits down with a couple to present a universal life policy. She has an illustration ready, the Buyer's Guide in her bag, and a pitch: 'After 10 years, the policy's non-guaranteed values can pay the premiums.'"]},
  {"type": "chat", "part": "Part 1 · Before she starts", "lines": [
    {"who": "The husband", "text": "So who exactly are you with?"},
    {"who": "Priya", "me": True, "text": "I should have said that first."}],
   "ask": P("Before starting a life sales presentation, the agent must say:", ["She's acting as a life insurance agent, and the full name of the insurer", "Her commission rate", "Her license number"], 0,
     "Right. Her role and the insurer's full name, up front.", "Not quite. That she's a life insurance agent and the full name of the insurer she represents.", ["VI3-30"])},
  {"type": "rule", "big": "Say who, show what", "paragraphs": [
    "Before the presentation: say you're acting as a life insurance agent and give the insurer's full name.",
    "Failing to deliver a required Buyer's Guide, policy summary or illustration is an omission that misrepresents the policy and can bring Unfair Trade Practices Act penalties.",
    "With an illustration, a producer may not describe using non-guaranteed elements to pay future premiums as a 'vanishing premium.'"],
   "facts": ["VI3-30", "VI3-40", "VI3-50"]},
  {"type": "predict", "part": "Part 2 · The pitch", "question": "Priya's line, 'the non-guaranteed values will make your premium vanish after 10 years.' Allowed?",
   "options": ["No, 'vanishing premium' is prohibited", "Yes, if the illustration shows it", "Yes, if dividends have been strong"], "answer": 0,
   "right": "Right. That description isn't allowed.", "wrong": "Not quite. A producer may not call that plan a 'vanishing premium.'", "facts": ["VI3-50"]},
  T("VI3-53a", (0, "Most picked", "Skipping the illustration is allowed, but it must be certified in writing."), (1, "Made up", "There's no 30-day mailing rule."), (2, "Wrong person", "The commissioner doesn't approve individual sales.")),
  {"type": "rule", "title": "The illustration paper trail", "paragraphs": [
    "If a policy is applied for as illustrated, a signed copy of the illustration goes to the insurer with the application, and a copy to the applicant.",
    "If the policy is issued other than as applied for, a 'Revised Illustration' goes with the policy, signed by the owner and producer no later than delivery.",
    "If no illustration is used, the producer certifies that in writing on the insurer's form.",
    "The insurer keeps signed illustrations and certifications until three years after the policy is no longer in force."],
   "facts": ["VI3-51", "VI3-52", "VI3-53", "VI3-54"]},
  {"type": "cases", "part": "Part 3 · Harder cases", "cases": [
    P("Priya forgets to give the couple the required Buyer's Guide. That's:", ["An omission that misrepresents the policy", "A clerical slip with no consequence"], 0,
      "Right. It can bring Unfair Trade Practices Act penalties.", "Not quite. It's treated as an omission that misrepresents the policy.", ["VI3-40"]),
    P("The couple applies exactly as illustrated. Where does the signed illustration go?", ["To the insurer with the application, with a copy to them", "Kept in Priya's office"], 0,
      "Right. With the application, and a copy to the applicant.", "Not quite. A signed copy goes to the insurer with the application, and a copy to the applicant.", ["VI3-51"]),
    P("Their policy lapses in 2030. The insurer must keep the signed illustration until at least:", ["2033", "2031", "2035"], 0,
      "Right. Three years after it's no longer in force.", "Not quite. Until three years after the policy is no longer in force: 2033.", ["VI3-54"]),
    P("The insurer issues the policy at a higher rating class than applied for. What must come with it?", ["A Revised Illustration, signed by delivery", "Nothing, the original illustration still works"], 0,
      "Right. Signed by the owner and producer no later than delivery.", "Not quite. A Revised Illustration, signed no later than delivery.", ["VI3-52"])]},
  {"type": "check", "item": "VI3-51a"},
  {"type": "check", "item": "VI3-52a"},
  {"type": "wrapup", "story": me("I'm with my insurer as a life insurance agent. Here's your Buyer's Guide. And to be clear: those values aren't guaranteed, so premiums may not stop."),
   "client": "You'll always know who your agent represents, get the Buyer's Guide, and sign any illustration you buy from."}]})

save({"id": "VI.3-03-penalties", "exam": "nj-life", "topic": "VI.3", "order": 3, "title": "When the commissioner steps in", "length": "long",
 "facts": ["VI3-05", "VI3-06", "VI3-07"],
 "storyNumbers": ["$10,000", "$4,000", "$3,000", "$20,000", "$15,000", "two", "four", "three", "$500", "$2,000"],
 "blocks": [
  {"type": "story", "title": "When the commissioner steps in", "paragraphs": [
    "Complaints pile up about an agency's misleading comparisons. The commissioner decides to act. There's a set order to how that happens, and a cap on the fines."]},
  {"type": "chat", "part": "Part 1 · The agency owner asks", "lines": [
    {"who": "Agency owner", "text": "Can they just shut us down tomorrow?"},
    {"who": "You, the agency's compliance lead", "me": True, "text": "Not without charges and a hearing first."}],
   "ask": P("Before ordering someone to stop a prohibited practice, the commissioner serves:", ["A statement of charges and notice of a hearing", "A cease and desist order immediately", "A court complaint"], 0,
     "Right. Charges and a hearing notice first.", "Not quite. A statement of charges and notice of a hearing comes first.", ["VI3-07"])},
  {"type": "rule", "big": "Charges, hearing, order", "paragraphs": [
    "First, the commissioner serves a statement of charges and notice of a hearing.",
    "After finding a violation at the hearing, the commissioner issues an order to cease and desist.",
    "Penalties: up to $1,000 per violation, or up to $5,000 per violation if the person knew or reasonably should have known it was a violation."],
   "facts": ["VI3-07", "VI3-06", "VI3-05"]},
  T("VI3-05a", (0, "Too low", "$500 isn't the cap. It's $1,000 per violation."), (2, "Most picked", "$5,000 is for violations the person knew or should have known about."), (3, "Too high", "$10,000 isn't a per-violation cap here.")),
  {"type": "predict", "part": "Part 2 · Do the math", "question": "A producer knowingly makes two misleading comparisons. The maximum penalty:",
   "options": ["$10,000", "$2,000", "$5,000"], "answer": 0,
   "right": "Right. $5,000 each for knowing violations.", "wrong": "Not quite. Knowing violations: up to $5,000 each, so $10,000.", "facts": ["VI3-05"]},
  {"type": "cases", "part": "Part 3 · Harder cases", "cases": [
    P("Another producer commits four violations without knowing, or having reason to know, they were violations. The maximum:", ["$4,000", "$20,000", "$1,000"], 0,
      "Right. $1,000 each.", "Not quite. Up to $1,000 per violation: $4,000.", ["VI3-05"]),
    P("After the hearing finds a violation, the commissioner issues:", ["An order to cease and desist", "An automatic license revocation"], 0,
      "Right. A cease and desist order.", "Not quite. An order to cease and desist.", ["VI3-06"])]},
  {"type": "numbers", "title": "Penalty caps", "rows": [
    {"value": "$1,000", "label": "Each violation, if the person didn't know", "fact": "VI3-05"},
    {"value": "$5,000", "label": "Each violation, if the person knew or should have known", "fact": "VI3-05"}]},
  {"type": "check", "item": "VI3-05c"},
  {"type": "check", "item": "VI3-07a"},
  {"type": "wrapup", "story": me("They'll serve charges and a hearing notice first. If they find a violation, expect a cease and desist order, and fines up to $5,000 for each knowing violation."),
   "client": "New Jersey can fine producers who mislead clients, and the fines are bigger when they knew better."}]})

# ======================= VI.4 the contract =======================
save({"id": "VI.4-01-the-contract", "exam": "nj-life", "topic": "VI.4", "order": 1, "title": "When the policy breaks the rules", "length": "long",
 "facts": ["VI4-01", "VI4-02", "VI4-03", "VI4-04", "VI4-05"],
 "storyNumbers": ["30 days", "March 1", "April 30", "45 days", "90 days", "March 31"],
 "blocks": [
  {"type": "story", "title": "When the policy breaks the rules", "paragraphs": [
    "Hannah's policy gives her less than New Jersey law requires: its grace period is shorter than the law says. The insurer's form slipped through.",
    "She wants to know whether she's stuck with what's printed."]},
  {"type": "chat", "part": "Part 1 · Hannah asks", "lines": [
    {"who": "Hannah", "text": "It says what it says. Doesn't the contract win?"},
    {"who": "You, her producer", "me": True, "text": "Not when it breaks New Jersey law."}],
   "ask": P("A New Jersey policy that doesn't comply with Title 17B is interpreted:", ["As if it did comply", "As written", "As void"], 0,
     "Right. The law reads into the contract.", "Not quite. It's interpreted as if it complied with Title 17B.", ["VI4-01"])},
  {"type": "rule", "big": "Read as if it complied", "paragraphs": [
    "A policy, application, rider or endorsement delivered in New Jersey that doesn't comply with Title 17B is interpreted as if it did.",
    "That doesn't let the insurer off: it can still be penalized for the violation.",
    "A form filed with the commissioner is deemed approved 60 days after submission unless disapproved in writing within that time."],
   "facts": ["VI4-01", "VI4-03", "VI4-02"]},
  {"type": "predict", "part": "Part 2 · The insurer's position", "question": "Hannah's policy is read as if it complied. Is the insurer off the hook for the violation?",
   "options": ["No, it can still be penalized", "Yes, the fix cures it", "Only if it reissues the policy"], "answer": 0,
   "right": "Right. Reading it as compliant doesn't erase the penalty.", "wrong": "Not quite. The insurer can still be penalized.", "facts": ["VI4-03"]},
  T("VI4-02a", (0, "Too short", "30 days isn't the rule. It's 60."), (1, "Most picked", "45 days is close but wrong. Deemed approved after 60."), (3, "Too long", "90 days is too long. It's 60.")),
  {"type": "rule", "title": "Insurable interest in the contract", "paragraphs": [
    "A policy on another person's life must benefit the insured, the insured's personal representative, or someone with an insurable interest when the contract was made.",
    "A close relative by blood or by law, with a substantial interest engendered by love and affection, has an insurable interest."],
   "facts": ["VI4-04", "VI4-05"]},
  {"type": "cases", "part": "Part 3 · Harder cases", "cases": [
    P("An insurer files a form on March 1 and hears nothing. When is it deemed approved?", ["April 30, after 60 days", "March 31", "Never, without a letter"], 0,
      "Right. 60 days after submission.", "Not quite. 60 days after March 1 is April 30.", ["VI4-02"]),
    P("Hannah wants to insure her adult sister, who has no financial ties to her. Insurable interest?", ["Yes, a close relative with love and affection", "No, she needs a financial interest"], 0,
      "Right. Close relatives qualify through love and affection.", "Not quite. A close relative with a substantial interest of love and affection qualifies.", ["VI4-05"]),
    P("Hannah's husband bought a policy on her and named himself beneficiary. They later divorce. Was the policy valid when made?", ["Yes, the interest existed when the contract was made", "No, the interest must last until death"], 0,
      "Right. Insurable interest is required when the contract is made.", "Not quite. It's measured when the contract was made.", ["VI4-04"]),
    P("Hannah's landlord wants to insure her life. On love and affection alone, does he qualify?", ["No, that's for close relatives", "Yes"], 0,
      "Right. The love-and-affection rule is for close relatives by blood or law.", "Not quite. That rule covers close relatives, not a landlord.", ["VI4-05"])]},
  {"type": "check", "item": "VI4-01a"},
  {"type": "check", "item": "VI4-05a"},
  {"type": "wrapup", "story": me("Hannah, New Jersey reads your policy as if it complied, so you get the full grace period the law requires."),
   "client": "If a policy delivered here gives you less than New Jersey law requires, the law's terms apply anyway."}]})
print("written")
