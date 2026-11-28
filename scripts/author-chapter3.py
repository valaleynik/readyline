"""Chapter III lessons (applications, replacement, underwriting rules, free look, do-not-call)."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "exams", "nj-life", "lessons")

def P(question, options, answer, right, wrong, facts, setup=None):
    p = {"question": question, "options": options, "answer": answer, "right": right, "wrong": wrong, "facts": facts}
    if setup: p["setup"] = setup
    return p
def me(text): return {"who": "You", "me": True, "text": text}
def save(L):
    json.dump(L, open(os.path.join(D, f"{L['id']}.json"), "w"), indent=2, ensure_ascii=False)

# ======================= III.1 applications and replacement =======================
save({"id": "III.1-01-the-application", "exam": "nj-life", "topic": "III.1", "order": 1, "title": "The application: who can touch it", "length": "long",
 "facts": ["III1-01", "III1-02", "III1-03", "III1-04", "III1-05"], "storyNumbers": ["44", "two pounds"],
 "blocks": [
  {"type": "story", "title": "The application: who can touch it", "paragraphs": [
    "Nadia is a new producer. She's reviewing Marcus's life application before sending it in, and she spots a blank: he skipped the tobacco question.",
    "She's pretty sure he doesn't smoke. It would take two seconds to check the box herself."]},
  {"type": "chat", "part": "Part 1 · The blank box", "lines": [
    {"who": "Nadia", "text": "He told me at lunch he's never smoked. Can I just fill it in?"},
    {"who": "You, her manager", "me": True, "text": "Stop. Whose application is it?"}],
   "ask": P("Before anyone but Marcus changes his written application, New Jersey requires:", ["Marcus's written consent", "The insurer's approval", "Nadia's initials next to the change"], 0,
     "Right. No one but the applicant may alter it without the applicant's written consent.", "Not quite. No one other than the applicant may alter it without the applicant's written consent.", ["III1-01"])},
  {"type": "rule", "big": "Only the applicant", "paragraphs": [
    "No one other than the applicant may alter a written application without the applicant's written consent.",
    "The one exception: the insurer may add notes for administrative purposes, clearly marked as not coming from the applicant.",
    "And on written request after a reinstatement or renewal, the insurer must provide a copy of that application within 30 days."],
   "facts": ["III1-01", "III1-02", "III1-05"]},
  {"type": "traps", "item": "III1-01a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "The insurer can't approve changes to the applicant's answers. Only the applicant can."},
    {"option": 2, "tag": "Wrong person", "why": "The beneficiary has no say over the application. It's the applicant's."},
    {"option": 3, "tag": "Sounds official", "why": "Initialing and telling him afterward is still altering it without his written consent."}]},
  {"type": "predict", "part": "Part 2 · A small mistake", "title": "Marcus, 44, wrote his weight two pounds lighter than the truth. At his real weight the insurer would have issued the same policy at the same premium. He dies within the contestable period.",
   "question": "Can the insurer deny the claim over that answer?", "options": ["No, it didn't affect the risk", "Yes, any false statement voids it", "Yes, but it refunds premiums"], "answer": 0,
   "right": "Right. A false statement only bars recovery if it materially affected acceptance of the risk or the hazard assumed.", "wrong": "Not quite. A false statement bars recovery only if it was material to accepting the risk or the hazard assumed.", "facts": ["III1-03"]},
  {"type": "cases", "part": "Part 3 · In court", "cases": [
    P("The insurer wants to use Marcus's application as evidence in a lawsuit. It can, only if:", ["A copy was attached to or endorsed on the policy when issued", "He signed it in front of the producer", "The insurer kept the original"], 0,
      "Right. Otherwise the application isn't admissible.", "Not quite. It's admissible only if a copy was attached to or endorsed on the policy when issued.", ["III1-04"]),
    P("Which of these may the insurer add to the application on its own?", ["An office code marked as not from the applicant", "A missing medical answer from the producer's notes", "A corrected date of birth"], 0,
      "Right. Administrative insertions only, marked clearly as not the applicant's.", "Not quite. Only administrative insertions clearly marked as not attributable to the applicant.", ["III1-02"])]},
  {"type": "check", "item": "III1-03a"},
  {"type": "check", "item": "III1-05a"},
  {"type": "wrapup", "story": me("Nadia, send it back to Marcus to answer himself, or get his written consent first. It's his application, not ours."),
   "client": "Your application is yours. No one can change your answers without your written consent."}]})

save({"id": "III.1-02-minors", "exam": "nj-life", "topic": "III.1", "order": 2, "title": "When a teenager can sign", "length": "short",
 "facts": ["III1-06", "III1-07"], "storyNumbers": ["16", "17", "$1,500", "$3,000", "14", "18"],
 "blocks": [
  {"type": "story", "title": "When a teenager can sign", "paragraphs": [
    "Minors usually can't sign binding contracts. New Jersey makes an exception for insurance, starting at a specific age."]},
  {"type": "rule", "big": "15", "paragraphs": [
    "A minor at least 15 years old may contract for life insurance or annuities on his own life, or on someone he has an insurable interest in.",
    "A minor 15 or older with no appointed guardian may give a valid receipt for insurance payments totaling up to $2,000 a year."],
   "facts": ["III1-06", "III1-07"]},
  {"type": "cases", "cases": [
    P("Leo is 16 and wants a policy on his own life. Can he contract for it?", ["Yes, he's at least 15", "No, he must be 18", "Only with a guardian's signature"], 0,
      "Right. 15 is the age.", "Not quite. A minor at least 15 years old may contract for insurance on his own life.", ["III1-06"]),
    P("Ava, 17, is a beneficiary with no guardian. This year she's owed $3,000. Can she give a valid receipt for all of it?", ["No, only up to $2,000 a year", "Yes, any amount", "No, nothing until she's 18"], 0,
      "Right. Her receipt is good for up to $2,000 a year.", "Not quite. Up to $2,000 a year, if no guardian has been appointed.", ["III1-07"]),
    P("A 14-year-old wants to buy a policy on his own life. Can he contract for it himself?", ["No, he must be at least 15", "Yes"], 0,
      "Right. Not until 15.", "Not quite. The minimum age is 15.", ["III1-06"])]},
  {"type": "check", "item": "III1-06a"},
  {"type": "check", "item": "III1-07a"},
  {"type": "wrapup", "client": "At 15 you can buy life insurance on yourself, and collect up to $2,000 a year in payments without a guardian."}]})

save({"id": "III.1-03-replacement", "exam": "nj-life", "topic": "III.1", "order": 3, "title": "Replacing a policy: the producer's job", "length": "long",
 "facts": ["III1-20", "III1-21", "III1-30", "III1-31", "III1-32", "III1-33"], "storyNumbers": ["61", "22 years"],
 "blocks": [
  {"type": "story", "title": "Replacing a policy: the producer's job", "paragraphs": [
    "Frank is 61 and has owned a whole life policy for 22 years. A new producer, Dana, has shown him a policy with a lower premium.",
    "Frank is ready to sign today and cancel the old one tonight."]},
  {"type": "chat", "part": "Part 1 · Frank's plan", "lines": [
    {"who": "Frank", "text": "I'll call my old company tonight and cancel. No point paying for two."},
    {"who": "You, his producer", "me": True, "text": "Please don't, not yet."}],
   "ask": P("When should Frank cancel the old policy?", ["After the new policy has been received", "Tonight, once the application is signed", "When the first new premium is paid"], 0,
     "Right. Never cancel the old one until the new policy is in hand.", "Not quite. He shouldn't cancel the old policy until the new one has been received.", ["III1-20"])},
  {"type": "rule", "big": "Don't cancel first", "paragraphs": [
    "Never cancel the old policy until the new one has been received.",
    "Replacing can be costly: early premiums on the old policy went to the insurer's selling and issuing costs, and a new policy may charge them all over again."],
   "facts": ["III1-20", "III1-21"]},
  {"type": "rule", "title": "What the producer must do", "paragraphs": [
    "With every application, the producer submits a statement signed by the applicant and producer on whether the applicant has existing policies. If the answer is no, the producer's replacement duties are done.",
    "If there is existing coverage, the producer presents the replacement notice and offers to read it, no later than when the application is taken.",
    "Both the applicant and the producer sign the notice, and it stays with the applicant.",
    "The producer also gives the applicant the original or a copy of all sales material when the application is completed."],
   "facts": ["III1-30", "III1-31", "III1-32", "III1-33"]},
  {"type": "predict", "part": "Part 2 · A different client", "title": "Rosa signs the existing-coverage statement saying she has no other life policies or annuities.",
   "question": "What else must the producer do about replacement?", "options": ["Nothing, her replacement duties are complete", "Read the replacement notice aloud anyway", "Notify every insurer Rosa has used"], "answer": 0,
   "right": "Right. A 'no' on the signed statement completes the producer's replacement duties.", "wrong": "Not quite. If the answer is no, the producer's replacement duties are complete.", "facts": ["III1-30"]},
  {"type": "traps", "item": "III1-32a", "traps": [
    {"option": 1, "tag": "Most picked", "why": "The producer signs too. Both names go on the notice."},
    {"option": 2, "tag": "Half right", "why": "The applicant signs as well, and keeps it."},
    {"option": 3, "tag": "Wrong party", "why": "The existing insurer doesn't sign the notice. It's the applicant and the producer."}]},
  {"type": "cases", "part": "Part 3 · Frank's paperwork", "cases": [
    P("Dana used a brochure and a printed illustration with Frank. When must he get them, or copies?", ["When the application is completed", "When the policy is delivered", "Only if he asks"], 0,
      "Right. At the time the application is completed.", "Not quite. The original or a copy of all sales material goes to him when the application is completed.", ["III1-33"]),
    P("Who keeps the signed replacement notice?", ["Frank", "Dana", "The new insurer"], 0,
      "Right. It's left with the applicant.", "Not quite. The notice stays with the applicant.", ["III1-32"])]},
  {"type": "check", "item": "III1-30a"},
  {"type": "check", "item": "III1-31a"},
  {"type": "wrapup", "story": me("Frank, let's read this replacement notice together and sign it. Keep paying the old policy until the new one is in your hands."),
   "client": "Replacing a policy can cost you, because you may pay the up-front costs twice. Never cancel the old one until the new one arrives."}]})

save({"id": "III.1-04-replacement-insurers", "exam": "nj-life", "topic": "III.1", "order": 4, "title": "Replacing a policy: what the insurers owe you", "length": "short",
 "facts": ["III1-34", "III1-35", "III1-36", "III1-37"], "storyNumbers": ["14 months"],
 "blocks": [
  {"type": "story", "title": "Replacing a policy: what the insurers owe you", "paragraphs": [
    "Once a replacement application is in, both insurers have jobs, and the new owner gets extra protection."]},
  {"type": "rule", "big": "Five days, 30 days", "paragraphs": [
    "The replacing insurer must notify each existing insurer within five business days of receiving a completed application that indicates replacement.",
    "The existing insurer then has five business days to tell the owner in writing about the right to get information on the existing policy's values.",
    "The owner has 30 days from delivery to return the new policy for an unconditional full refund.",
    "If the new insurer is the same as, or affiliated with, the old one, it must credit the time already served under the old policy's incontestability and suicide periods."],
   "facts": ["III1-34", "III1-37", "III1-35", "III1-36"]},
  {"type": "numbers", "title": "Three replacement numbers", "rows": [
    {"value": "Five business days", "label": "New insurer notifies the existing insurer", "fact": "III1-34"},
    {"value": "Five business days", "label": "Existing insurer tells the owner about policy values", "fact": "III1-37"},
    {"value": "30 days", "label": "Owner can return the new policy for a full refund", "fact": "III1-35"}]},
  {"type": "cases", "cases": [
    P("A 14 months old policy is replaced by a new one from the same insurer. The new policy's suicide period:", ["Credits the 14 months already served", "Starts over", "Is waived"], 0,
      "Right. Same or affiliated insurer: time already served counts.", "Not quite. The same or an affiliated insurer must credit the time already elapsed.", ["III1-36"])]},
  {"type": "check", "item": "III1-34a"},
  {"type": "check", "item": "III1-35a"},
  {"type": "wrapup", "client": "If you replace a policy, you have 30 days after delivery to change your mind and get every dollar back."}]})

# ======================= III.2 underwriting rules =======================
save({"id": "III.2-01-consumer-reports", "exam": "nj-life", "topic": "III.2", "order": 1, "title": "When the insurer checks up on you", "length": "long",
 "facts": ["III2-01", "III2-02", "III2-03", "III2-04", "III2-05", "III2-06", "III2-07"], "storyNumbers": ["$2 million", "10", "30", "45", "90"],
 "blocks": [
  {"type": "story", "title": "When the insurer checks up on you", "paragraphs": [
    "Elena applied for a $2 million policy. A week later her neighbor mentions that someone called asking about her habits and reputation.",
    "Then a letter arrives: her application has been declined."]},
  {"type": "chat", "part": "Part 1 · Elena calls", "lines": [
    {"who": "Elena", "text": "Someone was asking my neighbors about me? Is that even legal?"},
    {"who": "You, her producer", "me": True, "text": "It is. It has a name, and rules."}],
   "ask": P("A report built from interviews about someone's character, reputation and way of living is:", ["An investigative consumer report", "An attending physician statement", "A motor vehicle record"], 0,
     "Right. It covers character, general reputation, personal characteristics and mode of living.", "Not quite. That's an investigative consumer report.", ["III2-03"])},
  {"type": "rule", "big": "3 and 5", "paragraphs": [
    "Written disclosure of an investigative consumer report must be mailed or delivered to the consumer no later than 3 days after the report is first requested.",
    "If the consumer asks in writing, the nature and scope of the investigation must be explained in writing within 5 days."],
   "facts": ["III2-01", "III2-02"]},
  {"type": "traps", "item": "III2-03a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "The Medical Information Bureau holds medical history, not neighbor interviews."},
    {"option": 1, "tag": "Too narrow", "why": "A driving record doesn't involve talking to neighbors and coworkers."},
    {"option": 2, "tag": "Wrong source", "why": "That comes from the applicant's doctor, not people who know him."}]},
  {"type": "rule", "title": "If it leads to a decline", "paragraphs": [
    "An insurer that takes adverse action based in whole or part on a consumer report must notify the consumer.",
    "The notice must say the reporting agency didn't make the decision and can't give the specific reasons.",
    "It must tell the consumer of the right to a free copy of the report, requested within 60 days, and the right to dispute it with the reporting agency."],
   "facts": ["III2-04", "III2-05", "III2-06", "III2-07"]},
  {"type": "predict", "part": "Part 2 · The decline letter", "question": "Elena thinks the report is wrong. Who does she dispute it with?",
   "options": ["The consumer reporting agency", "The insurer's underwriters", "The insurance commissioner"], "answer": 0,
   "right": "Right. Disputes go to the consumer reporting agency.", "wrong": "Not quite. She disputes the report's accuracy with the consumer reporting agency.", "facts": ["III2-07"]},
  {"type": "numbers", "part": "Part 3 · Three numbers", "title": "Consumer report deadlines", "rows": [
    {"value": "3 days", "label": "Disclose the report after it's first requested", "fact": "III2-01"},
    {"value": "5 days", "label": "Explain its nature and scope, on written request", "fact": "III2-02"},
    {"value": "60 days", "label": "To request a free copy after adverse action", "fact": "III2-06"}]},
  {"type": "check", "item": "III2-01a"},
  {"type": "check", "item": "III2-05a"},
  {"type": "wrapup", "story": me("Elena, you can get a free copy of the report if you ask within 60 days, and dispute anything wrong with the agency that made it."),
   "client": "If an insurer turns you down based on a consumer report, you'll be told, and you can see the report for free and dispute it."}]})

save({"id": "III.2-02-fair-discrimination", "exam": "nj-life", "topic": "III.2", "order": 2, "title": "What can and can't change your rate", "length": "short",
 "facts": ["III2-20", "III2-21", "III2-30", "III2-31", "III2-40"], "storyNumbers": [],
 "blocks": [
  {"type": "story", "title": "What can and can't change your rate", "paragraphs": [
    "Underwriting sorts people into risk classes. New Jersey says which differences are fair game and which aren't."]},
  {"type": "rule", "big": "Same class, same rate", "paragraphs": [
    "No one may discriminate in issuing or rating life insurance because of race, creed, color, national origin or ancestry.",
    "Unfair discrimination is barred between people of the same class and equal life expectancy. Rating different risk classes differently is allowed.",
    "Refusing, limiting or rating coverage solely because of blindness or another impairment is unfair, unless based on sound actuarial principles or actual or reasonably anticipated experience."],
   "facts": ["III2-20", "III2-21", "III2-30"]},
  {"type": "cases", "cases": [
    P("Which can't be a reason for a higher premium?", ["Ancestry", "Tobacco use", "A hazardous hobby"], 0,
      "Right. Ancestry is off limits.", "Not quite. Race, creed, color, national origin and ancestry can't be used.", ["III2-20"]),
    P("Two applicants in the same class and health. One pays more because of which agent sent the application. That's:", ["Unfair discrimination within a class", "Fine, agents can negotiate"], 0,
      "Right. Same class and life expectancy means no unfair difference.", "Not quite. It's unfair discrimination between people of the same class.", ["III2-21"]),
    P("An insurer accepts nonsmokers whose mortality risk is at least as high as smokers'. Can it refuse all smokers?", ["No", "Yes"], 0,
      "Right. It can't refuse smokers if it accepts equally risky nonsmokers.", "Not quite. It may not refuse smokers in that case.", ["III2-31"]),
    P("A smoker quits and asks to be reclassified as a nonsmoker. The policy must disclose possible downsides, such as:", ["A new contestability period", "Losing the cash value"], 0,
      "Right. And the reclassification follows the insurer's underwriting rules at the time.", "Not quite. It must disclose downsides like a new contestability period.", ["III2-40"])]},
  {"type": "check", "item": "III2-20a"},
  {"type": "check", "item": "III2-21a"},
  {"type": "wrapup", "client": "Your rate can reflect real risk differences, like smoking or health. It can never reflect your race, religion, national origin or ancestry."}]})

# ======================= III.3 free look and disclosure =======================
save({"id": "III.3-01-free-look", "exam": "nj-life", "topic": "III.3", "order": 1, "title": "Changing your mind: the free look", "length": "long",
 "facts": ["III3-01", "III3-02", "III3-03", "III3-04", "III3-05", "III3-06", "III1-35", "III3-10", "III3-11", "III3-12"], "storyNumbers": ["day 7", "June 3", "June 10", "June 13", "June 20", "$900", "$40", "$940"],
 "blocks": [
  {"type": "story", "title": "Changing your mind: the free look", "paragraphs": [
    "Jamal's new life policy was issued June 3. His producer hand-delivered it June 10.",
    "After reading it at home, he isn't sure it's right for him. He paid $900 plus a $40 policy fee."]},
  {"type": "chat", "part": "Part 1 · Jamal's question", "lines": [
    {"who": "Jamal", "text": "Is it too late to back out? I've had it a few days."},
    {"who": "You, his producer", "me": True, "text": "No. You have a free look period."}],
   "ask": P("A new individual life policy's free look must last at least:", ["10 days after he receives it", "10 days after issue", "30 days after issue"], 0,
     "Right. At least 10 days, counted from receipt.", "Not quite. At least 10 days after he receives the policy.", ["III3-01", "III3-02"])},
  {"type": "rule", "big": "10 days from receipt", "paragraphs": [
    "An individual life policy gives the policyholder at least 10 days after receiving it to cancel for a prompt refund.",
    "The clock starts when the policyholder receives it, not on the issue date.",
    "The refund is all premium paid, including policy fees and other charges. To cancel, he mails or surrenders the policy to the insurer with a written request.",
    "Group life is excluded. A directly solicited annuity gets at least 10 days too, refunding the account value with fees and charges."],
   "facts": ["III3-01", "III3-02", "III3-03", "III3-04", "III3-05", "III3-06"]},
  {"type": "predict", "part": "Part 2 · Do the date math", "question": "Issued June 3, delivered June 10. The free look ends no earlier than:",
   "options": ["June 20", "June 13", "June 10"], "answer": 0,
   "right": "Right. 10 days from delivery, June 10.", "wrong": "Not quite. Count 10 days from receipt on June 10: June 20.", "facts": ["III3-02"]},
  {"type": "traps", "item": "III3-02a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "That counts from the issue date. The clock starts at delivery."},
    {"option": 1, "tag": "Made up", "why": "No rule produces this date. Count 10 days from the day she received it."},
    {"option": 3, "tag": "Too generous", "why": "The end of the month isn't the rule. It's 10 days from receipt."}]},
  {"type": "cases", "part": "Part 3 · Getting the money back", "cases": [
    P("Jamal cancels on day 7. His refund:", ["$940, premium plus the policy fee", "$900, fees aren't refunded", "$900 minus 7 days of coverage"], 0,
      "Right. All premium paid, fees and charges included.", "Not quite. The refund is all premium paid, including policy fees.", ["III3-03"]),
    P("If Jamal's policy had replaced an old one, how long would he have to return it for a full refund?", ["30 days from delivery", "10 days from delivery", "10 days from issue"], 0,
      "Right. Replacements get 30 days.", "Not quite. A replacement policy gets 30 days from delivery.", ["III1-35"])]},
  {"type": "rule", "title": "The Buyer's Guide", "paragraphs": [
    "If the policy has an unconditional refund provision of at least 10 days, the Buyer's Guide may come with the policy.",
    "Without one, it must be given before the insurer accepts the initial premium.",
    "Policy data on an existing policy, covering 20 years from the prior anniversary, is available on request for a fee of up to $10."],
   "facts": ["III3-10", "III3-11", "III3-12"]},
  {"type": "numbers", "title": "Don't mix these up", "rows": [
    {"value": "10 days", "label": "Free look on a new policy, from receipt", "fact": "III3-01"},
    {"value": "30 days", "label": "Return a replacement policy, from delivery", "fact": "III1-35"},
    {"value": "$10", "label": "Most an insurer may charge for policy data", "fact": "III3-12"}]},
  {"type": "check", "item": "III3-03a"},
  {"type": "check", "item": "III3-11a"},
  {"type": "wrapup", "story": me("Jamal, you have until June 20. Mail the policy back with a written request to cancel, and you'll get the full $940."),
   "client": "You get at least 10 days after you receive your policy to cancel for a full refund, fees included."}]})

# ======================= III.4 do-not-call =======================
save({"id": "III.4-01-do-not-call", "exam": "nj-life", "topic": "III.4", "order": 1, "title": "Calling prospects: the do-not-call rules", "length": "long",
 "facts": ["III4-01", "III4-11", "III4-02", "III4-03", "III4-04", "III4-05", "III4-06", "III4-12", "III4-13", "III4-14", "III4-15", "III4-16", "III4-17", "III4-18"],
 "storyNumbers": ["8:30 a.m.", "5:30 a.m.", "10 months", "2 months", "20 months", "six years", "4 months", "11 a.m."],
 "blocks": [
  {"type": "story", "title": "Calling prospects: the do-not-call rules", "paragraphs": [
    "Jess runs a small agency in Newark. She's starting her day with a list of people to call, some of them on the national do-not-call registry.",
    "Her first call is at 8:30 a.m., to a prospect in California, where it's 5:30 a.m."]},
  {"type": "chat", "part": "Part 1 · The first call", "lines": [
    {"who": "Jess", "text": "It's 8:30 here. That's a normal business hour, right?"},
    {"who": "You, her compliance lead", "me": True, "text": "Whose clock counts?"}],
   "ask": P("Sales calls to a home are allowed only between 8 a.m. and 9 p.m.:", ["At the called person's location", "At the caller's location", "Eastern time"], 0,
     "Right. It's 5:30 a.m. in California, so she can't call yet.", "Not quite. The window is at the called person's location: it's 5:30 a.m. there.", ["III4-01", "III4-11"])},
  {"type": "rule", "big": "8 a.m. to 9 p.m., their time", "paragraphs": [
    "Without prior consent, telephone solicitations to a residence are allowed only between 8 a.m. and 9 p.m. at the called person's location."],
   "facts": ["III4-01", "III4-11"]},
  {"type": "rule", "title": "Who you can call on the registry", "paragraphs": [
    "A seller may call a registered number if it has an established business relationship with the person, and the person hasn't asked it not to call. Such a call isn't a telephone solicitation under the rules.",
    "A relationship based on a purchase lasts 18 months, also stated as 540 days. One based on an inquiry or application lasts three months, or 90 days.",
    "A seller may also call with the person's express written agreement, or prior express invitation or permission.",
    "National registrations are honored indefinitely, until the consumer cancels or the administrator removes the number."],
   "facts": ["III4-02", "III4-12", "III4-14", "III4-05", "III4-15", "III4-06", "III4-03", "III4-13", "III4-17"]},
  {"type": "predict", "part": "Part 2 · Jess's list", "question": "Which registered number can Jess call?",
   "options": ["A client who bought a policy 10 months ago", "Someone who asked about a policy 4 months ago", "A neighbor's referral from 2 months ago"], "answer": 0,
   "right": "Right. A purchase relationship lasts 18 months.", "wrong": "Not quite. Only the purchase 10 months ago is inside its window: 18 months. An inquiry lasts three months, and a referral creates no relationship.", "facts": ["III4-14", "III4-15"]},
  {"type": "traps", "item": "III4-14b", "traps": [
    {"option": 1, "tag": "Most picked", "why": "Being a former customer isn't enough. The relationship ended 18 months after the transaction."},
    {"option": 2, "tag": "Myth", "why": "National registrations don't expire. They're honored indefinitely."},
    {"option": 3, "tag": "Wrong rule", "why": "Calling hours matter, but they don't make a registered number callable."}]},
  {"type": "rule", "title": "When someone says stop", "paragraphs": [
    "When a consumer asks not to be called, the caller records the request and adds the number to its do-not-call list at the time of the request.",
    "The request must be honored within a reasonable time, not more than 10 business days. After that, the seller may not call that person at all."],
   "facts": ["III4-18", "III4-16", "III4-04"]},
  {"type": "numbers", "part": "Part 3 · The numbers", "title": "Do-not-call numbers", "rows": [
    {"value": "8 a.m. to 9 p.m.", "label": "Calling hours, the called person's time", "fact": "III4-11"},
    {"value": "18 months", "label": "Relationship after a purchase (540 days)", "fact": "III4-14"},
    {"value": "90 days", "label": "Relationship after an inquiry (three months)", "fact": "III4-15"},
    {"value": "10 business days", "label": "Longest time to honor a do-not-call request", "fact": "III4-16"}]},
  {"type": "check", "item": "III4-12a"},
  {"type": "check", "item": "III4-17a"},
  {"type": "wrapup", "story": me("Jess, wait until 11 a.m. our time for California. And log every 'don't call me' the moment you hear it."),
   "client": "If you ask us not to call, we'll note it right away and stop."}]})
print("written")
