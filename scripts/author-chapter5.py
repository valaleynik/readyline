"""Chapter V lessons (regulation, definitions, licensing, trade practices, guaranty association, ethics)."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "exams", "nj-life", "lessons")

def P(question, options, answer, right, wrong, facts, setup=None):
    p = {"question": question, "options": options, "answer": answer, "right": right, "wrong": wrong, "facts": facts}
    if setup: p["setup"] = setup
    return p
def me(text): return {"who": "You", "me": True, "text": text}
def save(L):
    json.dump(L, open(os.path.join(D, f"{L['id']}.json"), "w"), indent=2, ensure_ascii=False)

# ======================= V.1 jurisdiction =======================
save({"id": "V.1-01-authority", "exam": "nj-life", "topic": "V.1", "order": 1, "title": "Who's allowed to do business here", "length": "short",
 "facts": ["V1-01", "V1-02", "V1-03", "V2-06"], "storyNumbers": [],
 "blocks": [
  {"type": "story", "title": "Who's allowed to do business here", "paragraphs": [
    "Before an insurer or a producer can do anything in New Jersey, the commissioner has to say yes. Two documents prove it."]},
  {"type": "rule", "big": "Authorized or not", "paragraphs": [
    "An authorized insurer holds a current certificate of authority from the commissioner. An unauthorized insurer doesn't.",
    "A certificate of authority is for insurers. A license is for people acting as agents, brokers or solicitors.",
    "No one may solicit, negotiate or effect insurance, deliver a policy, collect premiums or otherwise transact insurance in New Jersey unless specifically authorized.",
    "Every insurer files a sworn annual financial statement by March 1, and quarterly statements within 45 days after each quarter."],
   "facts": ["V1-01", "V2-06", "V1-02", "V1-03"]},
  {"type": "cases", "cases": [
    P("An unlicensed man only collects premiums from New Jersey residents for an out-of-state insurer. He never sells. Allowed?", ["No, collecting premiums is transacting insurance", "Yes, he doesn't sell"], 0,
      "Right. Collecting premiums counts.", "Not quite. Collecting premiums is transacting insurance, so he needs authorization.", ["V1-02"]),
    P("What does the commissioner issue to an insurer, as opposed to a producer?", ["A certificate of authority", "A license"], 0,
      "Right. Licenses are for people.", "Not quite. Insurers get a certificate of authority; people get licenses.", ["V2-06"])]},
  {"type": "check", "item": "V1-03a"},
  {"type": "check", "item": "V2-06a"},
  {"type": "wrapup", "client": "We only place your coverage with insurers authorized by New Jersey's commissioner."}]})

# ======================= V.2 definitions =======================
save({"id": "V.2-01-domestic-foreign-alien", "exam": "nj-life", "topic": "V.2", "order": 1, "title": "Domestic, foreign, alien", "length": "short",
 "facts": ["V2-01", "V2-02", "V2-03"], "storyNumbers": [],
 "blocks": [
  {"type": "story", "title": "Domestic, foreign, alien", "paragraphs": [
    "An insurer's label depends on where it was formed, not where its office is or where it sells."]},
  {"type": "rule", "big": "Where was it formed?", "paragraphs": [
    "Domestic: formed under New Jersey law.",
    "Foreign: formed under the laws of another U.S. jurisdiction.",
    "Alien: formed under the laws of a country other than the United States."],
   "facts": ["V2-01", "V2-02", "V2-03"]},
  {"type": "cases", "part": "Label each one", "cases": [
    P("Formed in Delaware, sells in New Jersey.", ["Foreign", "Domestic", "Alien"], 0, "Right. Another state.", "Not quite. Another U.S. state makes it foreign.", ["V2-02"]),
    P("Formed in Germany, U.S. office in New York.", ["Alien", "Foreign", "Domestic"], 0, "Right. Another country, wherever its office is.", "Not quite. Formed outside the U.S. makes it alien.", ["V2-03"]),
    P("Formed under New Jersey law, also sells in Pennsylvania.", ["Domestic", "Foreign", "Alien"], 0, "Right. In New Jersey, it's domestic.", "Not quite. Formed under New Jersey law means domestic.", ["V2-01"])]},
  {"type": "check", "item": "V2-02a"},
  {"type": "check", "item": "V2-03a"},
  {"type": "wrapup", "client": "Your insurer was formed in another state, so New Jersey calls it a foreign insurer. It's still authorized here."}]})

save({"id": "V.2-02-what-counts", "exam": "nj-life", "topic": "V.2", "order": 2, "title": "What counts as life insurance, or an annuity", "length": "short",
 "facts": ["V2-04", "V2-05"], "storyNumbers": [],
 "blocks": [
  {"type": "story", "title": "What counts as life insurance, or an annuity", "paragraphs": [
    "Policies often bundle extras. New Jersey decides how to classify them by what the contract mainly is."]},
  {"type": "rule", "big": "The main purpose wins", "paragraphs": [
    "Life insurance in New Jersey includes accidental death and dismemberment benefits and disability waiver-type provisions added to a life policy.",
    "A contract with life or health extras is still an annuity if those extras are a subsidiary or incidental part of it."],
   "facts": ["V2-04", "V2-05"]},
  {"type": "cases", "cases": [
    P("An AD&D benefit attached to a life policy is treated as:", ["Part of the life insurance", "Health insurance", "A separate policy"], 0,
      "Right. It's included in life insurance.", "Not quite. It's part of the life insurance.", ["V2-04"]),
    P("A lifetime income contract with a small incidental death benefit is:", ["An annuity", "Life insurance"], 0,
      "Right. Incidental extras don't change it.", "Not quite. It's still an annuity when the extras are incidental.", ["V2-05"])]},
  {"type": "check", "item": "V2-04a"},
  {"type": "check", "item": "V2-05a"},
  {"type": "wrapup", "client": "The accidental death rider on your policy is part of your life insurance, not a separate health policy."}]})

# ======================= V.3 licensing =======================
save({"id": "V.3-01-the-exam", "exam": "nj-life", "topic": "V.3", "order": 1, "title": "The exam you're studying for", "length": "short",
 "facts": ["V3-02", "V3-03", "V3-04", "V3-05", "V3-06"], "storyNumbers": [],
 "blocks": [
  {"type": "story", "title": "The exam you're studying for", "paragraphs": [
    "Yes, the exam asks about itself. Here's what New Jersey law says about it."]},
  {"type": "rule", "big": "About this exam", "paragraphs": [
    "Resident individuals applying for a producer license must pass a written exam unless exempt.",
    "It tests the lines of authority applied for, a producer's duties and responsibilities, and New Jersey insurance laws and regulations.",
    "It's offered in English and Spanish. The fee is nonrefundable.",
    "Miss or fail it, and you can reapply, but you send all required fees and forms again before being rescheduled."],
   "facts": ["V3-02", "V3-03", "V3-06", "V3-04", "V3-05"]},
  {"type": "cases", "cases": [
    P("You fail. What happens to your exam fee?", ["Nothing comes back: it's nonrefundable", "It's refunded", "It covers a retake"], 0,
      "Right. Nonrefundable.", "Not quite. The fee is nonrefundable.", ["V3-04"]),
    P("Which is NOT something the exam must test?", ["Securities sales rules", "New Jersey insurance law", "A producer's duties"], 0,
      "Right. It tests lines, duties and New Jersey law.", "Not quite. Securities rules aren't on the list.", ["V3-03"])]},
  {"type": "check", "item": "V3-05a"},
  {"type": "check", "item": "V3-06a"},
  {"type": "wrapup", "client": "The exam fee is nonrefundable, and if you miss your date you'll pay the fees again. Book it when you're ready."}]})

save({"id": "V.3-02-applying", "exam": "nj-life", "topic": "V.3", "order": 2, "title": "What it takes to get licensed", "length": "long",
 "facts": ["V3-01", "V3-07", "V3-08", "V3-09", "V3-10", "V3-11"], "storyNumbers": ["17", "two months", "21"],
 "blocks": [
  {"type": "story", "title": "What it takes to get licensed", "paragraphs": [
    "Jordan is 17, passed the life exam, and is two months from his 18th birthday. His aunt runs an agency and wants him selling this summer."]},
  {"type": "chat", "part": "Part 1 · Jordan asks", "lines": [
    {"who": "Jordan", "text": "I passed. Can I get my license now?"},
    {"who": "You, his aunt's office manager", "me": True, "text": "Not quite yet."}],
   "ask": P("When can the commissioner approve Jordan's resident license?", ["Once he turns 18", "Now, he passed", "At 21"], 0,
     "Right. A resident individual applicant must be at least 18.", "Not quite. Resident applicants must be at least 18.", ["V3-07"])},
  {"type": "rule", "big": "18, a course, a check", "paragraphs": [
    "No one may sell, solicit or negotiate insurance in New Jersey without a license for that line of authority.",
    "A resident individual must be at least 18 and complete a prelicensing course for the lines applied for.",
    "Applicants submit fingerprints and written consent to a criminal history background check, and pay its cost themselves."],
   "facts": ["V3-01", "V3-07", "V3-08", "V3-10", "V3-11"]},
  {"type": "traps", "item": "V3-09a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "The designated producer is responsible for compliance, not for signing every policy."},
    {"option": 2, "tag": "Too much", "why": "Every officer doesn't need every line. One designated producer handles compliance."},
    {"option": 3, "tag": "Made up", "why": "No compliance bond is required here. It's a designated responsible producer."}]},
  {"type": "predict", "part": "Part 2 · The agency itself", "question": "The aunt's agency is a corporation applying for its own license. What must it name?",
   "options": ["A licensed producer responsible for its compliance", "A lawyer", "Its largest client"], "answer": 0,
   "right": "Right. A designated licensed producer responsible for compliance.", "wrong": "Not quite. It must designate a licensed producer responsible for compliance with New Jersey law.", "facts": ["V3-09"]},
  {"type": "cases", "part": "Part 3 · Quick checks", "cases": [
    P("A producer licensed only for property wants to sell a life policy. She needs:", ["The life line of authority", "Nothing more"], 0,
      "Right. A license for that line.", "Not quite. She must be licensed for the life line.", ["V3-01"]),
    P("Who pays for the background check?", ["The applicant", "The Department", "The insurer"], 0,
      "Right. The applicant bears the cost.", "Not quite. The applicant pays.", ["V3-10"])]},
  {"type": "check", "item": "V3-07b"},
  {"type": "check", "item": "V3-08a"},
  {"type": "wrapup", "story": me("Jordan, send in the application now, with fingerprints. It can be approved once you turn 18."),
   "client": "Anyone selling you insurance in New Jersey must be licensed for that line, and applicants go through a background check."}]})

save({"id": "V.3-03-lines-of-authority", "exam": "nj-life", "topic": "V.3", "order": 3, "title": "Lines of authority", "length": "short",
 "facts": ["V3-12", "V3-13", "V3-14"], "storyNumbers": [],
 "blocks": [
  {"type": "story", "title": "Lines of authority", "paragraphs": [
    "A license lists lines of authority. Each one opens a different set of products."]},
  {"type": "rule", "big": "Life isn't variable", "paragraphs": [
    "Life: insurance on human lives, including endowment and annuity benefits.",
    "Variable life and variable annuity products, tied to a separate account's investment experience, are a separate line.",
    "Personal lines: property and casualty for individuals and families, for mainly noncommercial purposes."],
   "facts": ["V3-12", "V3-13", "V3-14"]},
  {"type": "cases", "cases": [
    P("A life-only producer wants to sell a fixed annuity. Is it in her line?", ["Yes, annuities are in the life line", "No, she needs a separate line"], 0,
      "Right. Life includes annuity benefits.", "Not quite. The life line includes annuity benefits.", ["V3-12"]),
    P("She wants to sell variable universal life. She needs:", ["The variable life and variable annuity line", "Nothing more"], 0,
      "Right. Variable products are separate.", "Not quite. Variable life and annuities are a separate line.", ["V3-13"])]},
  {"type": "check", "item": "V3-13a"},
  {"type": "check", "item": "V3-14a"},
  {"type": "wrapup", "client": "My license covers life and annuities. For variable products you'd need someone with that separate line."}]})

save({"id": "V.3-04-keeping-the-license", "exam": "nj-life", "topic": "V.3", "order": 4, "title": "Keeping your license", "length": "long",
 "facts": ["V3-15", "V3-16", "V3-17", "V3-18", "V3-19", "V3-27"], "storyNumbers": ["June 30", "April 15", "$100", "$200", "90", "$300"],
 "blocks": [
  {"type": "story", "title": "Keeping your license", "paragraphs": [
    "Rachel forgot her renewal. The fee was due June 30. It's now April 15 of the next year, and a client wants a policy."]},
  {"type": "chat", "part": "Part 1 · Rachel panics", "lines": [
    {"who": "Rachel", "text": "Do I have to take the exam again?"},
    {"who": "You, her manager", "me": True, "text": "Check how long it's been."}],
   "ask": P("Can Rachel reinstate without retaking the exam?", ["Yes, she's within 12 months of the due date", "No, it lapsed", "Only within 90 days"], 0,
     "Right. Within 12 months of the renewal fee due date.", "Not quite. A lapsed license can be reinstated within 12 months without the exam.", ["V3-16"])},
  {"type": "rule", "big": "12 months", "paragraphs": [
    "A license stays in effect, unless revoked or suspended, as long as the fee is paid on time and, for resident individuals, education requirements are met.",
    "A lapsed individual license can be reinstated within 12 months of the renewal fee due date without retaking the exam.",
    "A late renewal fee carries a penalty of up to double the unpaid fee."],
   "facts": ["V3-15", "V3-16", "V3-17"]},
  {"type": "traps", "item": "V3-16b", "traps": [
    {"option": 0, "tag": "Too harsh", "why": "She's within 12 months, so no exam."},
    {"option": 1, "tag": "Most picked", "why": "Reinstating is allowed, but a late penalty can apply."},
    {"option": 3, "tag": "Made up", "why": "There's no 90-day waiting period."}]},
  {"type": "predict", "part": "Part 2 · The bill", "title": "Rachel's renewal fee was $100.",
   "question": "The most her late penalty can be:", "options": ["$200", "$100", "$300"], "answer": 0,
   "right": "Right. Up to double the unpaid fee.", "wrong": "Not quite. Up to double the unpaid renewal fee: $200.", "facts": ["V3-17"]},
  {"type": "cases", "part": "Part 3 · Other housekeeping", "cases": [
    P("Rachel moves apartments. She must tell the commissioner within:", ["30 days", "At renewal", "90 days"], 0,
      "Right. 30 days.", "Not quite. Change of address within 30 days.", ["V3-19"]),
    P("She wants to do business as 'Shoreline Coverage.' When must she notify the commissioner?", ["Before using the name", "Within 30 days after"], 0,
      "Right. Before she starts using it.", "Not quite. Before using an assumed name.", ["V3-27"]),
    P("A producer is deployed with the military when renewal is due. He can:", ["Request a waiver of renewal procedures", "Only retake the exam later"], 0,
      "Right. Military service or another extenuating circumstance qualifies.", "Not quite. He may request a waiver of renewal procedures.", ["V3-18"])]},
  {"type": "check", "item": "V3-15a"},
  {"type": "check", "item": "V3-19b"},
  {"type": "wrapup", "story": me("Rachel, you're inside 12 months. Reinstate now, pay the renewal and any penalty, and you're back without an exam."),
   "client": "My license is current. New Jersey requires producers to keep up with renewals and continuing education."}]})

save({"id": "V.3-05-nonresidents-and-moving", "exam": "nj-life", "topic": "V.3", "order": 5, "title": "Licenses across state lines", "length": "long",
 "facts": ["V3-20", "V3-21", "V3-22", "V3-23", "V3-24", "V3-25", "V3-26"], "storyNumbers": ["60", "120"],
 "blocks": [
  {"type": "story", "title": "Licenses across state lines", "paragraphs": [
    "Kim is a licensed producer in Pennsylvania who wants New Jersey clients too. Later, she may move to New Jersey for good."]},
  {"type": "chat", "part": "Part 1 · Selling across the river", "lines": [
    {"who": "Kim", "text": "Do I have to take New Jersey's exam to sell there?"},
    {"who": "You, her mentor", "me": True, "text": "Not for a nonresident license."}],
   "ask": P("What does Kim need for a New Jersey nonresident license?", ["A resident license in good standing at home", "New Jersey's exam", "Two years of experience"], 0,
     "Right. Current resident license in good standing in her home state.", "Not quite. She needs to be currently licensed as a resident in good standing in her home state.", ["V3-20"])},
  {"type": "rule", "big": "Home state first", "paragraphs": [
    "A nonresident license requires a current resident license in good standing in the home state.",
    "New Jersey grants it only if the home state licenses New Jersey residents on the same basis.",
    "A licensed nonresident is deemed to have appointed the commissioner as agent to receive service of legal process in New Jersey."],
   "facts": ["V3-20", "V3-21", "V3-22"]},
  {"type": "traps", "item": "V3-25a", "traps": [
    {"option": 0, "tag": "Too short", "why": "30 days is the change-of-address rule. Applying as a new resident gets 90."},
    {"option": 1, "tag": "Most picked", "why": "Not 60. It's 90 days from establishing legal residence."},
    {"option": 3, "tag": "Too long", "why": "120 is too generous. It's 90."}]},
  {"type": "rule", "title": "Moving in or out", "paragraphs": [
    "A producer licensed elsewhere who moves to New Jersey must apply for a resident license within 90 days of establishing legal residence. No prelicensing education or exam for lines already held, unless a regulation says otherwise.",
    "A producer licensed in another state is exempt from education and the exam if still licensed there, or if the application comes within 90 days of cancellation, with proof of good standing.",
    "A New Jersey resident producer who moves away files a change of address and certification from the new state within 30 days, with no fee or application."],
   "facts": ["V3-25", "V3-26", "V3-24", "V3-23"]},
  {"type": "numbers", "part": "Part 2 · Three deadlines", "title": "Moving deadlines", "rows": [
    {"value": "90 days", "label": "Apply as a resident after moving to New Jersey", "fact": "V3-25"},
    {"value": "90 days", "label": "After cancellation, still exempt from the exam", "fact": "V3-24"},
    {"value": "30 days", "label": "Moving out: file address change and certification", "fact": "V3-23"}]},
  {"type": "check", "item": "V3-20a"},
  {"type": "check", "item": "V3-26a"},
  {"type": "wrapup", "story": me("Kim, keep your Pennsylvania license in good standing and you can get a New Jersey nonresident license without our exam. If you move here, apply within 90 days."),
   "client": "Producers can serve clients across state lines with a nonresident license, as long as their home license is in good standing."}]})

save({"id": "V.3-06-temporary-licenses", "exam": "nj-life", "topic": "V.3", "order": 6, "title": "Temporary licenses", "length": "short",
 "facts": ["V3-28", "V3-29", "V3-30", "V3-31"], "storyNumbers": ["April 1", "September 28"],
 "blocks": [
  {"type": "story", "title": "Temporary licenses", "paragraphs": [
    "When a producer dies, becomes disabled or is called to military service, clients still need service. A temporary license bridges the gap."]},
  {"type": "rule", "big": "180 days, no exam", "paragraphs": [
    "A temporary producer license can be issued without an exam, for no more than 180 days.",
    "It can go to the surviving spouse or court-appointed personal representative of a producer who dies or becomes disabled, or to the designee of a producer entering active military service.",
    "The commissioner may require a sponsor: a licensed producer or insurer who assumes responsibility for the temporary licensee's acts."],
   "facts": ["V3-28", "V3-29", "V3-30", "V3-31"]},
  {"type": "predict", "title": "A temporary license is issued April 1.", "question": "The latest it can last:",
   "options": ["September 28", "April 1 next year", "July 1"], "answer": 0,
   "right": "Right. 180 days from April 1.", "wrong": "Not quite. 180 days from April 1 is September 28.", "facts": ["V3-28"]},
  {"type": "cases", "cases": [
    P("Who can serve as a temporary licensee's sponsor?", ["A licensed producer or insurer", "A family member", "An attorney"], 0,
      "Right. And it assumes responsibility for the licensee's acts.", "Not quite. A licensed producer or insurer.", ["V3-31"])]},
  {"type": "check", "item": "V3-28b"},
  {"type": "check", "item": "V3-29a"},
  {"type": "wrapup", "client": "If something happens to your producer, a temporary license lets the business keep serving you for up to 180 days."}]})

save({"id": "V.3-07-losing-a-license", "exam": "nj-life", "topic": "V.3", "order": 7, "title": "How a license gets taken away", "length": "long",
 "facts": ["V3-32", "V3-33", "V3-34", "V3-35", "V3-36", "V3-37", "V3-38", "V3-41", "V3-42"], "storyNumbers": ["10", "60", "90"],
 "blocks": [
  {"type": "story", "title": "How a license gets taken away", "paragraphs": [
    "Greg, a producer, was indicted last week on a charge unrelated to insurance. He figures it's personal and none of the commissioner's business."]},
  {"type": "chat", "part": "Part 1 · Greg's plan", "lines": [
    {"who": "Greg", "text": "I'll tell them if I'm convicted. No point before that."},
    {"who": "You, his agency's compliance lead", "me": True, "text": "The clock already started."}],
   "ask": P("Greg must notify the commissioner of the indictment within:", ["30 days", "Only if convicted", "90 days"], 0,
     "Right. Failing to notify within 30 days of a conviction, indictment or formal charges is itself a ground for action.", "Not quite. 30 days from the indictment.", ["V3-35"])},
  {"type": "rule", "big": "Grounds for action", "paragraphs": [
    "Grounds for license action include:",
    "Improperly using notes or reference material on the licensing exam.",
    "Conviction of a felony or a crime of the fourth degree or higher.",
    "Failing to comply with a court or administrative order for child support.",
    "Failing to notify the commissioner within 30 days of a conviction, indictment or formal criminal charges."],
   "facts": ["V3-32", "V3-33", "V3-34", "V3-35"]},
  {"type": "traps", "item": "V3-33a", "traps": [
    {"option": 0, "tag": "Too narrow", "why": "It's not only first-degree crimes. Fourth degree or higher counts."},
    {"option": 1, "tag": "Most picked", "why": "Still too narrow. Any felony or crime of the fourth degree or higher."},
    {"option": 2, "tag": "Too broad", "why": "A disorderly persons offense isn't on the list."}]},
  {"type": "rule", "title": "What reports must include, and what you can't escape", "paragraphs": [
    "A report of a criminal prosecution includes the initial complaint, the order from the hearing and other relevant legal documents.",
    "Administrative action in another state, or by another New Jersey agency, is reported within 30 days of final disposition.",
    "Surrendering or letting a license lapse doesn't stop the commissioner's enforcement over someone under investigation.",
    "When a license is denied or not renewed, the commissioner gives the reason in writing, and the applicant may demand a hearing."],
   "facts": ["V3-42", "V3-41", "V3-38", "V3-36"]},
  {"type": "cases", "part": "Part 2 · The agency's exposure", "cases": [
    P("Greg's managers knew he was misusing premiums and didn't report or fix it. The agency's license:", ["May be suspended, revoked or refused", "Is unaffected"], 0,
      "Right. Partners, officers or managers who knew or should have known.", "Not quite. The entity's license is at risk when managers knew and didn't report or correct.", ["V3-37"]),
    P("Greg surrenders his license to end the investigation. It:", ["Doesn't stop the commissioner", "Ends the matter"], 0,
      "Right. Enforcement authority continues.", "Not quite. The commissioner keeps enforcement authority.", ["V3-38"])]},
  {"type": "check", "item": "V3-34a"},
  {"type": "check", "item": "V3-36a"},
  {"type": "wrapup", "story": me("Greg, report the indictment now, with the complaint. Missing the 30 days is its own violation."),
   "client": "New Jersey can discipline producers for crimes, unpaid child support, or cheating on the exam, and it requires them to report charges quickly."}]})

save({"id": "V.3-08-commissions", "exam": "nj-life", "topic": "V.3", "order": 8, "title": "Who can be paid", "length": "short",
 "facts": ["V3-39", "V3-40", "V3-43"], "storyNumbers": ["$50"],
 "blocks": [
  {"type": "story", "title": "Who can be paid", "paragraphs": [
    "Commissions go to licensed people. But not every payment is a commission."]},
  {"type": "rule", "big": "Licensed at the sale", "paragraphs": [
    "No commission may be paid to someone who must be licensed and isn't.",
    "Renewal or deferred commissions may go to someone who was licensed at the time of the sale.",
    "A fee may be paid to people who don't sell, solicit or negotiate, unless it would violate another law, like the rebating rules."],
   "facts": ["V3-39", "V3-40", "V3-43"]},
  {"type": "cases", "cases": [
    P("An unlicensed friend solicited the client and negotiated the policy. Splitting the commission with him is:", ["Prohibited", "Fine if disclosed"], 0,
      "Right. He did work that requires a license.", "Not quite. You can't pay a commission to someone who needed a license and didn't have one.", ["V3-39"]),
    P("A real estate agent gets a flat $50 for passing along a name, sale or not. Allowed?", ["Yes, she didn't sell, solicit or negotiate", "No, she's unlicensed"], 0,
      "Right. A fee to someone who doesn't sell is allowed.", "Not quite. Paying a fee to someone who doesn't sell, solicit or negotiate is allowed.", ["V3-43"])]},
  {"type": "check", "item": "V3-40a"},
  {"type": "check", "item": "V3-43a"},
  {"type": "wrapup", "client": "Only licensed producers earn commissions on your policy."}]})

# ======================= V.4 trade practices =======================
save({"id": "V.4-01-misleading-practices", "exam": "nj-life", "topic": "V.4", "order": 1, "title": "Lies, twisting and smear campaigns", "length": "long",
 "facts": ["V4-01", "V4-02", "V4-03", "V4-04", "V4-42"], "storyNumbers": [],
 "blocks": [
  {"type": "story", "title": "Lies, twisting and smear campaigns", "paragraphs": [
    "A competitor is going after Ruth, one of your clients. He showed her a comparison that left out her whole life policy's cash value, and told her that her insurer 'is about to be taken over by regulators.' Neither is true."]},
  {"type": "chat", "part": "Part 1 · Ruth calls you", "lines": [
    {"who": "Ruth", "text": "He made my policy look terrible next to his. Should I switch?"},
    {"who": "You, her producer", "me": True, "text": "His comparison left out your cash value. That has a name."}],
   "ask": P("A misleading or incomplete comparison to get someone to replace a policy is:", ["Twisting", "Rebating", "Defamation"], 0,
     "Right. Twisting.", "Not quite. That's twisting.", ["V4-42"])},
  {"type": "rule", "big": "Four unfair practices", "paragraphs": [
    "Misrepresentation: misstating policy terms or benefits, or misrepresenting to get someone to lapse, forfeit or surrender.",
    "Twisting: misleading representations or incomplete or fraudulent comparisons to induce someone to lapse, surrender or replace a policy.",
    "Defamation: false or maliciously critical statements about an insurer's financial condition, meant to injure someone in the business.",
    "Boycott, coercion or intimidation that restrains or monopolizes the business. And untrue, deceptive or misleading advertising is prohibited too."],
   "facts": ["V4-01", "V4-42", "V4-03", "V4-04", "V4-02"]},
  {"type": "traps", "item": "V4-42a", "traps": [
    {"option": 0, "tag": "Wrong word", "why": "Rebating is giving something of value to induce a sale. This is a misleading comparison."},
    {"option": 1, "tag": "Sounds right", "why": "Not this. A comparison leaving out cash value to push a replacement is twisting."},
    {"option": 2, "tag": "Most picked", "why": "Close in spirit, but the exam's term for a misleading comparison to replace is twisting."}]},
  {"type": "cases", "part": "Part 2 · Name each one", "cases": [
    P("'Your insurer is about to be taken over by regulators,' said falsely to steer business away.", ["Defamation", "Twisting", "Boycott"], 0,
      "Right. False statements about an insurer's finances.", "Not quite. That's defamation.", ["V4-03"]),
    P("Insurers agree to cut off any agency that works with a new competitor.", ["Boycott, coercion and intimidation", "Defamation", "Rebating"], 0,
      "Right. It restrains the business.", "Not quite. That's boycott, coercion and intimidation.", ["V4-04"]),
    P("An ad claims an award that doesn't exist.", ["False advertising", "Twisting"], 0,
      "Right. Untrue or misleading statements to the public.", "Not quite. That's false information and advertising.", ["V4-02"]),
    P("'Your cash value disappears next year unless you surrender now,' said falsely.", ["Misrepresentation", "Defamation"], 0,
      "Right. Misrepresenting to induce a surrender.", "Not quite. That's misrepresentation.", ["V4-01"])]},
  {"type": "check", "item": "V4-01a"},
  {"type": "check", "item": "V4-03a"},
  {"type": "wrapup", "story": me("Ruth, his comparison left out your cash value, and your insurer isn't being taken over. Let's compare honestly, line by line."),
   "client": "If someone pressures you to replace a policy, ask for a full comparison, cash value included."}]})

save({"id": "V.4-02-rebating-and-discrimination", "exam": "nj-life", "topic": "V.4", "order": 2, "title": "Rebates and fair rates", "length": "long",
 "facts": ["V4-05", "V4-06", "V4-07", "V4-08", "V4-09", "V4-30", "V4-40", "V4-41", "V4-50"], "storyNumbers": ["$100", "$25"],
 "blocks": [
  {"type": "story", "title": "Rebates and fair rates", "paragraphs": [
    "Theo is new and eager. To close a sale, he offers to pay a client's first month's premium himself, plus a $100 gift card."]},
  {"type": "chat", "part": "Part 1 · Theo's pitch", "lines": [
    {"who": "Theo", "text": "It's my own money. How can that be a problem?"},
    {"who": "You, his manager", "me": True, "text": "Because it's an inducement not in the contract."}],
   "ask": P("Paying part of a client's premium to make the sale is:", ["Rebating", "A marketing expense", "Fine if disclosed"], 0,
     "Right. Any valuable consideration not in the contract, given as an inducement.", "Not quite. That's a prohibited rebate.", ["V4-07"])},
  {"type": "rule", "big": "No inducements", "paragraphs": [
    "A rebate of premium, or anything of value not specified in the contract, given as an inducement to buy life, annuity or health insurance, is prohibited.",
    "It doesn't matter whether a policy is ultimately issued.",
    "A producer also can't give anything of value for someone's agreement not to buy from another producer or insurer."],
   "facts": ["V4-07", "V4-40", "V4-41"]},
  {"type": "traps", "item": "V4-40a", "traps": [
    {"option": 1, "tag": "Most picked", "why": "The offer itself is the violation, sale or not."},
    {"option": 2, "tag": "Half right", "why": "She didn't need to apply. The offer breaks the rule."},
    {"option": 3, "tag": "Made up", "why": "There's no $25 safe harbor in this rule."}]},
  {"type": "rule", "title": "What's fair, and what isn't", "paragraphs": [
    "Unfair discrimination in life rates between people of the same class and equal life expectancy is prohibited, and so is discrimination because of race, creed, color, national origin or ancestry.",
    "Allowed: fair bonuses or premium abatements paid out of surplus from nonparticipating insurance; lower rates for payroll deduction or bank draft plans, if reasonably related to the savings; and readjusting a group's premium rate at the end of a policy year, retroactive only for that year.",
    "Not allowed: a policy that credits the client for a surrender charge on another contract."],
   "facts": ["V4-05", "V4-06", "V4-08", "V4-30", "V4-09", "V4-50"]},
  {"type": "cases", "part": "Part 2 · Allowed or not?", "cases": [
    P("Slightly lower premiums for payroll deduction, matching the savings.", ["Allowed", "Not allowed"], 0,
      "Right. Reasonably related to the savings.", "Not quite. Allowed when related to the plan's savings.", ["V4-30"]),
    P("A new policy credits the surrender charge the client pays on her old one.", ["Not allowed", "Allowed"], 0,
      "Right. It discriminates by source of funding.", "Not quite. Credits for another contract's surrender charge aren't allowed.", ["V4-50"]),
    P("A group's rate is readjusted at year end for loss experience, retroactive three years.", ["Not allowed: only that policy year", "Allowed"], 0,
      "Right. Retroactive only for that policy year.", "Not quite. Only retroactive for that policy year.", ["V4-09"])]},
  {"type": "check", "item": "V4-06a"},
  {"type": "check", "item": "V4-08a"},
  {"type": "wrapup", "story": me("Theo, no paying premiums and no gift cards, even if she says no. Win it on the product."),
   "client": "We can't offer you gifts or discounts that aren't in the policy. And your rate can't unfairly differ from others in your risk class."}]})

save({"id": "V.4-03-claims-and-complaints", "exam": "nj-life", "topic": "V.4", "order": 3, "title": "Claims handling and complaint records", "length": "short",
 "facts": ["V4-10", "V4-11", "V4-12", "V4-13", "V4-14", "V4-15"], "storyNumbers": [],
 "blocks": [
  {"type": "story", "title": "Claims handling and complaint records", "paragraphs": [
    "Insurers are judged on patterns, and they have to keep a paper trail of complaints."]},
  {"type": "rule", "big": "Patterns matter", "paragraphs": [
    "Improper claim handling is an unfair claim settlement practice when it happens often enough to indicate a general business practice.",
    "Examples: refusing claims without a reasonable investigation based on all available information, and paying claims without saying which coverage the payment is under.",
    "Insurers keep a complete record of all complaints since their last examination. A complaint is any written communication primarily expressing a grievance.",
    "The record shows the total number, classification by line, nature and disposition of each, and time taken to process each."],
   "facts": ["V4-10", "V4-11", "V4-12", "V4-13", "V4-14", "V4-15"]},
  {"type": "cases", "cases": [
    P("A client calls angrily but never writes. For the complaint record, is it a complaint?", ["No, it must be written", "Yes"], 0,
      "Right. It's any written communication expressing a grievance.", "Not quite. A complaint is a written communication.", ["V4-14"]),
    P("Which is NOT required in the complaint record?", ["The selling producer's name", "Time to process each", "How each was resolved"], 0,
      "Right. Not on the list.", "Not quite. The producer's name isn't required.", ["V4-15"])]},
  {"type": "check", "item": "V4-12a"},
  {"type": "check", "item": "V4-13a"},
  {"type": "wrapup", "client": "If you have a grievance, put it in writing. Insurers must log every written complaint."}]})

save({"id": "V.4-04-insurance-fraud", "exam": "nj-life", "topic": "V.4", "order": 4, "title": "Insurance fraud", "length": "long",
 "facts": ["V4-60", "V4-61", "V4-62", "V4-63", "V4-64", "V4-65"], "storyNumbers": ["$30,000", "three", "$45,000"],
 "blocks": [
  {"type": "story", "title": "Insurance fraud", "paragraphs": [
    "A client asks Maya to 'just leave off' his recent heart diagnosis on a new application. He says everyone does it."]},
  {"type": "chat", "part": "Part 1 · The ask", "lines": [
    {"who": "Client", "text": "Nobody checks. Just skip that question for me."},
    {"who": "Maya", "me": True, "text": "I can't, and neither can you."}],
   "ask": P("If Maya knowingly helps him give false information, she:", ["Violates the Insurance Fraud Prevention Act", "Is fine, it's his application", "Only risks the policy"], 0,
     "Right. Knowingly urging or assisting a client to give false information is a violation.", "Not quite. A producer who knowingly assists violates the act.", ["V4-61"])},
  {"type": "rule", "big": "Knowingly", "paragraphs": [
    "Knowingly making a false or misleading statement of a material fact to obtain a policy violates the Insurance Fraud Prevention Act.",
    "So does a producer knowingly urging or assisting a client to give false information, and concealing or knowingly failing to disclose an event that affects the right to, or amount of, a benefit."],
   "facts": ["V4-60", "V4-61", "V4-62"]},
  {"type": "traps", "item": "V4-64a", "traps": [
    {"option": 1, "tag": "Most picked", "why": "The insurer's investigators aren't enough. The bureau and the Fraud Prosecutor must hear."},
    {"option": 2, "tag": "Too late", "why": "It's immediately after discovery, not at renewal."},
    {"option": 3, "tag": "Wrong office", "why": "It's the bureau and the Office of the Insurance Fraud Prosecutor."}]},
  {"type": "rule", "title": "Penalties and reporting", "paragraphs": [
    "Civil penalties: up to $5,000 for a first violation, $10,000 for a second, and $15,000 for each one after.",
    "Anyone who believes the act was violated must notify the bureau and the Office of the Insurance Fraud Prosecutor immediately after discovery.",
    "Reporting in good faith and without malice protects the reporter from civil liability for libel, privacy violation or similar claims."],
   "facts": ["V4-63", "V4-64", "V4-65"]},
  {"type": "predict", "part": "Part 2 · Do the math", "question": "Someone commits three violations. Maximum civil penalty:",
   "options": ["$30,000", "$15,000", "$45,000"], "answer": 0,
   "right": "Right. $5,000 + $10,000 + $15,000.", "wrong": "Not quite. $5,000 + $10,000 + $15,000 = $30,000.", "facts": ["V4-63"]},
  {"type": "check", "item": "V4-63a"},
  {"type": "check", "item": "V4-64a"},
  {"type": "wrapup", "story": me("I can't leave it off. Knowingly giving false information is fraud, for both of us."),
   "client": "Answer every question honestly. Knowingly giving false information is insurance fraud."}]})

# ======================= V.5 guaranty association =======================
save({"id": "V.5-01-guaranty-association", "exam": "nj-life", "topic": "V.5", "order": 1, "title": "If the insurer fails", "length": "long",
 "facts": ["V5-01", "V5-02", "V5-03", "V5-04", "V5-05", "V5-06", "V5-07", "V5-08", "V5-09", "V5-10", "V5-11", "V5-12"], "storyNumbers": ["$400,000", "$300,000", "$700,000"],
 "blocks": [
  {"type": "story", "title": "If the insurer fails", "paragraphs": [
    "Helen owns two policies on her life with the same insurer: $400,000 and $300,000. She read that her insurer is in trouble."]},
  {"type": "chat", "part": "Part 1 · Helen asks", "lines": [
    {"who": "Helen", "text": "If it goes under, is my family's $700,000 gone?"},
    {"who": "You, her producer", "me": True, "text": "Not all of it. There's a safety net, with limits."}],
   "ask": P("For one life, the guaranty association's limit on life insurance death benefits is:", ["$500,000, however many policies", "$500,000 per policy", "$100,000"], 0,
     "Right. Per life, regardless of how many policies.", "Not quite. $500,000 per life, regardless of the number of policies.", ["V5-04"])},
  {"type": "rule", "big": "$500,000 per life", "paragraphs": [
    "Every member insurer must belong to the association as a condition of doing business in New Jersey, and stays a member for four years after losing its authority.",
    "It keeps two accounts: life insurance and annuity, and health.",
    "For each life: $500,000 in death benefits; $100,000 in life cash surrender and withdrawal values; $250,000 in annuity cash surrender and withdrawal values; and no more than $500,000 in total for life and annuity benefits.",
    "Any one unallocated annuity contract: $2,000,000. Accident or health policies: unlimited."],
   "facts": ["V5-01", "V5-02", "V5-03", "V5-04", "V5-05", "V5-06", "V5-07", "V5-08", "V5-09"]},
  {"type": "traps", "item": "V5-04b", "traps": [
    {"option": 0, "tag": "Too low", "why": "It's not limited to the smaller policy. The cap is $500,000 per life."},
    {"option": 1, "tag": "Too low", "why": "It's not the larger policy either. $500,000 per life."},
    {"option": 3, "tag": "Most picked", "why": "Adding both ignores the cap. It's $500,000 per life."}]},
  {"type": "numbers", "part": "Part 2 · The limits", "title": "Guaranty association limits", "rows": [
    {"value": "$500,000", "label": "Death benefits, one life", "fact": "V5-04"},
    {"value": "$100,000", "label": "Life cash surrender and withdrawal values", "fact": "V5-05"},
    {"value": "$250,000", "label": "Annuity cash surrender and withdrawal values", "fact": "V5-06"},
    {"value": "$2,000,000", "label": "One unallocated annuity contract", "fact": "V5-08"}]},
  {"type": "rule", "title": "How producers may talk about it", "paragraphs": [
    "No insurer, producer or agent may use the association's existence to sell or induce a purchase.",
    "The insurer delivers the association's summary document before or when the policy is delivered. Its disclaimer warns the association may not cover the policy, and that any coverage has limits and depends on continued residence in New Jersey."],
   "facts": ["V5-10", "V5-11", "V5-12"]},
  {"type": "check", "item": "V5-07a"},
  {"type": "check", "item": "V5-10a"},
  {"type": "wrapup", "story": me("Helen, the guaranty association would cover up to $500,000 in death benefits on your life, not the full $700,000."),
   "client": "There's a state safety net if an insurer fails, with limits. It's a backstop, never a reason to choose an insurer."}]})

# ======================= V.6 ethics =======================
save({"id": "V.6-01-fiduciary", "exam": "nj-life", "topic": "V.6", "order": 1, "title": "Handling the client's money", "length": "long",
 "facts": ["V6-01", "V6-02", "V6-03", "V6-04", "V6-05", "V6-06", "V6-07"], "storyNumbers": ["$400", "Monday", "two", "15"],
 "blocks": [
  {"type": "story", "title": "Handling the client's money", "paragraphs": [
    "On Monday, Andre collects a premium check from a client. He also has a $400 return premium the insurer sent for another client, and a new policy waiting to be delivered.",
    "His business account is a little low this month."]},
  {"type": "chat", "part": "Part 1 · Andre's idea", "lines": [
    {"who": "Andre", "text": "I'll deposit the premium in my business account and send it on later."},
    {"who": "You, his manager", "me": True, "text": "That money isn't yours. It never was."}],
   "ask": P("Premium funds a producer collects must be:", ["Held as a fiduciary and kept separate", "Deposited anywhere, if sent on time", "Kept until month end"], 0,
     "Right. Held in a fiduciary capacity, never commingled.", "Not quite. They're held in a fiduciary capacity and segregated from the producer's own funds.", ["V6-02"])},
  {"type": "rule", "big": "A fiduciary", "paragraphs": [
    "A New Jersey producer acts in a fiduciary capacity.",
    "Premium funds are held as a fiduciary and kept segregated, not commingled with the producer's other money.",
    "Premiums go to the insurer within five business days of receipt, unless a contract or controlling rule says otherwise.",
    "Return premiums due the insured are paid or credited within five business days after the producer receives them."],
   "facts": ["V6-01", "V6-02", "V6-03", "V6-04"]},
  {"type": "traps", "item": "V6-06a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "Not all signatures. Only applications completed face to face."},
    {"option": 1, "tag": "Made up", "why": "Owning another policy has nothing to do with witnessing."},
    {"option": 2, "tag": "Backwards", "why": "The rule isn't about annuities versus life. It's about face-to-face."}]},
  {"type": "rule", "title": "Paperwork deadlines", "paragraphs": [
    "Policies received for delivery go out within 10 calendar days, unless the insured agrees in writing to a longer retention.",
    "A producer witnesses the applicant's signature only when the application was completed face to face. The insurer may waive this in writing in advance.",
    "Within 10 days after a transaction modifying a contract or application, the producer confirms in writing what the client submitted and that it was sent to the insurer."],
   "facts": ["V6-05", "V6-06", "V6-07"]},
  {"type": "numbers", "part": "Part 2 · Andre's to-do list", "title": "Fiduciary deadlines", "rows": [
    {"value": "Five business days", "label": "Send premiums to the insurer", "fact": "V6-03"},
    {"value": "Five business days", "label": "Pay or credit a return premium", "fact": "V6-04"},
    {"value": "10 calendar days", "label": "Deliver a policy received for delivery", "fact": "V6-05"},
    {"value": "10 days", "label": "Confirm a change in writing", "fact": "V6-07"}]},
  {"type": "check", "item": "V6-03a"},
  {"type": "check", "item": "V6-05a"},
  {"type": "wrapup", "story": me("Andre, separate account, premium out within five business days, return premium within five, and the policy delivered within 10."),
   "client": "Your premium never mixes with my own money. It goes to the insurer within five business days."}]})
print("written")
