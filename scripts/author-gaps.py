"""Lessons for the facts added by the outline gap check (scripts/add-gap-facts.py)."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "exams", "nj-life", "lessons")

def P(question, options, answer, right, wrong, facts):
    return {"question": question, "options": options, "answer": answer, "right": right, "wrong": wrong, "facts": facts}
def chat(part, client, client_line, me_line, ask):
    return {"type": "chat", "part": part, "lines": [{"who": client, "text": client_line}, {"who": "You, the producer", "me": True, "text": me_line}], "ask": ask}
def T(option, tag, why): return {"option": option, "tag": tag, "why": why}
def L(id, topic, order, title, facts, blocks, numbers=()):
    json.dump({"id": id, "exam": "nj-life", "topic": topic, "order": order, "title": title, "length": "long",
               "facts": facts, "storyNumbers": list(numbers), "blocks": blocks},
              open(os.path.join(D, f"{id}.json"), "w"), indent=2, ensure_ascii=False)

# ---------------- I.1 premium designs ----------------
L("I.1-03-premium-designs", "I.1", 3, "One payment, a schedule, or your call",
  ["I1-20", "I1-21", "I2-30", "I4-50"], [
  {"type": "story", "title": "One payment, a schedule, or your call", "paragraphs": [
    "Elena just sold her bakery. She has a lump of cash now, but her income from here on will be uneven: some good months, some slow ones.",
    "She wants permanent life insurance and an annuity for retirement. The first question isn't which company. It's how she wants to pay."]},
  chat("Elena's first question", "Elena", "Can I just pay for the whole policy today and never think about it again?",
       "Yes. That's a single premium design.",
       P("A policy paid for with one lump-sum premium is a:", ["Single premium policy", "Limited pay policy", "Flexible premium policy"], 0,
         "Right. One payment, fully paid.", "Not quite. One lump-sum payment is a single premium policy.", ["I1-20"])),
  {"type": "rule", "big": "How the premium is paid", "title": "Four designs to know", "paragraphs": [
    "Single premium: the policy is paid for with one lump-sum premium payment.",
    "Flexible premium adjustable life: the owner can vary how much and when premiums are paid, and may be able to adjust the amount of insurance.",
    "Current assumption (interest-sensitive) whole life: a required scheduled premium, with an account value credited at current rates but never below a guaranteed minimum interest rate.",
    "Deferred annuities can be bought with a single premium, or with fixed or flexible premium payments over time."],
   "facts": ["I1-20", "I1-21", "I2-30", "I4-50"]},
  {"type": "cases", "part": "Match the design", "cases": [
    P("Elena wants to pay into a policy when business is good and skip when it's slow, and maybe raise coverage later.", ["Flexible premium adjustable life", "Current assumption whole life"], 0,
      "Right. Flexible amount and timing, adjustable coverage.", "Not quite. Current assumption whole life has a required scheduled premium.", ["I1-21", "I2-30"]),
    P("A whole life policy has a set premium schedule, and its account value earns whatever rate the insurer declares, with a guaranteed floor.", ["Current assumption whole life", "Single premium whole life"], 0,
      "Right. Scheduled premium, current rates, guaranteed minimum.", "Not quite. That's current assumption, also called interest-sensitive, whole life.", ["I2-30"]),
    P("Elena wants to add money to her deferred annuity a little at a time, in whatever amounts she can.", ["Flexible premium payments", "A single premium only"], 0,
      "Right. Deferred annuities can take flexible premium payments over time.", "Not quite. Deferred annuities aren't limited to a single premium.", ["I4-50"])]},
  {"type": "traps", "item": "I1-21a", "traps": [
    T(0, "Mixed up", "Current assumption whole life has a required scheduled premium. The owner can't vary it."),
    T(2, "Mixed up", "Limited pay whole life has a fixed premium for a set number of years."),
    T(3, "Mixed up", "Modified premium whole life changes premiums on a set schedule, not at the owner's choice.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("What does current assumption whole life guarantee about the interest credited to its account value?", ["A minimum rate, with current rates above it possible", "The current rate, locked for life"], 0,
      "Right. Current rates can change, but never below the guaranteed minimum.", "Not quite. Only the minimum rate is guaranteed. The current rate can change.", ["I2-30"]),
    P("Does a flexible premium adjustable life policy always let the owner change the death benefit?", ["It may, depending on the policy", "No, only the premium can change"], 0,
      "Right. Premiums are flexible; adjusting the coverage may be allowed.", "Not quite. The design may also let the owner adjust the amount of insurance.", ["I1-21"])]},
  {"type": "check", "item": "I1-20a"},
  {"type": "check", "item": "I2-30a"},
  {"type": "wrapup", "client": "Since your income will be uneven, a flexible premium design lets you pay when you can. If you'd rather be done today, a single premium pays for it all at once."}])

# ---------------- I.3 term shapes and term riders ----------------
L("I.3-03-term-shapes", "I.3", 3, "Term that shrinks, term that stays level, term on top",
  ["I3-20", "I3-21", "II1-52"], [
  {"type": "story", "title": "Term that shrinks, term that stays level, term on top", "paragraphs": [
    "Marcus and Jade just bought a house with a 30-year mortgage. They have two kids under 5 and a modest budget.",
    "They need a lot of coverage while the kids are young and the mortgage is big, and less later. Term insurance comes in shapes that fit that."]},
  chat("Jade's question", "Jade", "The mortgage gets smaller every year. Does the insurance have to stay the same?",
       "No. Term can be built to shrink with it.",
       P("Coverage that gets smaller over the term, with no cash value, is:", ["Decreasing term", "Level term", "Whole life"], 0,
         "Right. Decreasing term.", "Not quite. Coverage that shrinks over the term is decreasing term.", ["I3-20"])),
  {"type": "rule", "big": "Shapes of term", "title": "Forms of individual term life", "paragraphs": [
    "Individual term life includes renewable term for various periods, term to a specified age, and decreasing term.",
    "For a higher premium, some term policies keep the same price each year for a guaranteed period, instead of rising at each renewal.",
    "Term can also ride on a permanent policy. For example, a $100,000 whole life policy with a $400,000 term rider pays $500,000 while the rider is in force."],
   "facts": ["I3-20", "I3-21", "II1-52"]},
  {"type": "cases", "part": "Fit the shape", "cases": [
    P("Marcus wants coverage until he turns 65, then nothing. Which form of term fits?", ["Term to a specified age", "Decreasing term"], 0,
      "Right. Term to a specified age ends at that age.", "Not quite. Decreasing term shrinks; term to a specified age ends at the age chosen.", ["I3-20"]),
    P("Jade wants the same price every year for 20 years. Compared with yearly renewable term, that price usually starts:", ["Higher", "Lower"], 0,
      "Right. The guaranteed level price costs more up front.", "Not quite. Locking a level price for a guaranteed period costs a higher premium.", ["I3-21"]),
    P("Marcus has a $100,000 whole life policy and adds a $400,000 term rider. He dies while the rider is in force. The death benefit is:", ["$500,000", "$400,000"], 0,
      "Right. Both pay: $100,000 plus $400,000.", "Not quite. The rider adds to the base policy, for $500,000 in all.", ["II1-52"])]},
  {"type": "traps", "item": "I3-21a", "traps": [
    T(1, "Backwards", "A locked level price costs more, not less, than yearly renewable term at first."),
    T(2, "Made up", "Both are term, but the guarantee of a level price is what you pay extra for."),
    T(3, "Made up", "Level pricing for a guaranteed period comes at a higher premium.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("When the term rider expires, what's left on Marcus's $100,000 whole life policy with the $400,000 rider?", ["The $100,000 whole life coverage", "Nothing"], 0,
      "Right. The base whole life policy keeps going.", "Not quite. Only the rider ends. The $100,000 whole life stays.", ["II1-52"]),
    P("Is renewable term for various periods a form of individual term life?", ["Yes", "No, renewable coverage is permanent"], 0,
      "Right. Renewable term is still term.", "Not quite. Renewable term is one of the listed forms of term.", ["I3-20"])]},
  {"type": "check", "item": "I3-20a"},
  {"type": "check", "item": "II1-52a"},
  {"type": "wrapup", "client": "Decreasing term can shrink with your mortgage, and a term rider can add a big layer of coverage on top of a smaller whole life policy while the kids are young."}],
  numbers=["30-year", "under 5", "65", "20 years"])

# ---------------- II.1 family riders ----------------
L("II.1-05-family-riders", "II.1", 5, "Riders for the family",
  ["II1-50", "II1-51", "II1-53"], [
  {"type": "story", "title": "Riders for the family", "paragraphs": [
    "Sam buys a policy on his 6-year-old son, Leo, and pays the premiums himself.",
    "His worry: if something happens to him, who keeps paying for Leo's policy?"]},
  chat("Sam's question", "Sam", "If I die or can't work, does Leo's policy just lapse?",
       "Not if you add a payor benefit.",
       P("A payor benefit waives the child's premiums if the payor:", ["Becomes totally disabled or dies", "Changes jobs", "Misses a payment"], 0,
         "Right. Disability or death of the payor.", "Not quite. It waives premiums if the payor becomes totally disabled or dies.", ["II1-50"])),
  {"type": "rule", "big": "Covering more than one person", "title": "Payor benefit and additional insureds", "paragraphs": [
    "A payor benefit waives premiums due for an insured child if the payor becomes totally disabled or dies.",
    "The form may require the payor's total disability to begin before the child reaches a specified age, and that age can't be earlier than 18.",
    "Additional term benefits can cover the primary insured and additional insureds, built into the policy or added by rider."],
   "facts": ["II1-50", "II1-51", "II1-53"]},
  {"type": "cases", "part": "Apply it", "cases": [
    P("Sam becomes totally disabled when Leo is 10. Who pays Leo's premiums?", ["They're waived under the payor benefit", "Leo has to pay them"], 0,
      "Right. The payor benefit waives them.", "Not quite. The payor benefit waives the premiums.", ["II1-50"]),
    P("Sam's own life policy also covers his wife through a term rider. Is that allowed?", ["Yes, additional insureds can be covered", "No, a rider covers only the primary insured"], 0,
      "Right. Additional term benefits can cover the primary insured and additional insureds.", "Not quite. Additional insureds can be covered too.", ["II1-53"])]},
  {"type": "traps", "item": "II1-51a", "traps": [
    T(0, "Too young", "The specified age can't be earlier than 18."),
    T(1, "Too young", "16 is earlier than 18, so it's not allowed."),
    T(2, "Not the floor", "21 could be chosen, but 18 is the earliest age allowed.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("A payor benefit covers only disabilities that begin before the child turns 16. Is that allowed?", ["No, it can't be earlier than 18", "Yes, any age can be chosen"], 0,
      "Right. 18 is the floor.", "Not quite. The specified age can't be earlier than 18.", ["II1-51"]),
    P("Does the payor benefit waive premiums because the child becomes disabled?", ["No, it's about the payor", "Yes"], 0,
      "Right. It turns on the payor's disability or death.", "Not quite. It waives premiums when the payor, not the child, becomes disabled or dies.", ["II1-50"])]},
  {"type": "check", "item": "II1-50a"},
  {"type": "check", "item": "II1-53a"},
  {"type": "wrapup", "client": "With a payor benefit, Leo's premiums are waived if you die or become totally disabled, so his coverage doesn't lapse."}],
  numbers=["6-year-old", "10", "16", "21"])

# ---------------- II.2 owner and beneficiary changes ----------------
L("II.2-12-changing-names", "II.2", 12, "Changing the owner or beneficiary",
  ["II2-80", "II2-81", "II2-82", "II2-83", "II2-84"], [
  {"type": "story", "title": "Changing the owner or beneficiary", "paragraphs": [
    "Grace is redoing her estate plan. She wants to change her policy's owner to her trust, and swap the beneficiary from her brother to her two kids.",
    "Paperwork takes time to reach the insurer. What happens in between?"]},
  chat("Grace's question", "Grace", "I signed the change form today, but it'll take a week to reach the insurer. When does it count?",
       "From the day you signed it.",
       P("A change of owner or beneficiary takes effect on:", ["The date the owner signs the notice", "The date the insurer receives it", "The next policy anniversary"], 0,
         "Right. The signing date.", "Not quite. It takes effect on the date the owner signs the notice.", ["II2-80", "II2-81"])),
  {"type": "rule", "big": "Who gets paid", "title": "Changes and backups", "paragraphs": [
    "A change of owner takes effect on the date the owner signs the notice, subject to anything the insurer paid or did before receiving it.",
    "A change of beneficiary works the same way: effective when signed, subject to payments the insurer made before receiving it.",
    "An irrevocable beneficiary cannot be changed without that beneficiary's consent.",
    "A contingent beneficiary receives the benefit when the primary beneficiary is unable to receive it.",
    "If no beneficiary is named, or the beneficiary has died, the death benefit is paid to the insured's estate."],
   "facts": ["II2-80", "II2-81", "II2-82", "II2-83", "II2-84"]},
  {"type": "cases", "part": "Apply it", "cases": [
    P("Grace signs a beneficiary change, then dies before the insurer receives it. The insurer hasn't paid anyone yet. Who should be paid?", ["The new beneficiaries, her kids", "Her brother, the old beneficiary"], 0,
      "Right. The change took effect when she signed it.", "Not quite. The change was effective on the signing date.", ["II2-81"]),
    P("Suppose Grace had named her ex-husband as irrevocable beneficiary on an older policy. To name her kids on it instead, what does she need?", ["Her ex-husband's consent", "Only a signed form"], 0,
      "Right. An irrevocable beneficiary must consent.", "Not quite. An irrevocable beneficiary can't be changed without consent.", ["II2-82"]),
    P("Grace names her kids primary and her brother contingent. Both kids die before her. Who's paid?", ["Her brother", "Her estate"], 0,
      "Right. The contingent takes when the primary can't.", "Not quite. The contingent beneficiary receives it when the primary can't.", ["II2-83"])]},
  {"type": "traps", "item": "II2-84a", "traps": [
    T(0, "Sounds fair", "Relatives don't take directly. With no living beneficiary, it goes to the estate."),
    T(1, "Made up", "The proceeds aren't sent to unclaimed property just because no beneficiary is living."),
    T(3, "Made up", "The producer has no claim to the death benefit.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Grace signs a change of owner. Before receiving it, the insurer pays a policy loan to the old owner. Is the insurer protected?", ["Yes, the change is subject to what it did before receiving notice", "No, it must pay again"], 0,
      "Right. Effective on signing, but subject to what the insurer did before receiving it.", "Not quite. The change is subject to anything the insurer paid or did before it received the notice.", ["II2-80"]),
    P("Grace names no contingent, and her only beneficiary dies before her. Where does the death benefit go?", ["Her estate", "Her closest relative"], 0,
      "Right. No living beneficiary means the estate.", "Not quite. It's paid to the insured's estate.", ["II2-84"])]},
  {"type": "check", "item": "II2-80a"},
  {"type": "check", "item": "II2-82a"},
  {"type": "wrapup", "client": "Your change counts from the day you signed it. Name a contingent beneficiary too, so the money doesn't fall into your estate if your first choice can't take it."}])

# ---------------- II.2 payout adjustments ----------------
L("II.2-13-when-and-how-much", "II.2", 13, "When the insurer pays, and how much",
  ["II2-85", "II2-86", "III3-20"], [
  {"type": "story", "title": "When the insurer pays, and how much", "paragraphs": [
    "Three claims hit the same claims desk on one Monday. Each one turns on a rule that decides whether the insurer pays and how much."]},
  chat("A claims question", "Claims examiner", "The insured and his wife died together in a crash. No one can tell who died first. Who gets the money?",
       "New Jersey treats the insured as the one who survived.",
       P("When the insured and beneficiary die with no sufficient evidence they didn't die at the same time, proceeds go as if:", ["The insured survived the beneficiary", "The beneficiary survived the insured"], 0,
         "Right. As if the insured survived.", "Not quite. Proceeds are distributed as if the insured survived the beneficiary.", ["II2-85"])),
  {"type": "rule", "big": "Three payout rules", "paragraphs": [
    "Simultaneous death: if the insured and beneficiary die and there's no sufficient evidence they didn't die at the same time, the proceeds are distributed as if the insured survived the beneficiary. So the contingent beneficiary or the insured's estate takes.",
    "Misstatement of age (or of sex, on a policy priced by sex): the benefit is what the most recent premium would have bought at the correct age and sex.",
    "No coverage before delivery: under the standard application agreement, the insurer has no liability until the policy is issued, delivered and accepted, and the first premium is paid in full while each proposed insured is alive."],
   "facts": ["II2-85", "II2-86", "III3-20"]},
  {"type": "cases", "part": "Work the desk", "cases": [
    P("The couple in the crash named no contingent beneficiary. Since the insured is treated as surviving his wife, the proceeds go to:", ["The insured's estate", "The wife's estate"], 0,
      "Right. The beneficiary is treated as dying first, so it goes to the insured's estate.", "Not quite. The insured is treated as the survivor, so the wife's estate doesn't take.", ["II2-85"]),
    P("A policy priced by sex listed the insured as female. He was male. The benefit is:", ["What the last premium would have bought for a male", "The full face amount"], 0,
      "Right. It's adjusted to the correct sex.", "Not quite. The benefit is what the most recent premium would have bought at the correct sex.", ["II2-86"]),
    P("A policy was issued but not yet delivered, and no premium was paid. The proposed insured dies. Under the standard agreement, the insurer owes:", ["Nothing", "The full benefit"], 0,
      "Right. No liability before delivery and the first premium.", "Not quite. The insurer has no liability until delivery, acceptance and payment of the first premium.", ["III3-20"])]},
  {"type": "traps", "item": "II2-85a", "traps": [
    T(0, "Backwards", "It's the insured, not the beneficiary, who is treated as surviving."),
    T(1, "Made up", "The policy's issue date has nothing to do with the order of death."),
    T(2, "Made up", "The law sets the rule. The insurer doesn't get to pick.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("The first premium is paid in full at delivery, but the proposed insured died the day before. Is the insurer liable under the standard agreement?", ["No, each proposed insured must be alive", "Yes, the premium was paid"], 0,
      "Right. The first premium has to be paid while each proposed insured is alive.", "Not quite. Payment while the proposed insured is alive is one of the conditions.", ["III3-20"]),
    P("An insured's age was understated on a policy priced by sex. The death benefit is figured by:", ["What the last premium buys at the correct age and sex", "Refunding all premiums"], 0,
      "Right. Same adjustment for age and sex.", "Not quite. The benefit is adjusted, not refunded.", ["II2-86"])]},
  {"type": "check", "item": "II2-86a"},
  {"type": "check", "item": "III3-20a"},
  {"type": "wrapup", "client": "Name a contingent beneficiary in case you and your spouse die together. And remember, coverage under the standard agreement starts once the policy is delivered and the first premium is paid."}])

# ---------------- III.1 signatures and authority ----------------
L("III.1-05-signatures-and-authority", "III.1", 5, "Who signs, who decides",
  ["III1-40", "III1-41", "III1-42", "II2-87"], [
  {"type": "story", "title": "Who signs, who decides", "paragraphs": [
    "Dana wants to own a policy on her husband, Ray. You sit down at their kitchen table with the application.",
    "Before anyone signs, you need to know whose signatures go where, what you can promise, and what the home office can change later."]},
  chat("Dana's question", "Dana", "I'm paying for it and I'll own it. Can I just sign for both of us?",
       "No. Ray signs too, as the insured.",
       P("Dana owns a policy on her adult husband. Who signs the application?", ["Both of them", "Dana only", "Ray only"], 0,
         "Right. Each adult proposed insured signs, and the owner too if different.", "Not quite. The adult insured signs, and so does the owner when it's someone else.", ["III1-40"])),
  {"type": "rule", "big": "The application's limits", "paragraphs": [
    "The application is signed by each adult proposed insured, and by the owner if the owner is someone else.",
    "The application is also where the applicant chooses the premium mode and billing, and can name a payor other than the owner.",
    "A sales representative has no authority to accept a risk, pass on insurability, or change the application, policy or receipt.",
    "If the home office changes the plan, amount, age, gender, class or benefits applied for, it needs the written consent of the owner and the proposed insured."],
   "facts": ["III1-40", "II2-87", "III1-42", "III1-41"]},
  {"type": "cases", "part": "At the table", "cases": [
    P("Dana wants monthly bank drafts, billed to her account. Where does she choose that?", ["On the application", "On the policy after delivery"], 0,
      "Right. Premium mode and billing are chosen on the application.", "Not quite. The application lets the applicant choose mode and billing.", ["II2-87"]),
    P("Ray asks you, \"So I'm approved, right?\" What can you say?", ["Only the insurer decides insurability", "Yes, you're approved"], 0,
      "Right. A producer can't accept the risk or pass on insurability.", "Not quite. The producer has no authority to accept the risk.", ["III1-42"]),
    P("The home office wants to issue Ray's policy at a lower amount than applied for. What does it need?", ["Written consent from Dana and Ray", "Nothing, lower is fine"], 0,
      "Right. Changes to the amount need the owner's and insured's written consent.", "Not quite. Any home office change to the amount needs written consent.", ["III1-41"])]},
  {"type": "traps", "item": "III1-42a", "traps": [
    T(1, "Most picked", "The producer can't accept the risk, so his words don't start coverage."),
    T(2, "Made up", "There's no 30-day rule that makes a producer's promise binding."),
    T(3, "Made up", "Writing it on the receipt doesn't help. He can't change the receipt either.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Dana's adult son will pay the premiums, though Dana owns the policy. Can the application name him?", ["Yes, as a payor other than the owner", "No, the owner must pay"], 0,
      "Right. The application can name a payor other than the owner.", "Not quite. A payor other than the owner can be named.", ["II2-87"]),
    P("The home office moves Ray to a different risk class. Does Dana alone signing off cover it?", ["No, Ray must consent in writing too", "Yes, she's the owner"], 0,
      "Right. Both the owner and the proposed insured must consent.", "Not quite. The proposed insured must consent too.", ["III1-41"])]},
  {"type": "check", "item": "III1-40a"},
  {"type": "check", "item": "III1-41a"},
  {"type": "wrapup", "client": "You'll both sign. I can take the application, but only the insurer decides whether Ray is approved, and any change it makes needs both your written consent."}],
  numbers=["30-day"])

# ---------------- III.2 underwriting words and reinsurance ----------------
L("III.2-03-classify-decline-reinsure", "III.2", 3, "Classify, decline, reinsure",
  ["III2-50", "III2-51", "V2-14", "V2-15"], [
  {"type": "story", "title": "Classify, decline, reinsure", "paragraphs": [
    "Three applications land on an underwriter's desk: a teacher, a commercial diver, and a business owner applying for a very large policy.",
    "Each one shows a different tool underwriting uses."]},
  chat("A client's question", "Client", "Why does my quote change with my age and job?",
       "Because the insurer sorts applicants into rate groups.",
       P("Deciding how rates differ by age, occupation, sex and health, and applying those rules to applications, is:", ["Risk classification", "Reinsurance", "Replacement"], 0,
         "Right. That's risk classification.", "Not quite. That's risk classification.", ["III2-50"])),
  {"type": "rule", "big": "Underwriting tools", "paragraphs": [
    "Risk classification: how an insurer decides rates should differ by characteristics like age, occupation, sex and health, and applies those rules to applications.",
    "Declination: the insurer's rejection of an application, usually for health or occupation.",
    "Reinsurance: an insurer may reinsure the risks it is authorized to insure, moving part of a risk to another insurer.",
    "A domestic insurer needs the commissioner's approval before ceding all or a substantial part of its risks by reinsurance, except reinsurance of single risks or group policies."],
   "facts": ["III2-50", "III2-51", "V2-14", "V2-15"]},
  {"type": "cases", "part": "Sort the desk", "cases": [
    P("The diver's application is rejected because of his occupation. That's a:", ["Declination", "Lapse"], 0,
      "Right. A rejection of the application is a declination.", "Not quite. A lapse ends an existing policy; a rejected application is a declination.", ["III2-51"]),
    P("The business owner's policy is so large the insurer passes part of the risk to another insurer. That's:", ["Reinsurance", "Assignment"], 0,
      "Right. Moving risk to another insurer is reinsurance.", "Not quite. That's reinsurance.", ["V2-14"])]},
  {"type": "traps", "item": "V2-15a", "traps": [
    T(0, "Made up", "Policyholders don't sign off on the insurer's reinsurance."),
    T(1, "Wrong body", "The NAIC writes model laws. The commissioner approves."),
    T(2, "Too broad", "Single risks need no approval, but ceding a substantial part of all its risks does.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("A New Jersey domestic insurer reinsures one single large policy. Does it need the commissioner's approval?", ["No, single risks are excepted", "Yes, always"], 0,
      "Right. Reinsurance of single risks is excepted.", "Not quite. Single risks and group policies are excepted.", ["V2-15"]),
    P("Is charging a 60-year-old more than a 30-year-old for the same coverage part of risk classification?", ["Yes, rates can differ by age", "No, it's unfair discrimination"], 0,
      "Right. Age is a classification characteristic.", "Not quite. Rates differing by age is risk classification.", ["III2-50"])]},
  {"type": "check", "item": "III2-51a"},
  {"type": "check", "item": "V2-14a"},
  {"type": "wrapup", "client": "Your rate reflects your risk class, which depends on things like your age, job and health. The insurer may also reinsure part of a large policy, which doesn't change your coverage."}],
  numbers=["60-year-old", "30-year-old"])

# ---------------- IV.2 who pays for employer plans ----------------
L("IV.2-02-who-pays", "IV.2", 2, "Who pays for employer plans",
  ["IV2-20", "IV2-21", "IV3-20"], [
  {"type": "story", "title": "Who pays for employer plans", "paragraphs": [
    "Nina runs a 40-person company. She's setting up group life for everyone, and a separate deferred compensation plan for two key executives.",
    "Who pays the group premium changes who has to be covered."]},
  chat("Nina's question", "Nina", "Can my employees chip in on the group life premium through payroll?",
       "Yes. The premium can come from you, from them, or both.",
       P("Group life premiums may come from:", ["The employer, the employees, or both", "The employer only", "The employees only"], 0,
         "Right. Either or both.", "Not quite. They can come from the employer, the employees, or both.", ["IV2-21"])),
  {"type": "rule", "big": "Who pays, who's in", "paragraphs": [
    "Group life premiums may be paid from the employer's funds, from funds contributed by insured employees, or from both.",
    "If employees contribute nothing, the policy is noncontributory and must cover all eligible employees, except those who reject it in writing. The insurer may still exclude or limit someone whose evidence of insurability isn't satisfactory.",
    "A nonqualified deferred compensation plan is a plan that defers compensation. The term doesn't include qualified employer plans like 401(a) plans."],
   "facts": ["IV2-21", "IV2-20", "IV3-20"]},
  {"type": "cases", "part": "Nina's choices", "cases": [
    P("Nina pays the whole group premium. Can she cover only the employees who sign up?", ["No, all eligible employees except those who reject it in writing", "Yes, enrollment is optional"], 0,
      "Right. Noncontributory means all eligible employees unless they reject it in writing.", "Not quite. With no employee contributions, all eligible employees are covered unless they reject it in writing.", ["IV2-20"]),
    P("Nina's company also has a 401(a) plan. Is it a nonqualified deferred compensation plan?", ["No, qualified plans are excluded", "Yes, it defers compensation"], 0,
      "Right. Qualified employer plans aren't included.", "Not quite. The term doesn't include qualified employer plans like 401(a) plans.", ["IV3-20"])]},
  {"type": "traps", "item": "IV2-20a", "traps": [
    T(1, "Backwards", "When the employer pays it all, employees don't have to sign up. They're in unless they reject it in writing."),
    T(2, "Made up", "There's no half rule. All eligible employees are covered."),
    T(3, "Too strict", "Coverage isn't conditioned on every employee passing an exam, though the insurer may exclude or limit someone whose evidence of insurability isn't satisfactory.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("One of Nina's employees doesn't want the noncontributory coverage. How does he opt out?", ["By rejecting it in writing", "By not enrolling"], 0,
      "Right. Rejection has to be in writing.", "Not quite. He's covered unless he rejects it in writing.", ["IV2-20"]),
    P("The executives' plan holds back part of their pay until retirement, outside any qualified plan. It's:", ["A nonqualified deferred compensation plan", "A qualified employer plan"], 0,
      "Right. It defers compensation and isn't a qualified plan.", "Not quite. A plan deferring pay outside qualified plans is nonqualified deferred compensation.", ["IV3-20"])]},
  {"type": "check", "item": "IV2-21a"},
  {"type": "check", "item": "IV3-20a"},
  {"type": "wrapup", "client": "If you pay the whole premium, everyone eligible is covered unless they reject it in writing. The executives' plan is nonqualified deferred compensation, separate from your 401(a)."}],
  numbers=["40-person"])

# ---------------- V.1 who regulates ----------------
L("V.1-02-who-regulates", "V.1", 2, "States regulate insurance",
  ["V1-10", "V1-11", "V1-12"], [
  {"type": "story", "title": "States regulate insurance", "paragraphs": [
    "Banks answer to federal regulators. Insurance mostly doesn't. A federal law from 1945 is why."]},
  chat("A new producer's question", "New producer", "So who's actually in charge of insurance, Washington or Trenton?",
       "Mainly the state.",
       P("Under the McCarran-Ferguson Act, the business of insurance is subject to:", ["State laws on regulation and taxation", "Federal law first", "NAIC rules"], 0,
         "Right. State law.", "Not quite. The business of insurance is subject to state laws on its regulation and taxation.", ["V1-10"])),
  {"type": "rule", "big": "The states lead", "paragraphs": [
    "Under the McCarran-Ferguson Act, the business of insurance is subject to state laws on its regulation and taxation.",
    "No federal law overrides a state insurance law unless the federal law specifically relates to the business of insurance.",
    "In New Jersey, the commissioner may order anyone violating Title 17 or 17B to cease and desist, and adopts rules and regulations for the department."],
   "facts": ["V1-10", "V1-11", "V1-12"]},
  {"type": "cases", "part": "Apply it", "cases": [
    P("A general federal law conflicts with a New Jersey insurance law, but says nothing about insurance. Which wins?", ["The state insurance law", "The federal law"], 0,
      "Right. Federal law overrides only if it specifically relates to insurance.", "Not quite. It must specifically relate to the business of insurance to override.", ["V1-11"]),
    P("A company keeps selling after being warned it's violating Title 17B. What can the commissioner do?", ["Order it to cease and desist", "Nothing without a court"], 0,
      "Right. The commissioner can issue a cease and desist order.", "Not quite. The commissioner may order a violator to cease and desist.", ["V1-12"])]},
  {"type": "traps", "item": "V1-11a", "traps": [
    T(1, "Sounds right", "A later federal law doesn't win just by being later. It must specifically relate to insurance."),
    T(2, "Wrong body", "The NAIC has no power to override state law."),
    T(3, "Made up", "Operating in several states doesn't put an insurer under federal law.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Who adopts the rules and regulations for New Jersey's insurance department?", ["The commissioner", "Congress"], 0,
      "Right. The commissioner adopts them.", "Not quite. The commissioner adopts the department's rules and regulations.", ["V1-12"]),
    P("Insurance premium taxes are set by:", ["State law", "Federal law"], 0,
      "Right. Regulation and taxation are left to state law.", "Not quite. The business of insurance is subject to state taxation laws.", ["V1-10"])]},
  {"type": "check", "item": "V1-10a"},
  {"type": "check", "item": "V1-12a"},
  {"type": "wrapup", "client": "Insurance is regulated by the states. Here, that's New Jersey's commissioner, who can order anyone breaking the insurance laws to stop."}],
  numbers=["1945"])

# ---------------- V.2 sales words ----------------
L("V.2-03-sales-words", "V.2", 3, "Consult, solicit, negotiate",
  ["V2-10", "V2-11", "V2-12", "V2-13"], [
  {"type": "story", "title": "Consult, solicit, negotiate", "paragraphs": [
    "New Jersey law gives exact meanings to words people use loosely. Which word fits decides which license and which rules apply."]},
  chat("Rita's question", "Rita", "I charge a fee to review people's policies. I don't sell anything. What am I?",
       "An insurance consultant.",
       P("Someone paid to advise on the benefits, advantages or disadvantages of policies is an:", ["Insurance consultant", "Insurance agent", "Insurer"], 0,
         "Right. An insurance consultant.", "Not quite. Paid advice about policies is the work of an insurance consultant.", ["V2-10"])),
  {"type": "rule", "big": "The words, exactly", "paragraphs": [
    "Insurance consultant: paid to give advice about the benefits, advantages or disadvantages of insurance policies. Attorneys, CPAs and bank trust officers are excluded if they're paid no commission or brokerage fee for it.",
    "Solicit: attempting to sell insurance, or urging a person to apply for a particular kind of insurance from a particular insurer.",
    "Negotiate: conferring with or advising a purchaser about the substantive terms of a particular policy, by someone who sells or obtains insurance for purchasers.",
    "A producer license does not by itself give the holder authority to represent or commit an insurer."],
   "facts": ["V2-10", "V2-11", "V2-12", "V2-13"]},
  {"type": "cases", "part": "Name the act", "cases": [
    P("A producer urges a neighbor to apply for term life with one particular insurer.", ["Soliciting", "Negotiating"], 0,
      "Right. Urging someone to apply with a particular insurer is soliciting.", "Not quite. That's soliciting.", ["V2-11"]),
    P("A producer walks a buyer through the terms and conditions of a specific policy.", ["Negotiating", "Soliciting"], 0,
      "Right. Conferring about the terms of a particular policy is negotiating.", "Not quite. That's negotiating.", ["V2-12"]),
    P("A CPA advises a client on his life policies as part of tax work and is paid no commission. Is she an insurance consultant?", ["No, CPAs paid no commission are excluded", "Yes"], 0,
      "Right. CPAs paid no commission are excluded.", "Not quite. Attorneys, CPAs and bank trust officers are excluded if they're paid no commission or brokerage fee for it.", ["V2-10"])]},
  {"type": "traps", "item": "V2-13a", "traps": [
    T(0, "Most picked", "A license alone doesn't let him represent or commit any insurer."),
    T(2, "Sounds right", "Being licensed in New Jersey doesn't give him authority with every insurer here."),
    T(3, "Made up", "A client's waiver can't create authority to commit an insurer.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Does a producer license by itself let you commit an insurer to a risk?", ["No", "Yes"], 0,
      "Right. The license alone doesn't give that authority.", "Not quite. A license alone doesn't authorize representing or committing an insurer.", ["V2-13"]),
    P("A bank trust officer earns commissions on insurance advice. Is the exclusion still available to him?", ["No, the exclusion is for those paid no commission", "Yes, bank trust officers are always excluded"], 0,
      "Right. The exclusion covers those paid no commission.", "Not quite. The exclusion applies only when no commission is paid.", ["V2-10"])]},
  {"type": "check", "item": "V2-11a"},
  {"type": "check", "item": "V2-12a"},
  {"type": "wrapup", "client": "As a fee-based adviser who doesn't sell, you're an insurance consultant under New Jersey law."}])

# ---------------- V.3 appointments and surplus lines ----------------
L("V.3-09-appointments", "V.3", 9, "Appointed, canceled, surplus lines",
  ["V3-50", "V3-51", "V3-52"], [
  {"type": "story", "title": "Appointed, canceled, surplus lines", "paragraphs": [
    "Your license says you may sell. An insurer's appointment says you may sell for it. And some coverage can only be placed with insurers that aren't authorized here at all."]},
  chat("Your question", "You", "I'm licensed. How does an insurer actually make me its agent?",
       "By written contract, with a notice of appointment filed.",
       P("An insurer appoints a licensed producer as its agent by:", ["Written contract, with a notice of appointment filed", "A handshake", "The producer's own filing"], 0,
         "Right. Written contract, notice filed with the commissioner.", "Not quite. It takes a written contract and a notice of appointment filed with the commissioner.", ["V3-51"])),
  {"type": "rule", "big": "Appointments", "paragraphs": [
    "An insurer appoints a licensed producer as its agent by written contract, and files a notice of appointment with the commissioner.",
    "When an agency contract is canceled, the insurer files notice of cancellation within 15 days, and the appointment doesn't end until the notice is filed.",
    "A surplus lines producer is authorized to sell, solicit or negotiate coverage with unauthorized insurers under the surplus lines law."],
   "facts": ["V3-51", "V3-52", "V3-50"]},
  {"type": "cases", "part": "Apply it", "cases": [
    P("An insurer cancels your contract on June 1 but doesn't file the notice until June 12. When did your appointment end?", ["June 12, when the notice was filed", "June 1"], 0,
      "Right. It doesn't end until the notice is filed.", "Not quite. The appointment ends when the notice is filed.", ["V3-52"]),
    P("A risk no authorized insurer will take needs coverage from an unauthorized insurer. Who can place it?", ["A surplus lines producer", "Any licensed producer"], 0,
      "Right. That's what the surplus lines license is for.", "Not quite. Placing coverage with unauthorized insurers takes a surplus lines producer.", ["V3-50"])]},
  {"type": "traps", "item": "V3-52a", "traps": [
    T(0, "Too short", "June 6 is only 5 days. The rule allows 15."),
    T(1, "Too long", "July 1 is 30 days out. Notice is due within 15."),
    T(3, "Too long", "Notice is due within 15 days, not months later.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Does a verbal agreement with an insurer make you its appointed agent?", ["No, it takes a written contract", "Yes, if a notice is filed"], 0,
      "Right. The appointment is by written contract.", "Not quite. A written contract is required, plus the filed notice.", ["V3-51"]),
    P("Within how many days must an insurer file notice of cancellation of an agency contract?", ["15", "30"], 0,
      "Right. 15 days.", "Not quite. It's within 15 days.", ["V3-52"])]},
  {"type": "check", "item": "V3-50a"},
  {"type": "check", "item": "V3-51a"},
  {"type": "wrapup", "client": "I'm appointed with this insurer by written contract, so I can place your policy with it."}],
  numbers=["June 1", "June 12", "June 6", "5 days", "July 1", "30"])

# ---------------- V.4 branch offices, names, privacy notice ----------------
L("V.4-05-office-name-notice", "V.4", 5, "Your office, your name, your notice",
  ["V4-70", "V4-71", "V4-72", "V4-73"], [
  {"type": "story", "title": "Your office, your name, your notice", "paragraphs": [
    "Carlos is opening a second office in Trenton for his agency. He has a sign on order, an assistant hired, and his first appointments booked.",
    "Three rules decide whether he's ready: registering the branch, staffing it, and naming it. A fourth covers what he tells clients about their information."]},
  chat("Carlos's question", "Carlos", "We open next month. Can I register the branch after we're up and running?",
       "No. Register it before you open.",
       P("A branch office must be registered:", ["Within 30 days before business is first conducted there", "Within 30 days after opening", "At license renewal"], 0,
         "Right. Within 30 days before.", "Not quite. It's within 30 days before business is first conducted there.", ["V4-70"])),
  {"type": "rule", "big": "Office rules", "paragraphs": [
    "A producer must register a branch office with the Department within 30 days before business is first conducted there.",
    "A branch office may not engage in insurance-related conduct unless at least one licensed individual producer is present.",
    "If an agency's business name includes \"insurance,\" it must be joined with a word like \"agency\" or \"brokerage.\"",
    "An insurer or agent gives a written notice of information practices: at delivery if information comes only from the applicant or public records, or when collection starts if it comes from other sources."],
   "facts": ["V4-70", "V4-71", "V4-72", "V4-73"]},
  {"type": "cases", "part": "Carlos's checklist", "cases": [
    P("Carlos is at a client meeting and only his unlicensed assistant is at the branch. Can she quote policies?", ["No, a licensed producer must be present", "Yes, for existing clients"], 0,
      "Right. At least one licensed producer has to be there.", "Not quite. No insurance conduct without a licensed producer present.", ["V4-71"]),
    P("Which sign can Carlos put up?", ["Trenton Insurance Agency", "Trenton Insurance"], 0,
      "Right. \"Insurance\" joined with \"agency.\"", "Not quite. \"Insurance\" has to be joined with a word like \"agency.\"", ["V4-72"]),
    P("The insurer will order an investigative report on an applicant. When does she get the notice of information practices?", ["When collection starts", "At delivery"], 0,
      "Right. Other sources mean notice when collection starts.", "Not quite. With outside sources, notice comes when collection starts.", ["V4-73"])]},
  {"type": "traps", "item": "V4-72a", "traps": [
    T(0, "Most picked", "\"Insurance\" alone isn't enough. It must be joined with a word like \"agency.\""),
    T(2, "Misleading", "A name suggesting a government department misleads the public."),
    T(3, "Wrong kind", "\"Company\" suggests an insurer, not an agency.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("All the information on an application comes from the applicant herself. When is the notice of information practices given?", ["At delivery", "When collection starts"], 0,
      "Right. Applicant-only or public records means notice at delivery.", "Not quite. With applicant-only information, notice can come at delivery.", ["V4-73"]),
    P("Carlos opens the branch, then registers it 2 weeks later. Did he comply?", ["No, it's due within 30 days before", "Yes, within 30 days"], 0,
      "Right. Registration comes before, not after.", "Not quite. The window is within 30 days before business starts.", ["V4-70"])]},
  {"type": "check", "item": "V4-70a"},
  {"type": "check", "item": "V4-71a"},
  {"type": "wrapup", "client": "Register the branch before you open, keep a licensed producer there whenever it's doing business, and call it an agency, not just \"insurance.\""}],
  numbers=["2 weeks"])

# ---------------- VI.3 annuity best interest ----------------
L("VI.3-04-best-interest", "VI.3", 4, "Annuities: the consumer's best interest",
  ["VI3-60", "VI3-61", "VI3-62"], [
  {"type": "story", "title": "Annuities: the consumer's best interest", "paragraphs": [
    "Helen, 68, has an annuity she bought 3 years ago. Another producer is urging her to swap it for a new one.",
    "New Jersey holds every annuity recommendation to one standard."]},
  chat("Helen's question", "Helen", "He says the new one is better. How do I know he's thinking about me?",
       "The law says he has to.",
       P("When recommending an annuity, a producer must act in:", ["The consumer's best interest", "The insurer's interest", "Whatever way pays most"], 0,
         "Right. The consumer's best interest.", "Not quite. The standard is the consumer's best interest.", ["VI3-60"])),
  {"type": "rule", "big": "Best interest", "paragraphs": [
    "When recommending an annuity, a producer must act in the consumer's best interest, without putting the producer's or insurer's financial interest ahead of the consumer's.",
    "In an exchange or replacement, the producer considers surrender charges, lost benefits, new fees, and any other exchange within the preceding 60 months.",
    "The best interest rule doesn't require recommending the annuity with the lowest compensation."],
   "facts": ["VI3-60", "VI3-61", "VI3-62"]},
  {"type": "cases", "part": "Helen's swap", "cases": [
    P("Helen's current annuity has a surrender charge. Must the producer weigh it?", ["Yes, surrender charges are considered", "No, only the new product matters"], 0,
      "Right. Surrender charges are part of the review.", "Not quite. Surrender charges, lost benefits and new fees are all considered.", ["VI3-61"]),
    P("Helen's annuity came from an exchange 3 years ago. Does the producer consider that?", ["Yes, it's within the preceding 60 months", "No, only the last 12 months count"], 0,
      "Right. 3 years is inside the 60-month look-back.", "Not quite. Exchanges within the preceding 60 months are considered.", ["VI3-61"])]},
  {"type": "traps", "item": "VI3-62a", "traps": [
    T(0, "Overreach", "The rule doesn't require recommending the lowest-paying annuity."),
    T(2, "Made up", "There's no waiver for this. Lowest compensation simply isn't required."),
    T(3, "Made up", "Nothing requires showing the highest-paying product first.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("A producer recommends the annuity that pays him more, because it truly fits Helen best. Is that a violation by itself?", ["No, if it's in her best interest", "Yes, he must pick the lowest commission"], 0,
      "Right. Lowest compensation isn't required; her best interest is.", "Not quite. The rule doesn't require the lowest compensation.", ["VI3-62"]),
    P("A producer puts the insurer's sales goal ahead of Helen's needs. Is that allowed?", ["No", "Yes, if she signs"], 0,
      "Right. The insurer's financial interest can't come first.", "Not quite. Neither the producer's nor the insurer's financial interest may come ahead of hers.", ["VI3-60"])]},
  {"type": "check", "item": "VI3-60a"},
  {"type": "check", "item": "VI3-61a"},
  {"type": "wrapup", "client": "Before any swap, I'll look at your surrender charges, the benefits you'd lose, new fees, and your earlier exchange, and recommend only what's in your best interest."}],
  numbers=["68", "3 years", "12 months"])

# ---------------- VI.3 advertising ----------------
L("VI.3-05-advertising", "VI.3", 5, "Ads: who's responsible, what's misleading",
  ["VI3-63", "VI3-64", "VI3-65", "VI3-66"], [
  {"type": "story", "title": "Ads: who's responsible, what's misleading", "paragraphs": [
    "Tom, a producer, writes a flyer for an insurer's whole life policy. His headline: \"The Family Savings Plan. Love it or your money back!\"",
    "Two things are wrong with it, and it's not only Tom's problem."]},
  chat("Tom's question", "Tom", "I wrote the flyer myself. That makes it my responsibility, not the insurer's, right?",
       "No. The insurer that sponsors it is responsible.",
       P("Every life or annuity advertisement is the responsibility of:", ["The insurer sponsoring it", "Whoever wrote it", "The publisher"], 0,
         "Right. The sponsoring insurer, no matter who wrote it.", "Not quite. The insurer sponsoring the ad is responsible, no matter who wrote it.", ["VI3-63"])),
  {"type": "rule", "big": "Advertising rules", "paragraphs": [
    "Every life or annuity advertisement is the responsibility of the insurer sponsoring it, no matter who wrote it.",
    "An ad may not call a policy an \"investment\" or \"savings plan\" in a way that misleads buyers into thinking they get something other than a policy.",
    "Offering a refund if the buyer isn't satisfied does not cure a misleading advertisement.",
    "Insurers keep group, blanket and franchise advertisements in their advertising file for five years from last use."],
   "facts": ["VI3-63", "VI3-65", "VI3-66", "VI3-64"]},
  {"type": "cases", "part": "Fix Tom's flyer", "cases": [
    P("\"The Family Savings Plan\" makes readers think they're opening a savings account. Allowed?", ["No, it's misleading", "Yes, whole life has cash value"], 0,
      "Right. Calling it a savings plan that way misleads buyers.", "Not quite. It can't mislead buyers into thinking they get something other than a policy.", ["VI3-65"]),
    P("Does \"your money back\" make the misleading headline acceptable?", ["No, a refund offer doesn't cure it", "Yes"], 0,
      "Right. A refund offer doesn't fix a misleading ad.", "Not quite. A refund offer does not cure a misleading ad.", ["VI3-66"])]},
  {"type": "traps", "item": "VI3-65a", "traps": [
    T(1, "Most picked", "Cash value doesn't make it a savings account. Calling it one that way misleads buyers."),
    T(2, "Made up", "A footnote doesn't fix a misleading name."),
    T(3, "Made up", "Being a mutual insurer changes nothing here.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("An insurer's group life ad was last used in 2026. Until when does it stay in the advertising file?", ["Five years from that last use", "One year"], 0,
      "Right. Five years from last use.", "Not quite. Group, blanket and franchise ads are kept five years from last use.", ["VI3-64"]),
    P("A marketing firm wrote the insurer's annuity ad. Who answers for it?", ["The insurer sponsoring it", "The marketing firm only"], 0,
      "Right. The sponsoring insurer, no matter who wrote it.", "Not quite. Responsibility stays with the sponsoring insurer.", ["VI3-63"])]},
  {"type": "check", "item": "VI3-63a"},
  {"type": "check", "item": "VI3-66a"},
  {"type": "wrapup", "client": "Every ad you see for this policy is the insurer's responsibility. It's life insurance with cash value, not a savings account."}],
  numbers=["2026"])

# ---------------- III.2 risk classes and MIB ----------------
L("III.2-04-risk-classes", "III.2", 4, "Preferred, standard, rated",
  ["III2-52", "III2-53", "III2-54"], [
  {"type": "story", "title": "Preferred, standard, rated", "paragraphs": [
    "Three friends apply for the same policy on the same day: Ana runs marathons, Ben is in average health, and Chris flies his own small plane on weekends.",
    "Same product, three different outcomes. The underwriter sorts each one into a class."]},
  chat("Ben's question", "Ben", "Why did Ana get a better rate than me? We're the same age.",
       "Her health put her in a more favorable class.",
       P("An applicant more favorable than the requirements most policies are issued on may be classified as:", ["Preferred risk", "Standard risk", "Rated"], 0,
         "Right. Preferred.", "Not quite. More favorable than standard may be preferred.", ["III2-52"])),
  {"type": "rule", "big": "Risk classes", "paragraphs": [
    "A standard risk meets the physical, occupational and other requirements most of the insurer's policies are issued on.",
    "More favorable applicants may be classified as preferred risks. Less favorable ones may be rated, or refused coverage altogether.",
    "A rated policy is issued with an additional premium to cover extra risk, such as impaired health, a hazardous occupation or hobby, or being a private pilot.",
    "MIB collects information about medical conditions and hazardous avocations and, with the applicant's authorization, reports it to insurers underwriting individual life and health coverage."],
   "facts": ["III2-52", "III2-53", "III2-54"]},
  {"type": "cases", "part": "Sort the three", "cases": [
    P("Ben fits the requirements most of the insurer's policies are issued on. He's a:", ["Standard risk", "Preferred risk"], 0,
      "Right. Standard.", "Not quite. Meeting the usual requirements is standard.", ["III2-52"]),
    P("Chris is a private pilot. The insurer offers coverage with an additional premium. His policy is:", ["Rated", "Standard"], 0,
      "Right. An additional premium for extra risk makes it rated.", "Not quite. Extra premium for extra risk is a rated policy.", ["III2-53"]),
    P("Does the insurer need Chris's authorization to get his information from MIB?", ["Yes, MIB reports with the applicant's authorization", "No"], 0,
      "Right. MIB reports with the applicant's authorization.", "Not quite. MIB reports to insurers with the applicant's authorization.", ["III2-54"])]},
  {"type": "traps", "item": "III2-53a", "traps": [
    T(0, "Backwards", "Preferred is for more favorable applicants, not extra risk."),
    T(1, "Too far", "He was offered coverage, so it wasn't declined."),
    T(2, "Mixed up", "A standard policy has no additional premium for extra risk.")]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Ana took up skydiving. Which class is that hobby likely to push her toward?", ["Rated", "Preferred"], 0,
      "Right. A hazardous hobby is extra risk, which can mean a rated policy.", "Not quite. A hazardous hobby can lead to a rated policy.", ["III2-53"]),
    P("Does MIB report for group life underwriting?", ["No, it reports for individual coverage", "Yes, for all coverage"], 0,
      "Right. Its reports are for individual, not group, underwriting.", "Not quite. MIB reports for underwriting individual coverage.", ["III2-54"])]},
  {"type": "check", "item": "III2-52a"},
  {"type": "check", "item": "III2-54a"},
  {"type": "wrapup", "client": "Your rate depends on your risk class. Healthier than usual can mean preferred; extra risk like flying your own plane can mean a rated policy with an added premium."}])
