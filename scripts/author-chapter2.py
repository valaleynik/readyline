"""Chapter II lessons (riders, provisions, exclusions). Run from anywhere; writes into content/.../lessons."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "exams", "nj-life", "lessons")

def P(question, options, answer, right, wrong, facts, setup=None):
    p = {"question": question, "options": options, "answer": answer, "right": right, "wrong": wrong, "facts": facts}
    if setup: p["setup"] = setup
    return p
def me(text): return {"who": "You", "me": True, "text": text}
def save(L):
    json.dump(L, open(os.path.join(D, f"{L['id']}.json"), "w"), indent=2, ensure_ascii=False)

# ======================= II.1 riders =======================
save({"id": "II.1-01-riders", "exam": "nj-life", "topic": "II.1", "order": 1, "title": "Riders: add-ons that change the deal", "length": "short",
 "facts": ["II1-20", "II1-10", "II1-21", "II1-30", "II1-31"], "storyNumbers": ["38"],
 "blocks": [
  {"type": "story", "title": "Riders: add-ons that change the deal", "paragraphs": [
    "Sofia is 38, married, with a son. She's buying a life policy and her agent keeps saying 'you could add a rider for that.'",
    "She wants to know what a rider actually is, and which ones matter for her family."]},
  {"type": "rule", "big": "A rider wins ties", "paragraphs": [
    "A rider attaches to a policy to add, take away or change coverage. If a rider and the original policy disagree, the rider controls.",
    "Waiver of premium: if the insured develops an illness or disability the rider names, the owner can stop paying premiums and the policy stays in force.",
    "Family rider: term insurance on all or certain family members, under the insured's policy."],
   "facts": ["II1-20", "II1-10", "II1-21"]},
  {"type": "predict", "part": "Sofia's question", "question": "Sofia adds a rider covering her husband. If Sofia dies first, what must the form tell her family?",
   "options": ["What happens to her husband's coverage", "Nothing, riders end silently", "Only the new premium"], "answer": 0,
   "right": "Right. The form must describe what happens to the other insured's coverage at the primary insured's death.",
   "wrong": "Not quite. New Jersey requires the form to describe what happens to coverage on the other insured when the primary insured dies.", "facts": ["II1-30"]},
  {"type": "cases", "part": "Two quick cases", "cases": [
    P("Sofia's rider says her husband's coverage ends when she dies. She dies halfway through a paid premium period. The insurer must:", ["Return the unearned premium, or keep the coverage for the paid period", "End it with no refund", "Pay his face amount to her estate"], 0,
      "Right. Either refund the unearned premium or continue coverage for the period paid.", "Not quite. It must return the unearned premium or continue the coverage for the paid period.", ["II1-30"]),
    P("One permitted way to keep her son's child rider going after Sofia dies is:", ["Waiving the premium for it", "Raising it to her face amount", "Making him prove insurability"], 0,
      "Right. Coverage on an other insured can continue by waiver of premium.", "Not quite. It can be continued after the primary insured's death by waiver of premium.", ["II1-31"])]},
  {"type": "check", "item": "II1-20a"},
  {"type": "check", "item": "II1-10a"},
  {"type": "wrapup", "client": "Riders let you shape the policy: keep it going if you're disabled, cover your family under one policy. And where a rider and the policy disagree, the rider wins."}]})

save({"id": "II.1-02-pay-more-buy-more", "exam": "nj-life", "topic": "II.1", "order": 2, "title": "Riders that pay more, or let you buy more", "length": "long",
 "facts": ["II1-11", "II1-12", "II1-22", "II1-01"], "storyNumbers": ["50s", "27", "$200,000", "$400,000", "$600,000", "$100,000", "$300,000", "$150,000", "two or three"],
 "blocks": [
  {"type": "story", "title": "Riders that pay more, or let you buy more", "paragraphs": [
    "Andre is 27, newly married, and his father and grandfather both had heart attacks in their 50s. He can only afford a $200,000 policy right now.",
    "He knows he'll need much more coverage once he has kids, and he's afraid that by then his own heart won't pass an exam."]},
  {"type": "chat", "part": "Part 1 · Andre's worry", "lines": [
    {"who": "Andre", "text": "If I get sick before I can afford more coverage, am I stuck at $200,000 forever?"},
    {"who": "You, his producer", "me": True, "text": "There's a rider built for exactly this."}],
   "ask": P("Which rider protects Andre's ability to buy more later?", ["Guaranteed insurability", "Waiver of premium", "Accidental death benefit"], 0,
     "Right. It suits someone with a family history of serious illness who can't yet afford a larger death benefit.", "Not quite. Guaranteed insurability is the one: buy more later, no medical exam.", ["II1-22"])},
  {"type": "rule", "big": "Buy more later", "paragraphs": [
    "A guaranteed insurability rider lets the owner increase the death benefit at set future times without a medical exam.",
    "The cost of each increase depends on age and the amount added, not on health."],
   "facts": ["II1-12", "II1-22"]},
  {"type": "predict", "part": "Part 2 · Six years later", "title": "Andre is diagnosed with heart disease. Then an option date arrives, and he adds coverage.",
   "question": "His premium for the added coverage is based on:", "options": ["His age and how much he adds", "His new heart diagnosis", "A medical exam on the option date"], "answer": 0,
   "right": "Right. Age and amount, not health. That's the whole point.", "wrong": "Not quite. The cost depends on his age and the amount added, never his health.", "facts": ["II1-12"]},
  {"type": "traps", "item": "II1-12a", "traps": [
    {"option": 1, "tag": "Most picked", "why": "Health doesn't enter into it. That's why the rider exists."},
    {"option": 2, "tag": "Sounds safe", "why": "The added coverage is priced at his age when he buys it, not at the original rate."},
    {"option": 3, "tag": "Backwards", "why": "No medical exam is required on the option dates."}]},
  {"type": "rule", "title": "The rider that pays more", "paragraphs": [
    "An accidental death benefit rider pays more than the policy's death benefit if death is accidental, sometimes two or three times as much: double or triple indemnity.",
    "New Jersey's 2-year incontestable requirement doesn't have to cover disability, accidental death or dismemberment provisions."],
   "facts": ["II1-11", "II1-01"]},
  {"type": "cases", "part": "Part 3 · Do the math", "cases": [
    P("Andre's policy grows to $200,000 with a double indemnity rider. He dies in a covered accident. His wife receives:", ["$200,000", "$400,000", "$600,000"], 1,
      "Right. Double indemnity: twice the death benefit.", "Not quite. Double indemnity pays twice the death benefit: $400,000.", ["II1-11"]),
    P("Which part of a policy does New Jersey's 2-year incontestable rule NOT have to cover?", ["An accidental death and dismemberment rider", "The base death benefit", "The beneficiary designation"], 0,
      "Right. Disability and accidental death or dismemberment provisions are excluded from it.", "Not quite. Disability and accidental death or dismemberment provisions are excluded from the 2-year rule.", ["II1-01"])]},
  {"type": "check", "item": "II1-11a"},
  {"type": "check", "item": "II1-22a"},
  {"type": "wrapup", "story": me("With guaranteed insurability, you can add coverage at set dates later, priced on your age and the amount, even if your health changes."),
   "client": "Guaranteed insurability protects your ability to buy more later. Accidental death riders pay a multiple if death is accidental."}]})

save({"id": "II.1-03-living-benefits", "exam": "nj-life", "topic": "II.1", "order": 3, "title": "Using the death benefit while you're alive", "length": "short",
 "facts": ["II1-13", "II1-14"], "storyNumbers": ["71"],
 "blocks": [
  {"type": "story", "title": "Using the death benefit while you're alive", "paragraphs": [
    "Harold is 71. His policy has two riders his late wife insisted on. Now he's ill and his daughter is asking what they're for."]},
  {"type": "rule", "big": "Living benefits", "paragraphs": [
    "Long-term care rider: lets the insured use part of the death benefit for long-term care, usually triggered when they can't perform certain activities of daily living, like bathing or dressing.",
    "Accelerated death benefit for terminal illness: the money paid out doesn't have to go toward care related to the illness."],
   "facts": ["II1-13", "II1-14"]},
  {"type": "cases", "part": "Harold's daughter asks", "cases": [
    P("When would the long-term care rider usually start paying?", ["When he needs help with daily tasks like bathing or dressing", "When he's diagnosed with any illness", "When he retires"], 0,
      "Right. Inability to perform activities of daily living is the usual trigger.", "Not quite. It's usually triggered when he can't perform certain activities of daily living.", ["II1-13"]),
    P("Harold receives an accelerated death benefit for a terminal illness and wants to take his grandkids on a trip. Allowed?", ["Yes, the money need not go toward care", "No, it's only for medical bills", "Only with the beneficiary's consent"], 0,
      "Right. It doesn't have to be spent on care related to the illness.", "Not quite. Accelerated death benefit money doesn't have to be used for care.", ["II1-14"])]},
  {"type": "check", "item": "II1-13a"},
  {"type": "check", "item": "II1-14a"},
  {"type": "wrapup", "client": "These riders let you use part of the death benefit while you're alive: for long-term care, or for anything at all if you're terminally ill."}]})

save({"id": "II.1-04-annuity-waivers", "exam": "nj-life", "topic": "II.1", "order": 4, "title": "When an annuity waives its surrender charge", "length": "short",
 "facts": ["II1-40", "II1-41", "II1-42", "II1-43"], "storyNumbers": ["64"],
 "blocks": [
  {"type": "story", "title": "When an annuity waives its surrender charge", "paragraphs": [
    "Walter is 64 and owns a deferred annuity still inside its surrender period. It has a nursing home waiver and a terminal illness waiver. His family wants to know when they apply."]},
  {"type": "rule", "big": "Who qualifies", "paragraphs": [
    "A nursing home waiver is limited to confinement of the owner, the annuitant, or the owner's or annuitant's spouse or civil union partner.",
    "A terminal illness waiver can't require the condition to first appear, or be diagnosed, after the contract was issued.",
    "If the insurer wants a second or third medical opinion to confirm terminal illness, it pays for it.",
    "And once a surrender charge is waived, the annuity can't claw it back later."],
   "facts": ["II1-40", "II1-41", "II1-42", "II1-43"]},
  {"type": "cases", "part": "Walter's family asks", "cases": [
    P("Walter's adult son enters a nursing home. Does the waiver apply?", ["No, only owner, annuitant, or their spouse or partner", "Yes, any family member", "Only if he's the beneficiary"], 0,
      "Right. A son isn't on the list.", "Not quite. It's limited to the owner, the annuitant, or their spouse or civil union partner.", ["II1-40"]),
    P("Walter's terminal illness was diagnosed before he bought the annuity. Can the waiver exclude it for that reason?", ["No", "Yes"], 0,
      "Right. The waiver can't require the condition to first appear after issue.", "Not quite. A terminal illness waiver can't require the condition to be diagnosed after the contract was issued.", ["II1-41"]),
    P("The insurer wants a second medical opinion. Who pays?", ["The insurer", "Walter", "They split it"], 0,
      "Right. It's at the insurer's expense.", "Not quite. Any second or third opinion the insurer requires is at its own expense.", ["II1-42"]),
    P("A year after waiving his surrender charge, can the insurer recover it?", ["No", "Yes, if he recovers"], 0,
      "Right. A waived surrender charge can't be recovered later.", "Not quite. The annuity can't later recover a charge it waived.", ["II1-43"])]},
  {"type": "check", "item": "II1-40a"},
  {"type": "wrapup", "client": "Your nursing home and terminal illness waivers let you reach your money without surrender charges. Once a charge is waived, it stays waived."}]})

# ======================= II.2 provisions =======================
save({"id": "II.2-02-contract-and-clock", "exam": "nj-life", "topic": "II.2", "order": 2, "title": "What's in the contract, and the 2-year clock", "length": "long",
 "facts": ["II2-05", "II2-06", "II2-04", "II2-24", "II2-73", "II2-72"], "storyNumbers": ["three years", "18 months", "41", "15 pounds", "1 year", "3 years", "30 days"],
 "blocks": [
  {"type": "story", "title": "What's in the contract, and the 2-year clock", "paragraphs": [
    "When Kevin applied for life insurance at 41, he wrote down a weight 15 pounds lighter than the truth. Nobody noticed.",
    "Three years later, during a routine review, the insurer does."]},
  {"type": "chat", "part": "Part 1 · The letter", "lines": [
    {"who": "Kevin", "text": "They found the weight thing on my application. Can they cancel my policy now?"},
    {"who": "You, his producer", "me": True, "text": "Timing is everything here. Let's check how long it's been in force."}],
   "ask": P("Kevin is alive and the policy has been in force for three years. Can the insurer contest its validity now?", ["No, the 2-year contestable period has passed", "Yes, any misstatement voids a policy", "Yes, within 30 days of finding it"], 0,
     "Right. After 2 years in force during his lifetime, it's incontestable except for nonpayment of premiums.", "Not quite. After 2 years in force during the insured's lifetime, the policy is incontestable except for nonpayment.", ["II2-04"])},
  {"type": "rule", "big": "2 years", "paragraphs": [
    "A policy becomes incontestable, except for nonpayment of premiums, after it's been in force during the insured's lifetime for 2 years from issue.",
    "The entire contract is the policy plus the application, if a copy is attached. Nothing else.",
    "Absent fraud, what the applicant says on the application is a representation, not a warranty."],
   "facts": ["II2-04", "II2-05", "II2-06"]},
  {"type": "predict", "part": "Part 2 · A different client", "title": "Lena's policy was issued 18 months ago. She dies, and the insurer finds a material misrepresentation.",
   "question": "Can the insurer contest it?", "options": ["Yes, 2 years didn't pass in her lifetime", "No, death makes it incontestable", "Only with a court order"], "answer": 0,
   "right": "Right. The clock needs 2 years in force during the insured's lifetime. She died before it ran out.", "wrong": "Not quite. The 2 years must pass during the insured's lifetime. At 18 months, it's still contestable.", "facts": ["II2-04"]},
  {"type": "traps", "item": "II2-04a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "After 2 years in force during his lifetime, the policy can't be contested for misstatements."},
    {"option": 1, "tag": "Half right", "why": "After 2 years in force during his lifetime, even this misstatement can't be used to contest the policy."},
    {"option": 2, "tag": "Made up", "why": "There's no 30-day discovery window. The 2-year clock is what counts."}]},
  {"type": "cases", "part": "Part 3 · Fine print on the contract", "cases": [
    P("Kevin's policy limits lawsuits about it to 1 year after the cause arises. In New Jersey that's:", ["Not allowed: the minimum is 5 years", "Allowed", "Allowed if he signed it"], 0,
      "Right. A policy can't limit the time to sue to less than 5 years.", "Not quite. The limit can't be less than 5 years after the cause of action accrues.", ["II2-24"]),
    P("The title on the policy's face page must state whether it's:", ["Participating or nonparticipating", "Term or permanent", "Fixed or variable"], 0,
      "Right. And it must briefly describe the policy without misleading.", "Not quite. The face-page title must say whether it's participating or nonparticipating.", ["II2-73"]),
    P("The insurer amends Kevin's policy to comply with a new law. Can he refuse the change?", ["Yes, unless refusing would void the contract or break the law", "Never", "Always"], 0,
      "Right. He can refuse, unless noncompliance would void the contract or violate New Jersey or federal law.", "Not quite. He may refuse, unless noncompliance would void the contract or break New Jersey or federal law.", ["II2-72"])]},
  {"type": "check", "item": "II2-04b"},
  {"type": "check", "item": "II2-06a"},
  {"type": "wrapup", "story": me("Kevin, your policy has been in force more than 2 years, so the insurer can't contest it over your application. You're covered."),
   "client": "After 2 years in force while you're alive, your policy can't be challenged over your application, except for unpaid premiums."}]})

save({"id": "II.2-03-misstated-age", "exam": "nj-life", "topic": "II.2", "order": 3, "title": "The wrong age on the application", "length": "short",
 "facts": ["II2-07", "II2-53"], "storyNumbers": ["52", "55", "$100,000", "$88,000"],
 "blocks": [
  {"type": "story", "title": "The wrong age on the application", "paragraphs": [
    "Carol wrote 52 on her application. She was actually 55. No one caught it until her claim."]},
  {"type": "rule", "big": "Adjust, don't cancel", "paragraphs": [
    "If age is misstated, the benefit becomes whatever the premium would have bought at the correct age.",
    "The policy may not say it will be rescinded and premiums refunded. If the true age is outside the ages the insurer issues, it extrapolates a premium and benefit."],
   "facts": ["II2-07", "II2-53"]},
  {"type": "predict", "part": "Carol's claim", "title": "Her $100,000 policy's premium would have bought $88,000 of coverage at 55.",
   "question": "Her beneficiary receives:", "options": ["$88,000", "$100,000", "Nothing, it's misrepresentation", "A refund of premiums"], "answer": 0,
   "right": "Right. What the premium would have bought at the correct age.", "wrong": "Not quite. The benefit is what the premium would have bought at the true age: $88,000.", "facts": ["II2-07"]},
  {"type": "cases", "cases": [
    P("A different insured's true age is above the oldest age the insurer issues. The insurer:", ["Extrapolates a premium and benefit", "Rescinds and refunds", "Pays the full face amount"], 0,
      "Right. Extrapolate, never rescind.", "Not quite. It extrapolates a premium and benefit; rescinding is not allowed.", ["II2-53"])]},
  {"type": "check", "item": "II2-07b"},
  {"type": "check", "item": "II2-53a"},
  {"type": "wrapup", "client": "A wrong age doesn't void your policy. The benefit is adjusted to what your premium would have bought at your real age."}]})

save({"id": "II.2-04-policy-loans", "exam": "nj-life", "topic": "II.2", "order": 4, "title": "Borrowing from your own policy", "length": "long",
 "facts": ["II2-10", "II2-11", "II2-12", "II2-13", "II2-42", "II2-46", "II2-52"], "storyNumbers": ["2 full years", "5"],
 "blocks": [
  {"type": "story", "title": "Borrowing from your own policy", "paragraphs": [
    "Mia's whole life policy has been building cash value. Her car just died, and she'd rather borrow from the policy than a bank.",
    "She's paid 2 full years of premiums so far."]},
  {"type": "chat", "part": "Part 1 · Mia calls", "lines": [
    {"who": "Mia", "text": "I have cash value now. The insurer has to give me a loan if I ask, right?"},
    {"who": "You, her producer", "me": True, "text": "Almost. One more box needs checking."}],
   "ask": P("After 2 full years of premiums, must the insurer offer Mia a policy loan?", ["Not yet: 3 full years' premiums are required", "Yes, as soon as there's cash value", "Only after year 5"], 0,
     "Right. Cash value and 3 full years of premiums paid.", "Not quite. A policy loan must be available once there's cash value and 3 full years' premiums have been paid.", ["II2-10"])},
  {"type": "rule", "big": "Cash value + 3 years", "paragraphs": [
    "A policy loan must be available once the policy has cash value and 3 full years' premiums have been paid. This required loan provision doesn't apply to term insurance.",
    "The insurer may defer a loan for up to 6 months, except a loan to pay a premium to the insurer.",
    "If the loan balance reaches the loan value, the policy ends only after at least 30 days' mailed notice."],
   "facts": ["II2-10", "II2-13", "II2-11", "II2-12"]},
  {"type": "predict", "part": "Part 2 · A year later", "title": "Mia now qualifies and asks for a loan to pay her next premium. The insurer says it will defer the loan for 6 months.",
   "question": "Can it?", "options": ["No, a loan to pay a premium can't be deferred", "Yes, any loan can be deferred 6 months", "Yes, for 30 days"], "answer": 0,
   "right": "Right. The 6-month deferral doesn't apply to a loan that pays a premium to the insurer.", "wrong": "Not quite. Loans to pay a premium to the insurer are the exception to the 6-month deferral.", "facts": ["II2-11"]},
  {"type": "traps", "item": "II2-10b", "traps": [
    {"option": 1, "tag": "Most picked", "why": "Cash value alone isn't enough. 3 full years of premiums must also be paid."},
    {"option": 2, "tag": "Made up", "why": "She doesn't qualify for a required loan yet, so there's no amount owed at all."},
    {"option": 3, "tag": "Too late", "why": "The requirement kicks in after 3 full years, not 5."}]},
  {"type": "rule", "title": "The automatic premium loan", "paragraphs": [
    "An automatic premium loan pays an overdue premium with a policy loan, so the policy doesn't lapse if the loan value is enough. The owner usually has to elect it.",
    "When it's used, the insurer must mail a notice showing the loan amount and interest rate within 30 days after the grace period ends.",
    "And the grace period can't be cut short because the loans have grown too large. It's in addition to the loan protections."],
   "facts": ["II2-42", "II2-46", "II2-52"]},
  {"type": "numbers", "part": "Part 3 · Four loan numbers", "title": "Loan deadlines that sound alike", "rows": [
    {"value": "3 years", "label": "Full premiums paid before a loan must be available", "fact": "II2-10"},
    {"value": "6 months", "label": "Longest the insurer may defer a loan", "fact": "II2-11"},
    {"value": "30 days", "label": "Mailed notice before ending a policy for loans", "fact": "II2-12"},
    {"value": "30 days after grace", "label": "To mail the automatic premium loan notice", "fact": "II2-46"}]},
  {"type": "check", "item": "II2-11a"},
  {"type": "check", "item": "II2-42a"},
  {"type": "wrapup", "story": me("Mia, once you've paid 3 full years and have cash value, the loan is yours to take. Want me to set up the automatic premium loan too?"),
   "client": "You can borrow from a permanent policy's cash value after 3 full years. An automatic premium loan can keep it from lapsing if you miss a payment."}]})

save({"id": "II.2-05-variable-loan-rates", "exam": "nj-life", "topic": "II.2", "order": 5, "title": "When the loan rate can change", "length": "short",
 "facts": ["II2-55", "II2-60", "II2-61", "II2-62"], "storyNumbers": [],
 "blocks": [
  {"type": "story", "title": "When the loan rate can change", "paragraphs": [
    "Some policies charge a variable interest rate on loans. New Jersey puts guardrails on how often it moves and how you hear about it."]},
  {"type": "rule", "big": "Guardrails", "paragraphs": [
    "The rate must be reset no less often than every 12 months, and no more often than every 3 months.",
    "The insurer must give written notice of the initial rate no later than 30 days after a cash loan, and written notice at least 10 days before any increase.",
    "If the rate resets more often than once a year, the policy can't end in a policy year just because the rate changed that year."],
   "facts": ["II2-55", "II2-61", "II2-60", "II2-62"]},
  {"type": "numbers", "title": "Four numbers", "rows": [
    {"value": "12 months", "label": "Longest gap between rate resets", "fact": "II2-55"},
    {"value": "3 months", "label": "Shortest gap between rate resets", "fact": "II2-55"},
    {"value": "10 days", "label": "Notice before a rate increase", "fact": "II2-60"},
    {"value": "30 days", "label": "To give notice of the initial rate after a cash loan", "fact": "II2-61"}]},
  {"type": "check", "item": "II2-60a"},
  {"type": "check", "item": "II2-62a"},
  {"type": "wrapup", "client": "If your loan rate is variable, it can only change on a schedule, and you'll hear about any increase at least 10 days ahead."}]})

save({"id": "II.2-06-lapse-and-reinstatement", "exam": "nj-life", "topic": "II.2", "order": 6, "title": "Lapsed, and wanting it back", "length": "long",
 "facts": ["II2-14", "II2-15", "II2-16", "II2-63", "II2-71", "II3-02"], "storyNumbers": ["14 months", "2 years", "6 months", "1 year", "Six months"],
 "blocks": [
  {"type": "story", "title": "Lapsed, and wanting it back", "paragraphs": [
    "Derek lost his job and let his whole life policy lapse. Now, 14 months later, he's working again and wants it back. Buying new coverage at his age would cost much more."]},
  {"type": "chat", "part": "Part 1 · Derek calls", "lines": [
    {"who": "Derek", "text": "Is it too late? It's been over a year."},
    {"who": "You, his producer", "me": True, "text": "Not necessarily. Reinstatement has a window."}],
   "ask": P("How long does Derek have to reinstate?", ["3 years from the first unpaid premium's due date", "1 year", "6 months"], 0,
     "Right. 3 years, unless it was surrendered for cash, its values ran out, or extended term expired.", "Not quite. It's 3 years from the first unpaid premium's due date.", ["II2-14"])},
  {"type": "rule", "big": "3 years", "paragraphs": [
    "A lapsed policy can be reinstated within 3 years of the first unpaid premium's due date, unless it was surrendered for cash, its values are exhausted, or extended term has expired.",
    "Reinstatement requires a written application, evidence of insurability satisfactory to the insurer, the back premiums, and repaying or reinstating any policy debt, with interest."],
   "facts": ["II2-14", "II2-15"]},
  {"type": "traps", "item": "II2-14a", "traps": [
    {"option": 0, "tag": "Too short", "why": "Six months is far shorter than the law allows. The window is 3 years."},
    {"option": 1, "tag": "Most picked", "why": "A year sounds right, but the window is 3 years from the first unpaid premium's due date."},
    {"option": 2, "tag": "Close", "why": "2 years is the contestable period. Reinstatement gets 3."}]},
  {"type": "predict", "part": "Part 2 · After reinstatement", "question": "Derek's policy is reinstated. How long can the insurer contest it over misstatements in his reinstatement application?",
   "options": ["The same period as after issue, measured from reinstatement", "Not at all", "For the rest of the policy's life"], "answer": 0,
   "right": "Right. A fresh contestable period, limited to the reinstatement statements.", "wrong": "Not quite. The same period as after original issue, counted from reinstatement.", "facts": ["II2-16"]},
  {"type": "cases", "part": "Part 3 · Fine print", "cases": [
    P("Derek's policy has no provision about contestability after reinstatement. Then it's:", ["Incontestable from the reinstatement date", "Contestable forever", "Contestable for 1 year"], 0,
      "Right. Incontestable from reinstatement, and liability limitations are waived.", "Not quite. Without such a provision, it's incontestable from the reinstatement date.", ["II2-71"]),
    P("Can the reinstated policy carry an exclusion?", ["Only one that could have applied at original issue", "Any the insurer wants", "None at all"], 0,
      "Right. The same exclusions that could have applied at issue, effective from reinstatement.", "Not quite. Only exclusions that could have applied at original issue.", ["II3-02"]),
    P("A universal life policy is reinstated after lapsing. What can't the insurer charge?", ["Monthly deductions for the lapse period beyond the grace period", "The grace-period deduction", "Evidence of insurability"], 0,
      "Right. It must offer 3 years to reinstate and can't charge deductions for the default period past the grace period.", "Not quite. It can't charge monthly deductions for the default period beyond the grace period.", ["II2-63"])]},
  {"type": "check", "item": "II2-14a"},
  {"type": "check", "item": "II2-16a"},
  {"type": "wrapup", "story": me("Derek, you're inside the 3-year window. We'll need an application, proof you're insurable, and the back premiums with interest."),
   "client": "A lapsed policy can usually be reinstated within 3 years, often cheaper than buying new coverage at an older age."}]})

save({"id": "II.2-07-nonforfeiture", "exam": "nj-life", "topic": "II.2", "order": 7, "title": "Stop paying, keep something", "length": "long",
 "facts": ["II2-20", "II2-21", "II2-22", "II2-40", "II2-41", "II2-27", "II2-28"], "storyNumbers": ["58", "ten years", "3", "90 days", "6 months", "1 year"],
 "blocks": [
  {"type": "story", "title": "Stop paying, keep something", "paragraphs": [
    "Gloria is 58. She's paid into a whole life policy for ten years and can't keep up the premiums.",
    "She assumes that if she stops paying, she loses everything she put in."]},
  {"type": "chat", "part": "Part 1 · Gloria's fear", "lines": [
    {"who": "Gloria", "text": "Ten years of premiums, and I just walk away with nothing?"},
    {"who": "You, her producer", "me": True, "text": "No. The cash value is yours, and you have three ways to use it."}],
   "ask": P("Gloria wants coverage for life with no more payments, even if smaller. Which option?", ["Reduced paid-up insurance", "Extended term", "Cash surrender"], 0,
     "Right. Reduced paid-up buys a smaller permanent policy, fully paid.", "Not quite. Reduced paid-up uses the cash value to buy a smaller paid-up permanent policy.", ["II2-41"])},
  {"type": "rule", "big": "Three ways out", "paragraphs": [
    "Cash surrender: for ordinary insurance, a cash surrender value must be available once premiums have been paid for at least 3 full years.",
    "Reduced paid-up: the cash value buys a smaller paid-up permanent policy. No more premiums.",
    "Extended term: the cash value buys term insurance; how long it lasts depends on the cash value and the insured's age."],
   "facts": ["II2-22", "II2-41", "II2-40"]},
  {"type": "predict", "part": "Part 2 · Gloria hesitates", "title": "Gloria stops paying and doesn't respond to any notices.",
   "question": "After 60 days with no election, what happens?", "options": ["The paid-up benefit the policy specifies takes effect", "The policy lapses with nothing", "The insurer mails her a check"], "answer": 0,
   "right": "Right. The policy's specified paid-up benefit kicks in automatically.", "wrong": "Not quite. With no election within 60 days, the paid-up benefit specified in the policy takes effect automatically.", "facts": ["II2-21", "II2-20"]},
  {"type": "traps", "item": "II2-41a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "Extended term buys term coverage that runs to a future date. She wants coverage for life."},
    {"option": 1, "tag": "Ends coverage", "why": "Cash surrender ends the coverage. She wants to stay insured."},
    {"option": 2, "tag": "Not nonforfeiture", "why": "An automatic premium loan keeps paying premiums. She wants no more payments."}]},
  {"type": "cases", "part": "Part 3 · Fine print", "cases": [
    P("After a premium default, how long does the owner have to request a paid-up nonforfeiture benefit?", ["60 days after the due date", "30 days", "90 days"], 0,
      "Right. No later than 60 days after the due date of the premium in default.", "Not quite. 60 days after the due date of the unpaid premium.", ["II2-20"]),
    P("Once on a paid-up benefit that started on or after the third anniversary, Gloria surrenders for cash. The insurer must pay within:", ["30 days after a policy anniversary", "6 months", "1 year"], 0,
      "Right. Within 30 days after any policy anniversary.", "Not quite. Within 30 days after any policy anniversary.", ["II2-27"]),
    P("Can the insurer swap in a different paid-up benefit?", ["Yes, if actuarially equivalent with more coverage", "Never", "Yes, with less coverage"], 0,
      "Right. An equivalent alternative giving a greater amount or longer period.", "Not quite. Only an actuarially equivalent one with a greater amount or longer period of coverage.", ["II2-28"])]},
  {"type": "check", "item": "II2-40a"},
  {"type": "check", "item": "II2-21a"},
  {"type": "wrapup", "story": me("Gloria, you don't lose the ten years. Take the cash, keep a smaller policy for life, or keep full coverage for a while as term. If you don't choose within 60 days, the policy picks for you."),
   "client": "Stopping premiums doesn't erase your cash value: you can take it, turn it into smaller lifelong coverage, or buy term with it."}]})

save({"id": "II.2-08-dividends", "exam": "nj-life", "topic": "II.2", "order": 8, "title": "Dividends: what you're owed", "length": "short",
 "facts": ["II2-08", "II2-09", "II2-23", "II2-54"], "storyNumbers": [],
 "blocks": [
  {"type": "story", "title": "Dividends: what you're owed", "paragraphs": [
    "Participating policies can pay dividends. New Jersey sets a few rules about when and how."]},
  {"type": "rule", "big": "Cash is always an option", "paragraphs": [
    "Every participating policy must let the dividend be taken in cash, plus any other options it offers.",
    "Participating ordinary policies must apportion divisible surplus every year, starting no later than the end of the third policy year.",
    "If a policy offers options besides cash, it must say which one applies automatically when the owner doesn't choose.",
    "The owner gets at least 30 days after a dividend is due to elect an option."],
   "facts": ["II2-08", "II2-09", "II2-23", "II2-54"]},
  {"type": "cases", "cases": [
    P("A participating policy offers several dividend options and the owner never picks. The policy must:", ["Name a default option", "Forfeit the dividend", "Let the insurer choose each year"], 0,
      "Right. It must state which option applies automatically.", "Not quite. It must say which option takes effect automatically.", ["II2-23"]),
    P("Annual surplus apportionment must start no later than the end of policy year:", ["Three", "One", "Five"], 0,
      "Right. The third policy year.", "Not quite. No later than the end of the third policy year.", ["II2-09"])]},
  {"type": "check", "item": "II2-08a"},
  {"type": "check", "item": "II2-54a"},
  {"type": "wrapup", "client": "If your policy pays dividends, you can always take them in cash, and you have at least 30 days to choose how."}]})

save({"id": "II.2-09-death-claims", "exam": "nj-life", "topic": "II.2", "order": 9, "title": "Paying the death claim: 45 and 60", "length": "long",
 "facts": ["II2-17", "II2-18", "II2-19", "II2-70"], "storyNumbers": ["May 1", "June 30", "June 15", "May 31", "July 30", "30", "90"],
 "blocks": [
  {"type": "story", "title": "Paying the death claim: 45 and 60", "paragraphs": [
    "Teresa's husband died in April. She sent the insurer the death certificate and claim form, and it arrived May 1. Weeks pass with no word."]},
  {"type": "chat", "part": "Part 1 · Teresa's call", "lines": [
    {"who": "Teresa", "text": "How long can they take? Do they just get to sit on it?"},
    {"who": "You, her producer", "me": True, "text": "No. New Jersey sets two deadlines."}],
   "ask": P("If nothing needs investigating, the claim must be settled within how many days after due proof of death?", ["60", "30", "90"], 0,
     "Right. 60 days after receiving due proof of death, plus any required documents.", "Not quite. 60 days after due proof of death.", ["II2-17", "II2-70"])},
  {"type": "rule", "big": "45 and 60", "paragraphs": [
    "Death claims must be settled within 60 days after the insurer receives due proof of death and any required documents.",
    "If a claim needs more investigation or is denied, the claimant must be told in writing, with the reason, by the 45th day.",
    "Overdue death claims earn interest at the average return of the State of New Jersey Cash Management Fund."],
   "facts": ["II2-17", "II2-70", "II2-18", "II2-19"]},
  {"type": "predict", "part": "Part 2 · Do the date math", "question": "Proof arrived May 1 and there's nothing to investigate. The latest settlement date:",
   "options": ["June 30", "May 31", "June 15", "July 30"], "answer": 0,
   "right": "Right. 60 days from May 1.", "wrong": "Not quite. 60 days from May 1 is June 30.", "facts": ["II2-17"]},
  {"type": "traps", "item": "II2-17a", "traps": [
    {"option": 0, "tag": "Too short", "why": "30 isn't a death claim deadline here. Settlement is due within 60."},
    {"option": 1, "tag": "Most picked", "why": "45 is the deadline to explain a delay or denial in writing, not to pay."},
    {"option": 3, "tag": "Too long", "why": "90 is longer than the law allows. It's 60."}]},
  {"type": "numbers", "part": "Part 3 · Keep them straight", "title": "Two claim deadlines", "rows": [
    {"value": "45th day", "label": "Written notice, with the reason, if investigating or denying", "fact": "II2-18"},
    {"value": "60 days", "label": "Settle the claim after due proof of death", "fact": "II2-17"}],
   "aid": "Memory aid: 45 to explain, 60 to pay."},
  {"type": "check", "item": "II2-17b"},
  {"type": "check", "item": "II2-19a"},
  {"type": "wrapup", "story": me("Teresa, they must pay by June 30, or tell you in writing by the 45th day why they're investigating. If they pay late, they owe interest."),
   "client": "Insurers have 60 days to pay a death claim after getting the proof, and must explain any delay in writing by day 45."}]})

save({"id": "II.2-10-settlement-options", "exam": "nj-life", "topic": "II.2", "order": 10, "title": "$200,000 doesn't have to come as one check", "length": "short",
 "facts": ["II2-43", "II2-44", "II2-45", "II2-25", "II2-26", "II2-74", "II2-75"], "storyNumbers": ["$200,000", "70", "10 years"],
 "blocks": [
  {"type": "story", "title": "$200,000 doesn't have to come as one check", "paragraphs": [
    "When an insured dies, the beneficiary can take a lump sum or have the insurer pay it out over time. Those choices are called settlement options."]},
  {"type": "rule", "big": "Four options", "paragraphs": [
    "Interest only: the insurer keeps the proceeds and pays the interest.",
    "Fixed period: paid out over a set number of months or years. Fixed amount: a set amount each period.",
    "Life income: payments for the beneficiary's lifetime.",
    "Every beneficiary gets easy-to-understand information on all the options, along with the claim form."],
   "facts": ["II2-43", "II2-44", "II2-45", "II2-75"]},
  {"type": "cases", "part": "Match the beneficiary", "cases": [
    P("A 70-year-old widow wants payments she can't outlive.", ["Life income", "Fixed period", "Interest only"], 0,
      "Right. Life income pays for her lifetime.", "Not quite. Life income pays for the beneficiary's lifetime.", ["II2-45"]),
    P("A son wants equal payments for exactly 10 years.", ["Fixed period", "Fixed amount", "Life income"], 0,
      "Right. The time is fixed.", "Not quite. A set number of years is the fixed period option.", ["II2-44"]),
    P("The insured never picked an option, and the beneficiary wants payments over time. Allowed?", ["Yes, by agreement with the insurer", "No, it must be a lump sum"], 0,
      "Right. The insurer may hold the proceeds under an agreement with the beneficiaries. It doesn't have to keep them separate from its general assets.", "Not quite. The insurer and beneficiary can agree to it, and the funds may sit in its general assets.", ["II2-25", "II2-26"])]},
  {"type": "rule", "title": "Retained asset accounts", "paragraphs": [
    "Some insurers put proceeds in an account with a checkbook. Those funds aren't FDIC insured; they're backed by the state guaranty associations, and the beneficiary can withdraw everything with one draft at any time."],
   "facts": ["II2-74"]},
  {"type": "check", "item": "II2-43a"},
  {"type": "check", "item": "II2-74a"},
  {"type": "wrapup", "client": "You can take the benefit as one check, or have it paid as interest, over a set time, in set amounts, or for life."}]})

save({"id": "II.2-11-universal-life-fine-print", "exam": "nj-life", "topic": "II.2", "order": 11, "title": "Paying premiums: universal life and other fine print", "length": "short",
 "facts": ["II2-51", "II2-64", "II2-65"], "storyNumbers": [],
 "blocks": [
  {"type": "story", "title": "Paying premiums: universal life and other fine print", "paragraphs": [
    "Universal life doesn't have a fixed premium due date, so its grace period works differently. A few payment rules apply to every policy, too."]},
  {"type": "rule", "big": "30 or 60", "paragraphs": [
    "For account value policies like universal life, the grace period is at least 30 days after the policy value hits zero, or at least 60 days after the first monthly deduction date the value can't cover a full month.",
    "A policy form can't let the insurer arbitrarily refuse premium payments.",
    "Premiums may be paid by credit card, and count as paid when the card is billed."],
   "facts": ["II2-51", "II2-64", "II2-65"]},
  {"type": "cases", "cases": [
    P("Can a policy let the insurer refuse premiums whenever it likes?", ["No", "Yes"], 0,
      "Right. Arbitrary refusal isn't allowed.", "Not quite. A form may not let the insurer arbitrarily refuse premiums.", ["II2-64"]),
    P("A premium paid by credit card counts as paid:", ["When the card is billed", "When the statement is paid", "Next policy anniversary"], 0,
      "Right. When the credit card facility is billed.", "Not quite. It counts as paid when the card is billed.", ["II2-65"])]},
  {"type": "check", "item": "II2-51a"},
  {"type": "wrapup", "client": "With universal life, the grace period starts when the account can't cover the charges. You'll get at least 30 days."}]})

# ======================= II.3 exclusions =======================
save({"id": "II.3-01-suicide-and-contest", "exam": "nj-life", "topic": "II.3", "order": 1, "title": "Suicide, and when the clock starts", "length": "long",
 "facts": ["II3-10", "II3-11", "II3-20", "II3-21", "II3-22", "II3-23", "II3-01"], "storyNumbers": ["14 months", "$300,000", "three years", "March 1", "March 20", "$250,000", "$400,000", "$150,000", "18 months", "8 months", "Five years"],
 "blocks": [
  {"type": "story", "title": "Suicide, and when the clock starts", "paragraphs": [
    "This lesson covers suicide. It's on the exam because policies treat it differently in the first years, and producers have to explain it to grieving families.",
    "A $300,000 policy with a standard two-year suicide clause. The insured dies by suicide 14 months after issue."]},
  {"type": "chat", "part": "Part 1 · The beneficiary asks", "lines": [
    {"who": "Beneficiary", "text": "Will the policy pay anything?"},
    {"who": "You, the producer", "me": True, "text": "It will pay something. Let me explain what."}],
   "ask": P("Within the first two years, a typical suicide clause pays:", ["The premiums paid, instead of the death benefit", "The full $300,000", "Nothing"], 0,
     "Right. Premiums are returned instead of the death benefit.", "Not quite. Within the first two years the insurer pays back the premiums instead of the death benefit.", ["II3-10"])},
  {"type": "rule", "big": "Two years", "paragraphs": [
    "A typical suicide clause: death by suicide within the first two years returns the premiums instead of the death benefit. After that period, suicide is covered like any other death.",
    "The incontestable and suicide periods start on the earliest of the issue date, the policy date or any other effective date, unless the date was backdated to save age."],
   "facts": ["II3-10", "II3-11", "II3-20"]},
  {"type": "predict", "part": "Part 2 · When does the clock start?", "title": "A policy shows a policy date of March 1 and an issue date of March 20, with no backdating to save age.",
   "question": "The suicide and incontestable periods start:", "options": ["March 1, the earlier date", "March 20, the issue date", "When it's delivered"], "answer": 0,
   "right": "Right. The earliest of the dates.", "wrong": "Not quite. They start on the earliest date: March 1.", "facts": ["II3-20"]},
  {"type": "traps", "item": "II3-10a", "traps": [
    {"option": 1, "tag": "Most picked", "why": "The full benefit applies after the two-year period. At 14 months, premiums are returned instead."},
    {"option": 2, "tag": "Too harsh", "why": "The clause doesn't leave the family with nothing. Premiums come back."},
    {"option": 3, "tag": "Made up", "why": "There's no half-benefit rule. It's the premiums paid."}]},
  {"type": "cases", "part": "Part 3 · Changes to the policy", "cases": [
    P("Five years after issue, the owner raises the face from $250,000 to $400,000 after a new exam. The insurer may contest:", ["The $150,000 increase, for up to two years", "The full $400,000", "Nothing"], 0,
      "Right. Up to two more years, limited to the increase.", "Not quite. It may contest only the increase, for up to two years.", ["II3-21"]),
    P("A cost-of-living rider raises the face amount with no new evidence. The increase:", ["Isn't contestable", "Starts a new two-year period"], 0,
      "Right. No new evidence, no new right to contest.", "Not quite. Without new evidence of insurability, there's no new right to contest.", ["II3-22"]),
    P("Term issued 18 months ago is converted to whole life, same face. The insured dies by suicide 8 months later. The suicide period:", ["Runs from the original policy's issue date", "Restarts with the new policy"], 0,
      "Right. With no increase in the amount at risk, it runs from the original issue date.", "Not quite. It runs from the original policy's issue date.", ["II3-23"]),
    P("The policy excludes death while piloting a private plane. Five years in, the insured dies piloting. Can the insurer deny it?", ["Yes, under the exclusion", "No, it's incontestable now"], 0,
      "Right. Incontestability bars contests of validity, not exclusions.", "Not quite. The incontestable clause doesn't stop the insurer from relying on exclusions.", ["II3-01"])]},
  {"type": "check", "item": "II3-21a"},
  {"type": "check", "item": "II3-23a"},
  {"type": "wrapup", "story": me("Within the first two years, the policy returns the premiums paid. I'll help you file for that, and I'm sorry for your loss."),
   "client": "A suicide clause applies only in the early years. After that period, suicide is covered like any other death."}]})

save({"id": "II.3-02-war-and-other-exclusions", "exam": "nj-life", "topic": "II.3", "order": 2, "title": "War, aviation and other exclusions", "length": "short",
 "facts": ["II3-30", "II3-31", "II3-32", "II3-33", "II3-34", "II3-35", "II3-36"], "storyNumbers": ["$9,000", "$12,500", "eight months", "$0"],
 "blocks": [
  {"type": "story", "title": "War, aviation and other exclusions", "paragraphs": [
    "New Jersey allows a few exclusions in individual life policies, and puts limits on each."]},
  {"type": "rule", "big": "Allowed, with limits", "paragraphs": [
    "Aviation, avocation and war risk exclusions are permitted. The owner must be told about them, and a war risk exclusion must be stamped across the face of the policy.",
    "Military war exclusion: death from war while serving, if death happens in service or within six months after service ends.",
    "Civilian war exclusion: only within two years of issue, for death from war outside the home area.",
    "If death comes from an excluded act, the insurer still pays at least the greater of premiums paid or the reserve, adjusted for dividends, loans, withdrawals and surrenders."],
   "facts": ["II3-30", "II3-34", "II3-31", "II3-32", "II3-33"]},
  {"type": "cases", "part": "Apply it", "cases": [
    P("A veteran wounded in combat leaves the service and dies of the wounds eight months later. Can the military war exclusion apply?", ["No, more than six months after service ended", "Yes, the wound happened in service"], 0,
      "Right. The exclusion only reaches deaths within six months after service.", "Not quite. Death came more than six months after service ended.", ["II3-31"]),
    P("Excluded aviation death. Premiums paid $9,000, reserve $12,500, nothing else. Minimum payout?", ["$12,500", "$9,000", "$0"], 0,
      "Right. The greater of premiums paid or the reserve.", "Not quite. At least the greater of premiums paid or the reserve: $12,500.", ["II3-33"]),
    P("Pre-existing condition exclusions in a New Jersey individual life form are allowed for:", ["Disability benefits only", "The death benefit"], 0,
      "Right. Only disability benefits.", "Not quite. They're permitted only for disability benefits.", ["II3-35"])]},
  {"type": "check", "item": "II3-34a"},
  {"type": "check", "item": "II3-36a"},
  {"type": "wrapup", "client": "Your policy may exclude certain risks like war or aviation. You'll be told about any, and even then the insurer pays at least the greater of the premiums you paid or the policy's reserve."}]})
print("written")
