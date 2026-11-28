"""Chapter IV lessons (ownership, group, retirement, business, Social Security, taxes, living benefits, endowments)."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "exams", "nj-life", "lessons")

def P(question, options, answer, right, wrong, facts, setup=None):
    p = {"question": question, "options": options, "answer": answer, "right": right, "wrong": wrong, "facts": facts}
    if setup: p["setup"] = setup
    return p
def me(text): return {"who": "You", "me": True, "text": text}
def save(L):
    json.dump(L, open(os.path.join(D, f"{L['id']}.json"), "w"), indent=2, ensure_ascii=False)

# ======================= IV.1 third-party ownership =======================
save({"id": "IV.1-01-insurable-interest", "exam": "nj-life", "topic": "IV.1", "order": 1, "title": "Who can insure whom", "length": "long",
 "facts": ["IV1-10", "IV1-11", "IV1-12", "IV1-13", "IV1-14"], "storyNumbers": ["52", "18"],
 "blocks": [
  {"type": "story", "title": "Who can insure whom", "paragraphs": [
    "Renee's divorce decree requires her ex-husband, Tom, to pay child support for their son until he's 18.",
    "If Tom died, those payments would stop. Renee wants a policy on Tom's life, and Tom isn't thrilled."]},
  {"type": "chat", "part": "Part 1 · Renee asks", "lines": [
    {"who": "Renee", "text": "We're divorced. Am I even allowed to insure him?"},
    {"who": "You, her producer", "me": True, "text": "The question is whether you'd lose money if he died."}],
   "ask": P("Does Renee have an insurable interest in Tom's life?", ["Yes, she'd suffer a financial loss from his death", "No, the marriage ended", "Only with a court order"], 0,
     "Right. She expects a financial advantage from his continued life and would lose it at his death.", "Not quite. She expects financial advantage from his life and would suffer loss at his death. That's an insurable interest.", ["IV1-10"])},
  {"type": "rule", "big": "Would you lose money?", "paragraphs": [
    "A person has an insurable interest in another's life if he expects financial advantage from that person's continued life and would suffer loss from the death.",
    "Someone liable for supporting a child or former spouse may buy a policy on that child or former spouse."],
   "facts": ["IV1-10", "IV1-11"]},
  {"type": "predict", "part": "Part 2 · Flip it around", "title": "Tom pays support. He wants a policy on Renee, the former spouse he supports.",
   "question": "Can he buy one?", "options": ["Yes, he's liable for her support", "No, only the person receiving support can insure", "No, the marriage ended"], "answer": 0,
   "right": "Right. The person liable for support may insure the child or former spouse.", "wrong": "Not quite. New Jersey lets the person liable for supporting a former spouse buy a policy on her.", "facts": ["IV1-11"]},
  {"type": "traps", "item": "IV1-14a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "Individual annuities aren't on the exempt list. Group coverage is."},
    {"option": 2, "tag": "Sounds old", "why": "Industrial life isn't exempt. Group life, group health, blanket and group annuities are."},
    {"option": 3, "tag": "Sounds special", "why": "Juvenile policies aren't exempt. It's group coverage that is."}]},
  {"type": "cases", "part": "Part 3 · When it goes wrong", "cases": [
    P("A stranger with no insurable interest insures a 52-year-old man and collects when he dies. Who may sue to get the money back?", ["The insured's estate", "The insurer", "The Department of Banking and Insurance"], 0,
      "Right. The insured or his estate may sue to recover those benefits.", "Not quite. The insured, or his estate, may sue to recover them.", ["IV1-12"]),
    P("An applicant falsely claimed to be the insured's business partner, and the insurer had no reason to doubt it. Is the insurer liable for relying on that?", ["No, it may rely on the applicant in good faith", "Yes, it must verify insurable interest itself"], 0,
      "Right. Good-faith reliance protects it, except as the policy provides.", "Not quite. An insurer may rely in good faith on the applicant's statements about insurable interest.", ["IV1-13"])]},
  {"type": "check", "item": "IV1-11a"},
  {"type": "check", "item": "IV1-12a"},
  {"type": "wrapup", "story": me("Renee, you're allowed. You'd lose the support payments if Tom died, so you have an insurable interest in his life."),
   "client": "You can insure someone whose death would cost you money: a spouse, a business partner, or someone you depend on for support."}]})

save({"id": "IV.1-02-assignment", "exam": "nj-life", "topic": "IV.1", "order": 2, "title": "Using a policy as collateral", "length": "short",
 "facts": ["IV1-01", "IV1-02"], "storyNumbers": ["$80,000"],
 "blocks": [
  {"type": "story", "title": "Using a policy as collateral", "paragraphs": [
    "Owen needs an $80,000 business loan. His bank will lend it if he assigns his life policy to the bank as collateral."]},
  {"type": "rule", "big": "Pledge or transfer", "paragraphs": [
    "If the owner alone can change the beneficiary, he may assign the policy by pledge, or by transfer of title, with an assignment he signs alone.",
    "After an assignment, the insurer may deal with the assignee as owner or pledgee until it receives written notice at its home office that the assignment has ended."],
   "facts": ["IV1-02", "IV1-01"]},
  {"type": "cases", "cases": [
    P("Owen pays off the loan but never tells the insurer. Who can the insurer still deal with under the assignment?", ["The bank", "Owen only", "Neither, until a court decides"], 0,
      "Right. Until written notice reaches its home office, it may deal with the bank.", "Not quite. Until it gets written notice at its home office, the insurer may keep dealing with the bank.", ["IV1-01"]),
    P("Does Owen need his beneficiary's consent to assign the policy, if he alone can change the beneficiary?", ["No, he can sign the assignment alone", "Yes, always"], 0,
      "Right. An assignment executed by the owner alone works.", "Not quite. If he alone can change the beneficiary, he can assign the policy alone.", ["IV1-02"])]},
  {"type": "check", "item": "IV1-01a"},
  {"type": "check", "item": "IV1-02a"},
  {"type": "wrapup", "client": "You can pledge your policy as collateral for a loan. When it's paid off, notify the insurer in writing so it stops dealing with the lender."}]})

# ======================= IV.2 group life =======================
save({"id": "IV.2-01-group-term-tax", "exam": "nj-life", "topic": "IV.2", "order": 1, "title": "Group term life and the $50,000 line", "length": "long",
 "facts": ["IV2-01", "IV2-02", "IV2-03", "IV2-04", "IV2-05"], "storyNumbers": ["$120,000", "$70,000", "$200", "$40", "$160", "$0"],
 "blocks": [
  {"type": "story", "title": "Group term life and the $50,000 line", "paragraphs": [
    "Priya's employer gives her $120,000 of group term life insurance. She's surprised to see a line for it on her pay stub, listed as income.",
    "She never received any money for it."]},
  {"type": "chat", "part": "Part 1 · Priya asks", "lines": [
    {"who": "Priya", "text": "Why am I taxed on insurance I didn't even buy?"},
    {"who": "You, her producer", "me": True, "text": "Only on part of it. There's a line at $50,000."}],
   "ask": P("Which part of Priya's coverage creates taxable income?", ["The cost of coverage above $50,000", "All $120,000 of it", "None, employer coverage is tax-free"], 0,
     "Right. The cost of the $70,000 above $50,000.", "Not quite. The cost of employer group term coverage above $50,000 is taxable.", ["IV2-01"])},
  {"type": "rule", "big": "$50,000", "paragraphs": [
    "The cost of employer-provided group term coverage above $50,000 is taxable income to the employee.",
    "That cost comes from IRS uniform premium tables in 5-year age brackets, not the employer's actual premium.",
    "Whatever the employee paid toward the coverage reduces the taxable amount."],
   "facts": ["IV2-01", "IV2-03", "IV2-02"]},
  {"type": "predict", "part": "Part 2 · Do the math", "title": "The IRS table cost of Priya's $70,000 of excess coverage is $200 for the year. She paid $40 toward it through payroll.",
   "question": "Her taxable amount:", "options": ["$160", "$200", "$40", "$0"], "answer": 0,
   "right": "Right. $200 table cost minus the $40 she paid.", "wrong": "Not quite. Subtract what she paid: $200 minus $40 is $160.", "facts": ["IV2-02"]},
  {"type": "traps", "item": "IV2-05a", "traps": [
    {"option": 1, "tag": "Most picked", "why": "Normally right. But with a charity as sole beneficiary all year, the rule doesn't apply."},
    {"option": 2, "tag": "Too much", "why": "Even without the charity, the first $50,000 is never taxed."},
    {"option": 3, "tag": "Made up", "why": "There's no half-cost rule. With a charity as sole beneficiary all year, none of it is taxable."}]},
  {"type": "cases", "part": "Part 3 · Exceptions", "cases": [
    P("Priya names a qualified charity as her sole beneficiary for the entire year. Her taxable amount:", ["$0", "$160", "$200"], 0,
      "Right. The imputed-income rule doesn't apply for that period.", "Not quite. With a charity as sole beneficiary all year, none of it is taxable.", ["IV2-05"]),
    P("An employer's plan favors key employees. What do key employees lose?", ["The $50,000 exclusion", "Their coverage", "Nothing"], 0,
      "Right. Discrimination costs key employees the exclusion.", "Not quite. Key employees lose the $50,000 exclusion.", ["IV2-04"])]},
  {"type": "check", "item": "IV2-02a"},
  {"type": "check", "item": "IV2-03a"},
  {"type": "wrapup", "story": me("Priya, you're only taxed on the cost of the coverage above $50,000, from an IRS table, minus anything you paid."),
   "client": "Employer group term life is tax-free up to $50,000. Above that, a small amount shows up as income on your pay stub."}]})

# ======================= IV.3 retirement plans =======================
save({"id": "IV.3-01-retirement-withdrawals", "exam": "nj-life", "topic": "IV.3", "order": 1, "title": "Taking retirement money early", "length": "long",
 "facts": ["IV3-01", "IV3-02", "IV3-03", "IV3-04", "IV3-05"], "storyNumbers": ["56", "57", "61", "four years", "$30,000", "$3,000", "60", "401(k)", "62", "65"],
 "blocks": [
  {"type": "story", "title": "Taking retirement money early", "paragraphs": [
    "Luis is 56. He just left his job and wants $30,000 from that employer's 401(k) to start a business.",
    "His brother told him anything taken before 59½ gets hit with a penalty."]},
  {"type": "chat", "part": "Part 1 · Luis asks", "lines": [
    {"who": "Luis", "text": "Is my brother right? Do I lose an extra $3,000?"},
    {"who": "You, his producer", "me": True, "text": "Usually. But you left the job after 55, so there's an exception."}],
   "ask": P("Does the 10% early distribution tax apply to Luis?", ["No, he separated from service after reaching 55", "Yes, he's under 59½", "Yes, unless he rolls it over"], 0,
     "Right. Separating from service after 55 is an exception.", "Not quite. It doesn't apply to an employee who separates from service after reaching 55.", ["IV3-03"])},
  {"type": "rule", "big": "10%", "paragraphs": [
    "A distribution from a qualified plan before an exception applies is subject to a 10% additional tax on the taxable portion.",
    "Exceptions include distributions on or after age 59½, and an employee who separates from service after reaching 55."],
   "facts": ["IV3-01", "IV3-02", "IV3-03"]},
  {"type": "traps", "item": "IV3-02a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "55 only works if she leaves the job. She's still working there, so it's 59½."},
    {"option": 2, "tag": "Wrong age", "why": "62 isn't part of this rule. Still working there, the age is 59½."},
    {"option": 3, "tag": "Too late", "why": "65 isn't the cutoff. 59½ is."}]},
  {"type": "rule", "title": "Roth IRAs and required withdrawals", "paragraphs": [
    "A Roth IRA distribution is qualified, and tax-free, only if it meets a qualifying event such as age 59½ and comes after the 5-taxable-year period starting with the first Roth contribution year.",
    "For people who reach 72 after 2022 and 73 before 2033, required minimum distributions are based on an applicable age of 73."],
   "facts": ["IV3-04", "IV3-05"]},
  {"type": "predict", "part": "Part 2 · Luis's wife", "title": "Carmen opened her first Roth IRA at 57 and withdraws earnings at 61, four years later.",
   "question": "Is the withdrawal qualified?", "options": ["No, the 5-year period hasn't run", "Yes, she's over 59½", "Yes, Roth earnings are always tax-free"], "answer": 0,
   "right": "Right. She needs both: age 59½ and the 5-year period.", "wrong": "Not quite. It needs a qualifying event and the 5-taxable-year period. Four years isn't enough.", "facts": ["IV3-04"]},
  {"type": "numbers", "part": "Part 3 · Ages to keep straight", "title": "Retirement ages", "rows": [
    {"value": "55", "label": "Leave the job after this age: no 10% tax on that plan", "fact": "IV3-03"},
    {"value": "59½", "label": "No 10% tax from here on", "fact": "IV3-02"},
    {"value": "5 years", "label": "Roth IRA period before earnings come out qualified", "fact": "IV3-04"},
    {"value": "73", "label": "Applicable age for required minimum distributions", "fact": "IV3-05"}]},
  {"type": "check", "item": "IV3-03a"},
  {"type": "check", "item": "IV3-04a"},
  {"type": "wrapup", "story": me("Luis, because you left after 55, that withdrawal skips the 10% penalty."),
   "client": "Taking retirement money before 59½ usually costs an extra 10%, but leaving your job after 55 is one way around it."}]})

# ======================= IV.4 business insurance =======================
save({"id": "IV.4-01-business-insurance", "exam": "nj-life", "topic": "IV.4", "order": 1, "title": "When a company insures its people", "length": "long",
 "facts": ["IV4-01", "IV4-02", "IV4-10", "IV4-11", "IV4-12", "IV4-13"], "storyNumbers": ["$1 million", "two years", "8 months", "30 days"],
 "blocks": [
  {"type": "story", "title": "When a company insures its people", "paragraphs": [
    "Hartwell Tools wants a $1 million policy on its head engineer, Sam. If he died, projects would stall and the company would lose money.",
    "The owner also wants policies to buy back a shareholder's stock if one dies."]},
  {"type": "chat", "part": "Part 1 · The owner asks", "lines": [
    {"who": "Owner", "text": "Can a company even own insurance on an employee?"},
    {"who": "You, the producer", "me": True, "text": "Yes, if his death would cost the company money."}],
   "ask": P("A corporation has an insurable interest in:", ["Directors, officers, employees and others whose death could cause it loss", "Only its owners", "No one, only people can"], 0,
     "Right. Anyone whose death or disability might cause it financial loss.", "Not quite. It has an insurable interest in directors, officers, employees and others whose death or disability could cause it financial loss.", ["IV4-01"])},
  {"type": "rule", "big": "Notice before issue", "paragraphs": [
    "A corporation has an insurable interest in its directors, officers and employees, and in a shareholder's life to carry out an agreement to buy back the shares at death or disability.",
    "For employer-owned life insurance, the employee's written notice and consent must come before the contract is issued.",
    "The notice must tell the employee the maximum face amount he could be insured for."],
   "facts": ["IV4-01", "IV4-02", "IV4-12", "IV4-13"]},
  {"type": "predict", "part": "Part 2 · The tax on the payout", "title": "Without an exception, how much of the death proceeds can Hartwell receive tax-free?",
   "question": "Tax-free amount:", "options": ["Only the premiums and other amounts it paid", "All of it", "None of it"], "answer": 0,
   "right": "Right. Absent an exception, the exclusion is capped at what the employer paid in.", "wrong": "Not quite. Absent an exception, it's limited to the premiums and other amounts the employer paid.", "facts": ["IV4-10"]},
  {"type": "traps", "item": "IV4-11a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "That's the rule without an exception. Death while employed, with notice and consent, is the exception."},
    {"option": 1, "tag": "Myth", "why": "A company being the beneficiary doesn't make proceeds taxable when the exception applies."},
    {"option": 2, "tag": "Made up", "why": "There's no cash value reduction. The proceeds are fully excluded."}]},
  {"type": "cases", "part": "Part 3 · Sam's story", "cases": [
    P("Notice and consent were done properly. Sam leaves Hartwell and dies 8 months later. The proceeds:", ["Stay fully excludable: he was an employee within 12 months of death", "Are taxable above premiums paid", "Are fully taxable"], 0,
      "Right. Employment at any time in the 12 months before death keeps the exclusion.", "Not quite. He was an employee within the 12 months before death, so they stay fully excludable.", ["IV4-11"]),
    P("Hartwell gets Sam's consent 30 days after the policy is issued. Is that in time?", ["No, it must come before issue", "Yes"], 0,
      "Right. Notice and consent must be obtained before the contract is issued.", "Not quite. Notice and consent must come before the contract is issued.", ["IV4-12"])]},
  {"type": "check", "item": "IV4-10a"},
  {"type": "check", "item": "IV4-13a"},
  {"type": "wrapup", "story": me("Before we issue Sam's policy, he needs written notice, including the maximum face amount, and he has to consent in writing."),
   "client": "Your company can insure key people. Get the employee's written consent before the policy is issued, or the payout can become taxable."}]})

# ======================= IV.5 Social Security =======================
save({"id": "IV.5-01-social-security", "exam": "nj-life", "topic": "IV.5", "order": 1, "title": "Social Security: insured status and ages", "length": "short",
 "facts": ["IV5-01", "IV5-02", "IV5-03", "IV5-04"], "storyNumbers": ["2027", "65", "66"],
 "blocks": [
  {"type": "story", "title": "Social Security: insured status and ages", "paragraphs": [
    "Social Security fills part of a family's need when a worker dies or retires. Producers plan around it, so the exam tests a few numbers."]},
  {"type": "rule", "big": "40 quarters", "paragraphs": [
    "A worker with 40 quarters of coverage is fully insured.",
    "A worker is currently insured with at least 6 quarters of coverage in the 13-quarter period ending with the quarter of death or entitlement.",
    "Early retirement age is 62 for a worker's own benefit, and 60 for a widow's or widower's benefit. For anyone who reaches 62 after 2021, full retirement age is 67."],
   "facts": ["IV5-01", "IV5-02", "IV5-04", "IV5-03"]},
  {"type": "numbers", "title": "Four numbers", "rows": [
    {"value": "40 quarters", "label": "Fully insured", "fact": "IV5-01"},
    {"value": "6 of 13 quarters", "label": "Currently insured", "fact": "IV5-02"},
    {"value": "62", "label": "Earliest retirement benefit on your own record", "fact": "IV5-04"},
    {"value": "67", "label": "Full retirement age, reaching 62 after 2021", "fact": "IV5-03"}]},
  {"type": "cases", "cases": [
    P("A worker reaches 62 in 2027. Her full retirement age:", ["67", "66", "65"], 0,
      "Right. Reaching 62 after 2021 means 67.", "Not quite. For anyone who reaches 62 after 2021, it's 67.", ["IV5-03"]),
    P("A widow wants survivor benefits as early as possible. Earliest age:", ["60", "62", "65"], 0,
      "Right. 60 for a widow's or widower's benefit.", "Not quite. It's 60 for a widow's or widower's benefit.", ["IV5-04"])]},
  {"type": "check", "item": "IV5-01a"},
  {"type": "check", "item": "IV5-02a"},
  {"type": "wrapup", "client": "Social Security can cover part of your family's needs. Full retirement age is 67 for anyone reaching 62 after 2021."}]})

# ======================= IV.6 taxes =======================
save({"id": "IV.6-01-death-benefit-taxes", "exam": "nj-life", "topic": "IV.6", "order": 1, "title": "Is the death benefit taxed?", "length": "long",
 "facts": ["IV6-01", "IV6-02", "IV6-09"], "storyNumbers": ["$250,000", "$400,000", "$50,000", "$30,000", "$80,000", "$320,000", "$2,400", "$0", "7.5%"],
 "blocks": [
  {"type": "story", "title": "Is the death benefit taxed?", "paragraphs": [
    "Angela just received $250,000 from her late father's life policy. She's bracing for a huge tax bill."]},
  {"type": "chat", "part": "Part 1 · Angela asks", "lines": [
    {"who": "Angela", "text": "How much of this goes to the IRS?"},
    {"who": "You, her producer", "me": True, "text": "Probably none of it."}],
   "ask": P("Life insurance paid because of the insured's death is generally:", ["Excluded from gross income", "Taxable as ordinary income", "Taxable above the premiums paid"], 0,
     "Right. It's generally income tax-free.", "Not quite. Proceeds paid by reason of death are generally excluded from gross income.", ["IV6-01"])},
  {"type": "rule", "big": "Generally tax-free", "paragraphs": [
    "Proceeds paid by reason of the insured's death are generally excluded from gross income.",
    "The big exception: if a policy was transferred for valuable consideration, the exclusion is limited to what the buyer paid plus the premiums he paid afterward.",
    "And premiums aren't deductible if the taxpayer is directly or indirectly a beneficiary."],
   "facts": ["IV6-01", "IV6-02", "IV6-09"]},
  {"type": "predict", "part": "Part 2 · A sold policy", "title": "An investor buys a $400,000 policy for $50,000, then pays $30,000 in premiums before the insured dies.",
   "question": "How much is excluded from the investor's income?", "options": ["$80,000", "$400,000", "$50,000", "$0"], "answer": 0,
   "right": "Right. $50,000 paid plus $30,000 in later premiums. The other $320,000 is taxable.", "wrong": "Not quite. Transfer for value: the price paid plus later premiums, $80,000.", "facts": ["IV6-02"]},
  {"type": "traps", "item": "IV6-02a", "traps": [
    {"option": 0, "tag": "Too harsh", "why": "The investor does get to exclude what he put in."},
    {"option": 1, "tag": "Most picked", "why": "Half right. Add the premiums he paid after buying it."},
    {"option": 3, "tag": "Normal rule", "why": "That's the usual exclusion. A transfer for value limits it."}]},
  {"type": "cases", "part": "Part 3 · Premiums", "cases": [
    P("Angela pays $2,400 a year on a policy on her own life for her kids. Deductible?", ["No", "Yes", "Only above 7.5% of income"], 0,
      "Right. Not when she's directly or indirectly a beneficiary.", "Not quite. No deduction when the taxpayer is directly or indirectly a beneficiary.", ["IV6-09"])]},
  {"type": "check", "item": "IV6-01a"},
  {"type": "check", "item": "IV6-09a"},
  {"type": "wrapup", "story": me("Angela, the $250,000 is generally not income to you. No income tax on it."),
   "client": "Death benefits are generally income tax-free. The main exception is a policy that was sold to someone else."}]})

save({"id": "IV.6-02-exchanges-and-mecs", "exam": "nj-life", "topic": "IV.6", "order": 2, "title": "Swapping policies, and overfunding them", "length": "long",
 "facts": ["IV6-03", "IV6-04", "IV6-07", "IV6-08"], "storyNumbers": ["20-year", "2026", "1035"],
 "blocks": [
  {"type": "story", "title": "Swapping policies, and overfunding them", "paragraphs": [
    "Walt has an old life policy with a lot of gain in it. He wants to swap it for a newer product without paying tax on the gain.",
    "Section 1035 says which swaps are allowed."]},
  {"type": "chat", "part": "Part 1 · Walt's options", "lines": [
    {"who": "Walt", "text": "Can I trade my life policy for an annuity without a tax bill?"},
    {"who": "You, his producer", "me": True, "text": "Yes. Going the other way is where people get caught."}],
   "ask": P("A life insurance policy can be exchanged tax-free for:", ["Life, an endowment, an annuity or qualified long-term care", "An annuity only", "Anything the insurer offers"], 0,
     "Right. All four.", "Not quite. Life can go to life, an endowment, an annuity or a qualified long-term care contract.", ["IV6-03"])},
  {"type": "rule", "big": "Life can go anywhere. Annuities can't.", "paragraphs": [
    "Exchanging life insurance for another life contract, an endowment, an annuity or a qualified long-term care contract recognizes no gain or loss.",
    "An annuity can be exchanged tax-free only for another annuity or a qualified long-term care contract."],
   "facts": ["IV6-03", "IV6-04"]},
  {"type": "traps", "item": "IV6-04b", "traps": [
    {"option": 1, "tag": "Qualifies", "why": "Life for life is allowed."},
    {"option": 2, "tag": "Most picked", "why": "Life for an annuity is allowed. It's the reverse that isn't."},
    {"option": 3, "tag": "Qualifies", "why": "Annuity for annuity is allowed."}]},
  {"type": "rule", "title": "Modified endowment contracts", "paragraphs": [
    "A contract entered into on or after June 21, 1988 that fails the 7-pay test is a modified endowment contract.",
    "A contract received in exchange for a modified endowment contract is also one."],
   "facts": ["IV6-07", "IV6-08"]},
  {"type": "cases", "part": "Part 2 · More swaps", "cases": [
    P("Walt's wife wants to exchange her annuity for a 20-year term policy, tax-free. Allowed?", ["No, an annuity can only go to an annuity or qualified long-term care", "Yes"], 0,
      "Right. Annuities can't move into life insurance tax-free.", "Not quite. An annuity can only be exchanged for another annuity or a qualified long-term care contract.", ["IV6-04"]),
    P("A policy issued in 2026 fails the 7-pay test. It's:", ["A modified endowment contract", "Still regular life insurance", "An annuity"], 0,
      "Right. Failing the 7-pay test makes it a MEC.", "Not quite. A contract failing the 7-pay test is a modified endowment contract.", ["IV6-07"]),
    P("Walt exchanges a MEC for a new policy that would pass the 7-pay test. The new policy is:", ["Still a MEC", "Regular life insurance"], 0,
      "Right. Once a MEC, exchanges stay MECs.", "Not quite. A contract received for a MEC is also a MEC.", ["IV6-08"])]},
  {"type": "check", "item": "IV6-04a"},
  {"type": "check", "item": "IV6-08a"},
  {"type": "wrapup", "story": me("Walt, you can move the life policy into an annuity tax-free. Just know you can't move an annuity back into life insurance."),
   "client": "You can trade a life policy for an annuity without tax, but not the other way around."}]})

save({"id": "IV.6-03-annuity-penalty", "exam": "nj-life", "topic": "IV.6", "order": 3, "title": "The 10% penalty on annuity withdrawals", "length": "short",
 "facts": ["IV6-05", "IV6-06", "IV6-10"], "storyNumbers": ["50", "$15,000", "$6,000", "$600", "$1,500", "$0"],
 "blocks": [
  {"type": "story", "title": "The 10% penalty on annuity withdrawals", "paragraphs": [
    "Deferred annuities are built for retirement. Pull taxable money out too early and there's an extra 10% on top of income tax."]},
  {"type": "rule", "big": "10% of the taxable part", "paragraphs": [
    "A taxable annuity distribution is generally subject to an additional 10% tax on the portion included in gross income.",
    "It doesn't apply on or after age 59½, on or after the holder's death, or when it's attributable to the taxpayer becoming disabled."],
   "facts": ["IV6-05", "IV6-06", "IV6-10"]},
  {"type": "cases", "cases": [
    P("Nora, 50, withdraws $15,000. $6,000 is taxable earnings and no exception applies. Penalty:", ["$600", "$1,500", "$0"], 0,
      "Right. 10% of the $6,000 taxable portion.", "Not quite. 10% of the taxable portion only: $600.", ["IV6-05"]),
    P("Which payment before 59½ skips the penalty?", ["A payment to the beneficiary after the holder's death", "A withdrawal to pay tuition", "A withdrawal during the surrender period"], 0,
      "Right. Death is an exception.", "Not quite. Distributions on or after the holder's death are exempt.", ["IV6-10"])]},
  {"type": "check", "item": "IV6-05a"},
  {"type": "check", "item": "IV6-06b"},
  {"type": "wrapup", "client": "Withdraw annuity earnings before 59½ and you'll usually owe an extra 10% on the taxable part, unless it's for death or disability."}]})

# ======================= IV.7 living benefits =======================
save({"id": "IV.7-01-living-benefits-and-viaticals", "exam": "nj-life", "topic": "IV.7", "order": 1, "title": "Cashing in while alive", "length": "long",
 "facts": ["IV7-01", "IV7-02", "IV7-10", "IV7-20", "IV7-21", "IV7-22"], "storyNumbers": ["$300,000", "$100,000", "$200,000", "12 months", "3"],
 "blocks": [
  {"type": "story", "title": "Cashing in while alive", "paragraphs": [
    "Grace has a $300,000 policy. Her doctors say she likely has about 12 months to live, and she has bills now.",
    "She's heard of two options: taking an accelerated death benefit, or selling the policy."]},
  {"type": "chat", "part": "Part 1 · Grace asks", "lines": [
    {"who": "Grace", "text": "If I take money now, will I owe income tax on it?"},
    {"who": "You, her producer", "me": True, "text": "For someone terminally ill, the law treats it like a death benefit."}],
   "ask": P("An accelerated payment to a terminally ill insured is treated as:", ["Paid by reason of death", "Ordinary income", "A loan"], 0,
     "Right. The same favorable treatment as a death benefit.", "Not quite. It's treated as an amount paid by reason of death.", ["IV7-01"])},
  {"type": "rule", "big": "Treated like a death benefit", "paragraphs": [
    "Amounts received on the life of a terminally ill or chronically ill insured are treated as paid by reason of death.",
    "Accelerated death benefits are paid to the owner during the insured's lifetime and reduce the death benefit otherwise payable.",
    "In New Jersey, the terminal-illness trigger must define a limited life span of no less than 6 months and no more than 24 months, as the policy specifies. Other triggers can include a condition needing extraordinary medical intervention, like a major organ transplant, or permanent institutional confinement."],
   "facts": ["IV7-01", "IV7-02", "IV7-21", "IV7-20", "IV7-22"]},
  {"type": "predict", "part": "Part 2 · Grace takes $100,000", "question": "What happens to her $300,000 death benefit?",
   "options": ["Drops to $200,000", "Stays $300,000", "Drops to the cash value"], "answer": 0,
   "right": "Right. The accelerated amount reduces the death benefit.", "wrong": "Not quite. It's reduced by the amount paid early: $200,000.", "facts": ["IV7-21"]},
  {"type": "traps", "item": "IV7-20a", "traps": [
    {"option": 0, "tag": "Too short", "why": "The shortest a policy can set is 6 months, not 3."},
    {"option": 2, "tag": "Most picked", "why": "Close, but the range is 6 to 24 months."},
    {"option": 3, "tag": "Too long", "why": "The longest is 24 months."}]},
  {"type": "rule", "title": "Selling the policy instead", "paragraphs": [
    "In a viatical settlement, the owner (the viator) sells the policy to a third party, the provider. The provider becomes the owner, pays the premiums and collects the death benefit."],
   "facts": ["IV7-10"]},
  {"type": "cases", "part": "Part 3 · If Grace sells", "cases": [
    P("After a viatical settlement, who pays the premiums?", ["The provider that bought it", "Grace", "Her beneficiary"], 0,
      "Right. The provider becomes the owner and pays.", "Not quite. The provider becomes owner, pays premiums and collects the benefit.", ["IV7-10"])]},
  {"type": "check", "item": "IV7-02a"},
  {"type": "check", "item": "IV7-10a"},
  {"type": "wrapup", "story": me("Grace, an accelerated benefit gets you money now and is treated like a death benefit for taxes. What's left still goes to your family."),
   "client": "If you're terminally or chronically ill, you may be able to use part of your death benefit now, generally with no income tax."}]})

save({"id": "IV.7-02-surrender-or-lien", "exam": "nj-life", "topic": "IV.7", "order": 2, "title": "How the acceleration math works", "length": "long",
 "facts": ["IV7-23", "IV7-24", "IV7-25", "IV7-26"], "storyNumbers": ["$300,000", "$60,000", "$150,000", "50%", "$30,000", "$20,000", "$10,000", "$1,200", "$600", "$0"],
 "blocks": [
  {"type": "story", "title": "How the acceleration math works", "paragraphs": [
    "Victor's policy has a $300,000 death benefit, $60,000 of cash value, and a $20,000 loan. He pays $1,200 a year.",
    "He accelerates $150,000, half the death benefit."]},
  {"type": "chat", "part": "Part 1 · Victor's question", "lines": [
    {"who": "Victor", "text": "What happens to the rest of my policy?"},
    {"who": "You, his producer", "me": True, "text": "It depends on which way the insurer does it. New Jersey allows two."}],
   "ask": P("New Jersey permits accelerated death benefits in which forms?", ["A surrender of the policy or a lien on the death benefits", "A policy loan or dividend advance", "A viatical sale"], 0,
     "Right. Surrender or lien, only those two.", "Not quite. Only a surrender of the policy or a lien on the death benefits.", ["IV7-23"])},
  {"type": "rule", "big": "Same percentage", "paragraphs": [
    "Under the surrender approach, the cash value is reduced by the same percentage as the death benefit.",
    "The premium is reduced proportionately to reflect the insurance still in force.",
    "And the accelerated amount may repay a policy loan only up to the loan times the percentage accelerated."],
   "facts": ["IV7-24", "IV7-26", "IV7-25"]},
  {"type": "predict", "part": "Part 2 · Do the math", "title": "Victor accelerated 50% under the surrender approach.",
   "question": "His remaining cash value:", "options": ["$30,000", "$60,000", "$10,000"], "answer": 0,
   "right": "Right. $60,000 reduced by 50%.", "wrong": "Not quite. Cash value falls by the same 50%: $30,000.", "facts": ["IV7-24"]},
  {"type": "traps", "item": "IV7-23a", "traps": [
    {"option": 1, "tag": "Sounds close", "why": "Loans and dividend advances aren't the permitted forms."},
    {"option": 2, "tag": "Most picked", "why": "A viatical sale is a different transaction entirely."},
    {"option": 3, "tag": "Made up", "why": "Neither of these is a permitted form. It's surrender or lien."}]},
  {"type": "cases", "part": "Part 3 · The rest of the math", "cases": [
    P("Victor has a $20,000 loan. The most of his accelerated amount that may go to repay it:", ["$10,000", "$20,000", "$150,000"], 0,
      "Right. $20,000 times 50%.", "Not quite. The loan times the percentage accelerated: $10,000.", ["IV7-25"]),
    P("His $1,200 yearly premium becomes:", ["$600", "$1,200", "$0"], 0,
      "Right. Reduced in proportion to the coverage left.", "Not quite. It's reduced proportionately: $600.", ["IV7-26"])]},
  {"type": "check", "item": "IV7-24a"},
  {"type": "check", "item": "IV7-25a"},
  {"type": "wrapup", "story": me("Victor, half the policy was surrendered, so half your cash value and half your premium go with it."),
   "client": "If you accelerate part of your death benefit, your cash value and premium shrink by the same percentage."}]})

# ======================= IV.8 endowments =======================
save({"id": "IV.8-01-endowments", "exam": "nj-life", "topic": "IV.8", "order": 1, "title": "Endowments and the tax definition of life insurance", "length": "short",
 "facts": ["IV8-01", "IV8-02", "IV8-03", "IV8-04", "IV8-05"], "storyNumbers": ["65", "121"],
 "blocks": [
  {"type": "story", "title": "Endowments and the tax definition of life insurance", "paragraphs": [
    "An endowment pays out if the insured survives to a stated age. Federal tax law limits how much a contract can look like an investment and still count as life insurance."]},
  {"type": "rule", "big": "Pass the test or pay tax", "paragraphs": [
    "Under New Jersey law, life insurance includes endowment benefits.",
    "For tax purposes, a contract is life insurance only if it meets the cash value accumulation test, or the guideline premium requirements plus the cash value corridor.",
    "For those tests, maturity is deemed no earlier than age 95 and no later than age 100, and an endowment benefit is deemed not to exceed the smallest death benefit payable.",
    "If a contract fails, its income each year is taxed to the policyholder as ordinary income."],
   "facts": ["IV8-05", "IV8-03", "IV8-01", "IV8-02", "IV8-04"]},
  {"type": "cases", "cases": [
    P("A contract designed to mature at 65 is tested. The maturity date is deemed to be:", ["No earlier than age 95", "Age 65", "Age 121"], 0,
      "Right. No earlier than 95, no later than 100.", "Not quite. For the tests, it's deemed no earlier than 95.", ["IV8-01"]),
    P("A contract fails the federal definition. Its yearly growth is taxed:", ["As ordinary income, year by year", "At surrender only", "Not at all"], 0,
      "Right. Each year, as ordinary income.", "Not quite. Income is taxed to the policyholder each year as ordinary income.", ["IV8-04"])]},
  {"type": "check", "item": "IV8-03a"},
  {"type": "check", "item": "IV8-05a"},
  {"type": "wrapup", "client": "To keep life insurance tax advantages, a policy has to pass federal tests. One that fails is taxed on its growth every year."}]})
print("written")
