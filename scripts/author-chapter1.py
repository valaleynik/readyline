import json, os
D = __import__("os").path.join(__import__("os").path.dirname(__file__), "..", "content", "exams", "nj-life", "lessons")
def P(question, options, answer, right, wrong, facts, setup=None):
    p = {"question": question, "options": options, "answer": answer, "right": right, "wrong": wrong, "facts": facts}
    if setup: p["setup"] = setup
    return p
def save(L):
    json.dump(L, open(os.path.join(D, f"{L['id']}.json"), "w"), indent=2, ensure_ascii=False)

# ---------------- I.1 whole life ----------------
save({"id": "I.1-01-coverage-for-life", "exam": "nj-life", "topic": "I.1", "order": 1, "title": "Coverage that never runs out", "length": "short",
 "facts": ["I1-01", "I1-02", "I1-03"], "storyNumbers": ["34", "60", "20-year"],
 "blocks": [
  {"type": "story", "title": "Coverage that never runs out", "paragraphs": [
    "Priya is 34, a nurse in Newark with two kids. She wants life insurance that never expires, no matter how long she lives.",
    "Her agent puts two quotes on the table for the same amount of coverage: term and whole life. The whole life premium is much bigger."]},
  {"type": "rule", "big": "For life", "title": "Whole life, the original permanent policy", "paragraphs": [
    "Whole life covers you for as long as you live, as long as the premiums are paid. You generally pay the same premium for life.",
    "It belongs to the permanent family, along with universal life and variable universal life.",
    "Permanent policies cost more than term because part of each premium goes into a savings element, the cash value."],
   "facts": ["I1-03", "I1-02", "I1-01"]},
  {"type": "predict", "part": "Back to Priya", "title": "Twenty-six years later, Priya turns 60.",
   "question": "Compared with what she paid at 34, her whole life premium is:", "options": ["Generally the same", "Higher, because she's older", "Lower, because the cash value pays part of it"], "answer": 0,
   "right": "Right. Whole life generally keeps the same premium for as long as you live.", "wrong": "Not quite. Whole life generally keeps the same premium for life. Age doesn't raise it.", "facts": ["I1-03"]},
  {"type": "cases", "part": "Two quick ones", "cases": [
    P("Why does Priya's whole life quote cost more than term for the same coverage?", ["It builds cash value", "It pays for a set number of years", "It skips state premium taxes"], 0,
      "Right. The savings element, the cash value, is why permanent costs more.", "Not quite. It costs more because of the savings element: the cash value.", ["I1-01"]),
    P("Which of these is a permanent policy?", ["Level term", "Universal life", "20-year term"], 1,
      "Right. Universal life, variable universal life and whole life are all permanent.", "Not quite. Universal life is permanent, like whole life and variable universal life. Term isn't.", ["I1-02"])]},
  {"type": "check", "item": "I1-03a"},
  {"type": "check", "item": "I1-02a"},
  {"type": "wrapup", "client": "Whole life covers you as long as you live, generally at the same premium. It costs more than term because part of every payment builds cash value."}]})

save({"id": "I.1-02-paying-for-whole-life", "exam": "nj-life", "topic": "I.1", "order": 2, "title": "Pay more now, or a lot more later", "length": "short",
 "facts": ["I1-04", "I1-05"], "storyNumbers": ["35", "$250,000", "85", "30", "70s"],
 "blocks": [
  {"type": "story", "title": "Pay more now, or a lot more later", "paragraphs": [
    "Marcus is 35 and wants $250,000 of coverage until he's 85. His cousin tells him to skip whole life and just keep renewing cheap term every year.",
    "On today's prices, his cousin looks right. Term is a fraction of the cost."]},
  {"type": "rule", "big": "Now vs. later", "paragraphs": [
    "Whole life premiums start several times higher than term for the same coverage. But they're smaller than what you'd eventually pay by renewing term into your later years.",
    "Limited-pay whole life, like 20-pay or paid-up at 65, squeezes the payments into fewer years, so each premium is higher."],
   "facts": ["I1-05", "I1-04"]},
  {"type": "predict", "part": "Marcus in his 70s", "question": "If Marcus keeps renewing term every year, his premiums in his 70s, compared with whole life bought at 35, will most likely be:",
   "options": ["Much higher", "About the same", "Lower"], "answer": 0,
   "right": "Right. Term is cheap early and expensive late. Whole life costs more up front but less than renewing term into later years.",
   "wrong": "Not quite. Renewing term into later years eventually costs more than whole life's level premium.", "facts": ["I1-05"]},
  {"type": "cases", "cases": [
    P("A 30-year-old buys whole life that's paid up at 65 instead of ordinary whole life, same coverage. Each premium is:", ["Higher", "Lower", "The same"], 0,
      "Right. Fewer years of payments means a bigger payment each year.", "Not quite. Paid-up at 65 packs the payments into fewer years, so each one is higher.", ["I1-04"])]},
  {"type": "check", "item": "I1-05a"},
  {"type": "check", "item": "I1-04a"},
  {"type": "wrapup", "client": "Term is cheapest today. If you need coverage into your later years, whole life's higher premium now is smaller than what renewing term would eventually cost."}]})

# ---------------- I.2 interest-sensitive ----------------
save({"id": "I.2-01-variable-life", "exam": "nj-life", "topic": "I.2", "order": 1, "title": "When your cash value rides the market", "length": "long",
 "facts": ["I2-01", "I2-02", "I2-03", "I2-21", "I2-22"], "storyNumbers": ["41", "$300,000", "$50,000", "$350,000", "$250,000", "2 years"],
 "blocks": [
  {"type": "story", "title": "When your cash value rides the market", "paragraphs": [
    "Ellen is 41 and likes to invest. A variable life policy lets her pick mutual-fund options for her cash value, so her insurance and her investing live in one place.",
    "She picks two aggressive stock funds. Then the market has a bad year."]},
  {"type": "chat", "part": "Part 1 · The statement arrives", "lines": [
    {"who": "Ellen", "text": "My cash value is way down. That's not supposed to happen with insurance, right? There must be a floor."},
    {"who": "You, her producer", "me": True, "text": "Let's look at what variable life actually promises."}],
   "ask": P("What can happen to Ellen's money in variable life?", ["A guaranteed minimum protects her", "She could lose money, even what she put in", "The insurer refunds her losses"], 1,
     "Right. She can lose money, including her initial investment. The risk is hers.", "Not quite. In variable life she can lose money, including her initial investment.", ["I2-02"])},
  {"type": "rule", "big": "It moves with the market", "paragraphs": [
    "Variable life is the one whose cash value goes up and down with investments the owner picks, typically mutual funds.",
    "The owner can lose money, including the initial investment.",
    "Fees, expenses and taxes generally make it a poor place for short-term savings."],
   "facts": ["I2-01", "I2-02", "I2-03"]},
  {"type": "predict", "part": "Part 2 · A new idea", "title": "Ellen wants to park money in the policy for 2 years, then use it for a house down payment.",
   "question": "Good fit?", "options": ["Yes, it's flexible", "No, fees, expenses and taxes make it a poor short-term place"], "answer": 1,
   "right": "Right. Variable life generally doesn't suit short-term savings.", "wrong": "Not quite. Substantial fees, expenses and taxes make it a poor short-term savings place.", "facts": ["I2-03"]},
  {"type": "traps", "item": "I2-02a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "Variable life has no guaranteed cash value. It moves with the funds she chose."},
    {"option": 1, "tag": "Sounds fair", "why": "Nobody refunds investment losses. The investment risk belongs to the owner."},
    {"option": 2, "tag": "Half right", "why": "She can lose more than earnings. The initial investment can be lost too."}]},
  {"type": "rule", "title": "Two numbers on every statement", "paragraphs": [
    "Death benefit options: the face amount, the face amount plus the cash value, or the face amount plus the premiums paid.",
    "Net amount at risk: the face amount minus the cash value. It falls as the cash value grows."],
   "facts": ["I2-21", "I2-22"]},
  {"type": "cases", "part": "Part 3 · Ellen's policy", "cases": [
    P("Face amount $300,000, cash value $50,000, and Ellen chose face amount plus cash value. Death benefit today?", ["$250,000", "$300,000", "$350,000"], 2,
      "Right. $300,000 plus $50,000.", "Not quite. With that option, it's face plus cash value: $350,000.", ["I2-21"]),
    P("Same policy with a level death benefit of $300,000. What's the net amount at risk?", ["$50,000", "$250,000", "$350,000"], 1,
      "Right. $300,000 minus $50,000.", "Not quite. Face minus cash value: $250,000.", ["I2-22"])]},
  {"type": "check", "item": "I2-21a"},
  {"type": "check", "item": "I2-22a"},
  {"type": "wrapup", "story": {"who": "You", "me": True, "text": "Your cash value follows the funds you picked, up and down, and losses are possible. If you want this money for a house soon, let's keep it out of the policy."},
   "client": "Variable life gives you investment choice and investment risk. Treat it as long-term money."}]})

save({"id": "I.2-02-universal-life", "exam": "nj-life", "topic": "I.2", "order": 2, "title": "Flexible premiums and the empty tank", "length": "long",
 "facts": ["I2-10", "I2-11", "I2-20", "I2-23", "I2-24"], "storyNumbers": ["46", "$500,000", "$750,000", "three years"],
 "blocks": [
  {"type": "story", "title": "Flexible premiums and the empty tank", "paragraphs": [
    "Tom is 46 and self-employed. Some months are great, some are dry. A fixed premium makes him nervous.",
    "Universal life sounds made for him: pay more in good months, less in slow ones."]},
  {"type": "chat", "part": "Part 1 · The pitch", "lines": [
    {"who": "Tom", "text": "So if I pay nothing for a while, the policy just waits for me?"},
    {"who": "You, his producer", "me": True, "text": "It's flexible. But there's a catch worth understanding first."}],
   "ask": P("What can Tom change in universal life?", ["Premium payments and the face amount", "Only the beneficiary", "Nothing after it's issued"], 0,
     "Right. He can vary premiums and adjust the face amount. Raising it may require proof of insurability.", "Not quite. Universal life lets him vary premiums and adjust the face amount.", ["I2-10"])},
  {"type": "rule", "big": "Flexible, with a fuel gauge", "paragraphs": [
    "The policy has an account value. Premiums and interest go in; the policy's charges come out every month.",
    "If premiums plus interest fall short of the charges, the account value drops. If it keeps dropping, the coverage ends."],
   "facts": ["I2-11", "I2-10"]},
  {"type": "predict", "part": "Part 2 · Three slow years", "title": "Tom pays very little for three years. His payments plus interest don't cover the charges.",
   "question": "If this keeps up, what happens?", "options": ["The account value keeps falling until coverage ends", "The insurer waits until rates recover", "The face amount grows to compensate"], "answer": 0,
   "right": "Right. The shortfall drains the account, and when it's empty the coverage ends.", "wrong": "Not quite. The charges keep coming out, so the account value falls until coverage ends.", "facts": ["I2-11"]},
  {"type": "traps", "item": "I2-11a", "traps": [
    {"option": 0, "tag": "Sounds helpful", "why": "There's no automatic switch to term. The shortfall comes out of the account value."},
    {"option": 1, "tag": "Backwards", "why": "Nothing grows here. The account value shrinks."},
    {"option": 2, "tag": "Wishful", "why": "The charges keep coming. That's exactly why the account value drops."}]},
  {"type": "cases", "part": "Part 3 · Tom's other questions", "cases": [
    P("Tom borrows from his cash value. What's the effect?", ["Less cash value and a bigger chance of lapse, plus interest owed", "A bigger death benefit", "Nothing, it's his money"], 0,
      "Right. Loans lower the cash value, raise the chance of lapse, may cut the death benefit, and usually carry interest.", "Not quite. A loan lowers the cash value, makes lapse more likely, may reduce the death benefit, and usually carries interest.", ["I2-23"]),
    P("Tom wants to raise his face amount from $500,000 to $750,000. What may the insurer ask for?", ["Proof of insurability", "Nothing", "A new beneficiary"], 0,
      "Right. Increases may require proof that he qualifies.", "Not quite. An increase may require proof of insurability.", ["I2-10"]),
    P("A no-lapse feature keeps coverage going even when the account can't pay the charges. The trade-off?", ["It may significantly reduce the death benefit", "None", "It doubles the premium"], 0,
      "Right. It keeps the policy in force but may significantly cut the death benefit.", "Not quite. The policy stays in force, but the death benefit may be significantly reduced.", ["I2-24"])]},
  {"type": "check", "item": "I2-20a"},
  {"type": "check", "item": "I2-23a"},
  {"type": "wrapup", "story": {"who": "You", "me": True, "text": "Pay what you can when you can, but keep an eye on the account value. If it hits empty, the coverage ends."},
   "client": "Universal life bends with your budget. The account value is the fuel gauge: when premiums and interest don't cover the charges, it drains."}]})

# ---------------- I.3 term ----------------
save({"id": "I.3-01-term-protection-only", "exam": "nj-life", "topic": "I.3", "order": 1, "title": "The most coverage per dollar", "length": "short",
 "facts": ["I3-01", "I3-02", "I3-05"], "storyNumbers": ["29", "20 years", "49", "20-year"],
 "blocks": [
  {"type": "story", "title": "The most coverage per dollar", "paragraphs": [
    "Aisha is 29 with two young kids and a tight budget. She needs as much coverage as possible for the next 20 years, until the kids are grown.",
    "Cash value and lifelong coverage don't matter to her. Protection does."]},
  {"type": "rule", "big": "Protection only", "paragraphs": [
    "Term pays a death benefit only if the insured dies during the term.",
    "It generally costs less in the early years, but it builds no cash value.",
    "For pure protection, term generally gives the largest coverage for each premium dollar."],
   "facts": ["I3-01", "I3-02", "I3-05"]},
  {"type": "predict", "part": "Fast forward", "title": "Aisha buys a 20-year term policy. She's alive and well at 49 when it ends.",
   "question": "What does the policy pay?", "options": ["Nothing", "Her cash value", "A refund of premiums"], "answer": 0,
   "right": "Right. No death during the term, no payout, and term never built cash value.", "wrong": "Not quite. Term pays only if the insured dies during the term, and it has no cash value.", "facts": ["I3-01", "I3-02"]},
  {"type": "check", "item": "I3-02a"},
  {"type": "check", "item": "I3-05a"},
  {"type": "wrapup", "client": "Term is pure protection: the most coverage for your money, for as long as you need it, with no cash value along the way."}]})

save({"id": "I.3-02-renew-convert-reenter", "exam": "nj-life", "topic": "I.3", "order": 2, "title": "When term ends and your health has changed", "length": "long",
 "facts": ["I3-03", "I3-04", "I3-10"], "storyNumbers": ["44", "10-year", "eight", "two years"],
 "blocks": [
  {"type": "story", "title": "When term ends and your health has changed", "paragraphs": [
    "Luis bought a 10-year renewable, convertible term policy at 44. In year eight, he's diagnosed with diabetes.",
    "His term ends in two years. He's sure no insurer will touch him now."]},
  {"type": "chat", "part": "Part 1 · The worried call", "lines": [
    {"who": "Luis", "text": "My term runs out soon and my health isn't what it was. Am I out of luck?"},
    {"who": "You, his producer", "me": True, "text": "Not necessarily. Your policy has two features that matter here."}],
   "ask": P("Can Luis renew for another term?", ["Yes, even with his health change", "No, he'll be declined", "Only if he passes a new exam"], 0,
     "Right. Most term can be renewed even if health has changed, though the premium may rise.", "Not quite. Most term can be renewed even if health has changed. The premium may be higher.", ["I3-03"])},
  {"type": "rule", "big": "Renew or convert", "paragraphs": [
    "Renew: keep term going for another term, even if your health changed. Premiums may rise at each renewal.",
    "Convert: trade the term for a cash value policy during the conversion period, even if you're not in good health. The new premium will be higher."],
   "facts": ["I3-03", "I3-04"]},
  {"type": "predict", "part": "Part 2 · Luis wants permanent coverage", "question": "Within his conversion period, does Luis need to prove good health to convert?",
   "options": ["No", "Yes, a full medical exam", "Only a health questionnaire"], "answer": 0,
   "right": "Right. Conversion doesn't require good health. The new premium will be higher.", "wrong": "Not quite. During the conversion period he can convert even if he's not in good health.", "facts": ["I3-04"]},
  {"type": "traps", "item": "I3-03a", "traps": [
    {"option": 1, "tag": "Most picked", "why": "Renewal doesn't depend on current health. That's the point of the feature."},
    {"option": 2, "tag": "Too good", "why": "Premiums may be higher at each renewal."},
    {"option": 3, "tag": "Mixed up", "why": "Term has no cash value to reduce to."}]},
  {"type": "numbers", "part": "Part 3 · Three options that sound alike", "title": "Renew, convert, re-enter", "rows": [
    {"value": "Renew", "label": "Same kind of term again, even if health changed; premium may rise", "fact": "I3-03"},
    {"value": "Convert", "label": "Trade for a cash value policy, no proof of good health; higher premium", "fact": "I3-04"},
    {"value": "Re-entry", "label": "Requalify for lower rates with a new policy; in New Jersey it's a replacement", "fact": "I3-10"}],
   "aid": "Memory aid: re-entry means re-qualifying, so it's a new policy, with the rules for a replacement."},
  {"type": "check", "item": "I3-04a"},
  {"type": "check", "item": "I3-10a"},
  {"type": "wrapup", "story": {"who": "You", "me": True, "text": "You can renew, at a higher premium, or convert to permanent coverage without proving good health. Let's look at which fits."},
   "client": "Renewable and convertible term protect you if your health changes. Re-entry is different: it's a new policy, so it's treated as a replacement."}]})

# ---------------- I.4 annuities ----------------
save({"id": "I.4-01-immediate-or-deferred", "exam": "nj-life", "topic": "I.4", "order": 1, "title": "Income now, or growth first", "length": "long",
 "facts": ["I4-01", "I4-02", "I4-40", "I4-41", "I4-29", "I4-10", "I4-11"], "storyNumbers": ["67", "$200,000", "52", "12"],
 "blocks": [
  {"type": "story", "title": "Income now, or growth first", "paragraphs": [
    "Rosa is 67 and just retired with $200,000 in savings. She wants a check every month, starting soon.",
    "Her brother Sam is 52 and still working. He wants his money to grow, tax-deferred, until he retires."]},
  {"type": "chat", "part": "Part 1 · Same product for both?", "lines": [
    {"who": "Rosa", "text": "Sam says we should both just buy 'an annuity.' Is that the same thing for both of us?"},
    {"who": "You, her producer", "me": True, "text": "Same family, different timing."}],
   "ask": P("Which fits each of them?", ["Rosa immediate, Sam deferred", "Both immediate", "Both deferred"], 0,
     "Right. Rosa wants income now; Sam wants growth first.", "Not quite. Rosa needs income soon, an immediate annuity. Sam wants growth first, a deferred one.", ["I4-01", "I4-02"])},
  {"type": "rule", "big": "Now or later", "paragraphs": [
    "Immediate annuity: bought with a single payment; income typically starts within one year. In New Jersey it must be paid in a lump sum, never in installments.",
    "Deferred annuity: the money grows first, during the accumulation phase, and the growth is tax-deferred until income begins.",
    "New Jersey also says one contract form can't be issued as both an immediate and a deferred annuity."],
   "facts": ["I4-01", "I4-40", "I4-02", "I4-10", "I4-41"]},
  {"type": "predict", "part": "Part 2 · Rosa's budget", "question": "Rosa asks to pay for her immediate annuity in 12 monthly installments. In New Jersey:",
   "options": ["Not allowed: it's one lump-sum payment", "Allowed if all paid within a year", "Allowed with a down payment"], "answer": 0,
   "right": "Right. An immediate annuity's premium must be a lump sum.", "wrong": "Not quite. In New Jersey an immediate annuity can't be funded in installments.", "facts": ["I4-40"]},
  {"type": "traps", "item": "I4-29a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "Once income payments start, she generally can't withdraw from the account."},
    {"option": 1, "tag": "Sounds specific", "why": "There's no such allowance once payments have begun."},
    {"option": 3, "tag": "Mixed up", "why": "The surrender period isn't the issue. Income has already started."}]},
  {"type": "cases", "part": "Part 3 · Sam changes his mind", "cases": [
    P("Before retiring, Sam wants to cash out his deferred annuity in one lump sum. What can that bring?", ["Surrender charges, taxes and tax penalties", "Nothing extra", "A bonus for patience"], 0,
      "Right. A lump-sum withdrawal may bring surrender charges, taxes and tax penalties.", "Not quite. Taking it as a lump sum may bring surrender charges, taxes and tax penalties.", ["I4-11"]),
    P("While Sam's money is growing, the earnings are:", ["Tax-deferred", "Taxed every year", "Tax-free forever"], 0,
      "Right. Tax-deferred until income payments begin.", "Not quite. Annuity growth is tax-deferred until income begins.", ["I4-10"])]},
  {"type": "check", "item": "I4-01a"},
  {"type": "check", "item": "I4-41a"},
  {"type": "wrapup", "story": {"who": "You", "me": True, "text": "Rosa, an immediate annuity, paid in one lump sum, starts your checks within a year. Once they start, the money's committed, so let's keep an emergency fund outside it."},
   "client": "Immediate means income now from one payment. Deferred means growth first, tax-deferred, with charges and taxes if you cash out early."}]})

save({"id": "I.4-02-four-annuity-types", "exam": "nj-life", "topic": "I.4", "order": 2, "title": "Who carries the risk", "length": "long",
 "facts": ["I4-03", "I4-04", "I4-05", "I4-06", "I4-07", "I4-12", "I4-09"], "storyNumbers": ["58"],
 "blocks": [
  {"type": "story", "title": "Who carries the risk", "paragraphs": [
    "Grace is 58 and sat through a retirement seminar that pitched four kinds of deferred annuity in an hour. She left with four brochures and one question."]},
  {"type": "chat", "part": "Part 1 · Grace's question", "lines": [
    {"who": "Grace", "text": "Which of these can actually lose my money?"},
    {"who": "You, her producer", "me": True, "text": "Good question. It splits them right down the middle."}],
   "ask": P("Which two can lose money?", ["RILA and variable", "Fixed and fixed indexed", "All four", "None of them"], 0,
     "Right. A RILA can lose money, and a variable annuity has no limit on losses.", "Not quite. The RILA and the variable annuity can lose money. Fixed has a minimum rate; fixed indexed never credits less than zero.", ["I4-05", "I4-06"])},
  {"type": "numbers", "part": "The four, side by side", "title": "Four deferred annuities", "rows": [
    {"value": "Fixed", "label": "Earns at least a guaranteed minimum rate; only the minimum is guaranteed", "fact": "I4-03"},
    {"value": "Fixed indexed", "label": "Credited interest never less than zero, even in a down market", "fact": "I4-04"},
    {"value": "RILA", "label": "Can lose money; the insurer sets limits on both gains and losses", "fact": "I4-12"},
    {"value": "Variable", "label": "Mutual funds you choose, no limit on gains or losses", "fact": "I4-06"}],
   "aid": "Memory aid: the two with risk, RILA and variable, are the two that are securities."},
  {"type": "rule", "big": "Two are securities", "paragraphs": [
    "RILAs and variable annuities are securities that must register with the SEC.",
    "Every annuity's guarantees are only as strong as the insurer behind them: its financial strength and claims-paying ability."],
   "facts": ["I4-07", "I4-09"]},
  {"type": "traps", "item": "I4-12a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "No losses is the fixed indexed promise. A RILA can lose money."},
    {"option": 1, "tag": "Half right", "why": "Gains are limited too. The insurer limits both."},
    {"option": 2, "tag": "Wrong type", "why": "A guaranteed minimum rate belongs to the fixed annuity."}]},
  {"type": "cases", "part": "Part 2 · Grace's follow-ups", "cases": [
    P("Who stands behind an annuity's guarantees?", ["The insurer's claims-paying ability", "FDIC insurance", "The SEC"], 0,
      "Right. The issuing insurer's financial strength and claims-paying ability.", "Not quite. Annuity guarantees depend on the insurer's financial strength and claims-paying ability.", ["I4-09"]),
    P("The market drops hard this year. What's credited to Grace's fixed indexed annuity, at worst?", ["Zero", "A loss equal to the index", "A loss up to the cap"], 0,
      "Right. A fixed indexed annuity never credits less than zero.", "Not quite. Credited interest in a fixed indexed annuity never goes below zero.", ["I4-04"])]},
  {"type": "check", "item": "I4-06a"},
  {"type": "check", "item": "I4-05a"},
  {"type": "wrapup", "story": {"who": "You", "me": True, "text": "If losing principal keeps you up at night, look at fixed or fixed indexed. If you want market upside and accept losses, that's RILA or variable."},
   "client": "Fixed and fixed indexed protect your principal. RILAs and variable annuities can lose money, and they're registered securities."}]})

save({"id": "I.4-03-index-crediting", "exam": "nj-life", "topic": "I.4", "order": 3, "title": "Why 10% became 7.5%", "length": "long",
 "facts": ["I4-20", "I4-21", "I4-22", "I4-23", "I4-24", "I4-27", "I4-28"], "storyNumbers": ["50", "9%", "5%", "8%", "2%", "6%", "1%", "12%", "5.5%", "11%"],
 "blocks": [
  {"type": "story", "title": "Why 10% became 7.5%", "paragraphs": [
    "Dev is 50 and owns an indexed annuity. The index it follows rose 10% this year, and he expected a nice credit.",
    "His statement says 7.5%."]},
  {"type": "chat", "part": "Part 1 · The angry email", "lines": [
    {"who": "Dev", "text": "The index went up 10% and you credited me 7.5%. Did someone make a mistake?"},
    {"who": "You, his producer", "me": True, "text": "Let me pull up your contract's crediting terms."}],
   "ask": P("What most likely explains 7.5%?", ["A 75% participation rate", "A math error", "The SEC took a fee"], 0,
     "Right. 75% of a 10% gain is 7.5%.", "Not quite. A 75% participation rate credits 75% of the gain: 10% times 75% is 7.5%.", ["I4-20"])},
  {"type": "rule", "big": "Three dials", "paragraphs": [
    "Participation rate: you get a percentage of the index gain.",
    "Rate cap: the most you can earn in a period.",
    "Spread: a set percentage subtracted from the gain. When participation and a spread combine, the participation rate goes first, then the spread comes off: 10% times 75% is 7.5%, minus a 3% spread is 4.5%."],
   "facts": ["I4-20", "I4-21", "I4-22", "I4-23"]},
  {"type": "tryit", "widget": "index-credit", "title": "Turn the dials", "params": {"gain": 10, "participation": 75, "cap": 6, "spread": 3}, "facts": ["I4-20", "I4-21", "I4-22", "I4-23"]},
  {"type": "traps", "item": "I4-23a", "traps": [
    {"option": 1, "tag": "Most picked", "why": "That takes the spread off first: 12% minus 1%, then half. The order is participation first, then the spread."},
    {"option": 2, "tag": "Forgot one", "why": "That's half of 12% with the spread forgotten."},
    {"option": 3, "tag": "Skipped a step", "why": "That subtracts the spread from the full gain and skips the participation rate."}]},
  {"type": "cases", "part": "Part 2 · Fine print", "cases": [
    P("The index reports an 8% total return, and 2% of it came from dividends. The gain used for crediting is usually:", ["6%", "8%", "10%"], 0,
      "Right. Index gains are usually figured without dividends.", "Not quite. Dividends are usually left out, so it's 6%.", ["I4-24"]),
    P("Dev's contract measures point-to-point. That means the index is compared:", ["At two dates, like the start and end of the period", "Every day, averaged", "At its highest point"], 0,
      "Right. Two points in time, such as the beginning and end.", "Not quite. Point-to-point compares the index level at two points in time.", ["I4-27"]),
    P("Next year Dev's cap drops from 6% to 5%. Is that unusual?", ["No, insurers commonly change caps periodically", "Yes, caps are locked for life", "Only if he agrees"], 0,
      "Right. Contracts commonly let the insurer reset features like the cap.", "Not quite. Insurers commonly change features like the cap from period to period.", ["I4-28"])]},
  {"type": "numbers", "part": "Part 3 · Keep the dials straight", "title": "Four terms that sound alike", "rows": [
    {"value": "Participation", "label": "You're credited a percentage of the gain", "fact": "I4-20"},
    {"value": "Cap", "label": "The most you can earn in a period", "fact": "I4-21"},
    {"value": "Spread", "label": "A set percentage subtracted from the gain", "fact": "I4-22"},
    {"value": "Point-to-point", "label": "Index compared at two dates", "fact": "I4-27"}]},
  {"type": "check", "item": "I4-20a"},
  {"type": "check", "item": "I4-22a"},
  {"type": "wrapup", "story": {"who": "You", "me": True, "text": "No mistake, Dev. Your contract credits 75% of the index gain, so a 10% year becomes 7.5%."},
   "client": "An indexed annuity shares the index's gains through participation, caps and spreads. Ask which ones your contract uses, and know they can change."}]})

save({"id": "I.4-04-floors-and-buffers", "exam": "nj-life", "topic": "I.4", "order": 4, "title": "Floors, buffers and other promises", "length": "long",
 "facts": ["I4-25", "I4-26", "I4-08", "I4-30"], "storyNumbers": ["62", "10%", "25%", "15%", "5%", "0%", "$120,000", "$95,000"],
 "blocks": [
  {"type": "story", "title": "Floors, buffers and other promises", "paragraphs": [
    "Nora is 62. Her index-linked annuity has a 10% buffer. Her neighbor Jon's has a 10% floor. They assume that's the same thing.",
    "Then the index falls 25% in one period."]},
  {"type": "chat", "part": "Part 1 · Over the fence", "lines": [
    {"who": "Jon", "text": "We both have 10% protection, so we both lost the same, right?"},
    {"who": "You, Nora's producer", "me": True, "text": "Same number, opposite ends of the loss."}],
   "ask": P("The index fell 25%. With a 10% buffer, Nora loses:", ["15%", "10%", "25%"], 0,
     "Right. The buffer absorbs the first 10%; she takes the rest, 15%.", "Not quite. A buffer absorbs the first 10% of the loss, so she loses the other 15%.", ["I4-25"])},
  {"type": "rule", "big": "Floor vs. buffer", "paragraphs": [
    "Buffer (or shield): the insurer absorbs the first set percentage of a loss; you lose anything beyond it.",
    "Floor: your loss stops at a set percentage; the insurer absorbs anything beyond it."],
   "facts": ["I4-25", "I4-26"]},
  {"type": "tryit", "widget": "loss-protection", "title": "Drop the index and compare", "params": {"loss": 25, "buffer": 10, "floor": 10}, "facts": ["I4-25", "I4-26"]},
  {"type": "predict", "part": "Part 2 · A mild year", "title": "Next period the index falls only 5%.",
   "question": "Who loses what?", "options": ["Nora 0%, Jon 5%", "Both 0%", "Nora 5%, Jon 0%"], "answer": 0,
   "right": "Right. Nora's buffer absorbs the whole 5%. Jon's floor only kicks in at 10%, so he takes the 5%.", "wrong": "Not quite. The buffer absorbs small losses entirely; the floor only stops big ones. Nora 0%, Jon 5%.", "facts": ["I4-25", "I4-26"]},
  {"type": "traps", "item": "I4-26a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "A buffer absorbs the first part of a loss. The floor is what stops your loss at a set point."},
    {"option": 1, "tag": "Wrong side", "why": "A cap limits gains, not losses."},
    {"option": 2, "tag": "Wrong side", "why": "A participation rate shares gains, not losses."}]},
  {"type": "cases", "part": "Part 3 · Two more promises", "cases": [
    P("A registered MVA annuity pays a fixed rate for a set period. The owner withdraws early. The insurer may:", ["Adjust the contract value, often down", "Raise the fixed rate", "Do nothing"], 0,
      "Right. The value may be adjusted, often down, on an early withdrawal.", "Not quite. On an early withdrawal the insurer may adjust the value, often down.", ["I4-08"]),
    P("A variable annuity owner paid in $120,000, took nothing out, and dies when the account is worth $95,000. A common death benefit pays:", ["$120,000", "$95,000", "Nothing extra"], 0,
      "Right. The greater of the account value or a guaranteed minimum like payments minus withdrawals.", "Not quite. It pays the greater of the account or the guaranteed minimum: $120,000.", ["I4-30"])]},
  {"type": "check", "item": "I4-25a"},
  {"type": "check", "item": "I4-08a"},
  {"type": "wrapup", "story": {"who": "You", "me": True, "text": "Nora, your buffer handles small and medium drops completely. Jon's floor caps how bad a big drop can get. Neither is better; they protect different years."},
   "client": "A buffer takes the first hit; a floor stops the bleeding. Ask which one you have, and how big it is."}]})

# ---------------- I.5 joint ----------------
save({"id": "I.5-01-joint-policies", "exam": "nj-life", "topic": "I.5", "order": 1, "title": "One policy, two lives", "length": "long",
 "facts": ["I5-01", "I5-02", "I5-10"], "storyNumbers": ["55", "53", "14 months"],
 "blocks": [
  {"type": "story", "title": "One policy, two lives", "paragraphs": [
    "Ken and Mei, 55 and 53, built a successful business and a large estate. They want their kids to inherit it without selling the business to pay taxes.",
    "Their accountant says the big tax bill comes due after they've both died."]},
  {"type": "chat", "part": "Part 1 · The meeting", "lines": [
    {"who": "Mei", "text": "We don't need money when the first of us dies. We need it after we're both gone. Is there a policy for that?"},
    {"who": "You, their producer", "me": True, "text": "There is, and it covers both of you in one policy."}],
   "ask": P("Which policy fits Ken and Mei?", ["Second-to-die", "First-to-die", "Two separate term policies"], 0,
     "Right. Second-to-die pays when the last insured dies, and couples often use it for federal estate taxes.", "Not quite. They want money after both deaths: that's second-to-die, often used for federal estate taxes.", ["I5-02"])},
  {"type": "rule", "big": "First or last", "paragraphs": [
    "First-to-die: one policy on two people that pays when the first one dies. It costs less than two individual policies.",
    "Second-to-die (survivorship): pays when the last one dies. Married couples often buy it to protect assets from federal estate taxes."],
   "facts": ["I5-01", "I5-02"]},
  {"type": "predict", "part": "Part 2 · A different client", "title": "Two business partners want a payout the moment either one dies, to buy out the other's share.",
   "question": "Which policy?", "options": ["First-to-die", "Second-to-die", "Survivorship"], "answer": 0,
   "right": "Right. They need money at the first death.", "wrong": "Not quite. They need money when the first partner dies: first-to-die.", "facts": ["I5-01"]},
  {"type": "traps", "item": "I5-02a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "First-to-die pays at the first death. The couple needs money after both have died."},
    {"option": 1, "tag": "Off track", "why": "Shrinking coverage over time doesn't fit a bill that comes after both deaths."},
    {"option": 3, "tag": "Wrong tool", "why": "This isn't a policy on both lives. They need one policy on both of them that pays after both deaths."}]},
  {"type": "cases", "part": "Part 3 · A hard case", "cases": [
    P("Fourteen months after a survivorship policy is issued, one spouse dies by suicide. The form doesn't elect to continue the survivorship contract. In New Jersey the insurer generally must:", ["Reissue it as a single-life policy on the survivor, no new evidence", "Rescind it and refund premiums", "Pay the full face amount now"], 0,
      "Right. It's reissued as a single-life contract on the survivor without evidence of insurability.", "Not quite. New Jersey has it reissued as single-life coverage on the survivor, without new evidence of insurability.", ["I5-10"],
      setup=["This one is rare, but the exam likes it."])]},
  {"type": "check", "item": "I5-01a"},
  {"type": "check", "item": "I5-10a"},
  {"type": "wrapup", "story": {"who": "You", "me": True, "text": "A second-to-die policy pays when the second of you dies, right when the estate tax comes due, so the kids can keep the business."},
   "client": "Joint policies cover two lives with one policy. First-to-die pays at the first death; second-to-die pays at the last, often to cover estate taxes."}]})
print("written")
