"""Deepens Chapter I lessons with more scenarios, traps and harder cases, using only existing verified facts.
Run after author-chapter1.py. Safe to run twice: a block that is already present is not added again."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "exams", "nj-life", "lessons")

def P(question, options, answer, right, wrong, facts):
    return {"question": question, "options": options, "answer": answer, "right": right, "wrong": wrong, "facts": facts}

def enrich(lid, before_checks=(), after_story=(), numbers=(), length=None):
    path = os.path.join(D, f"{lid}.json")
    L = json.load(open(path))
    blocks = L["blocks"]
    for blk in after_story:
        if blk not in blocks: blocks.insert(1, blk)
    for blk in before_checks:
        if blk in blocks: continue
        i = next(k for k, b in enumerate(blocks) if b["type"] in ("check", "wrapup"))
        blocks.insert(i, blk)
    trap_items = {b["item"] for b in blocks if b["type"] == "traps"}
    L["blocks"] = blocks = [b for b in blocks if not (b["type"] == "check" and b["item"] in trap_items)]
    for n in numbers:
        if n not in L["storyNumbers"]: L["storyNumbers"].append(n)
    if length: L["length"] = length
    json.dump(L, open(path, "w"), indent=2, ensure_ascii=False)

# ---------- I.1 whole life ----------
enrich("I.1-01-coverage-for-life", length="long",
 after_story=[{"type": "chat", "part": "Priya's first question", "lines": [
    {"who": "Priya", "text": "'Never runs out' sounds great. Is there any way I could lose it?"},
    {"who": "You, her producer", "me": True, "text": "One. Let's be clear about it up front."}],
   "ask": P("Priya stops paying her whole life premiums. Is she still guaranteed coverage for life?", ["No, lifetime coverage depends on paying the premiums", "Yes, whole life never ends"], 0,
     "Right. Whole life covers you for life if premiums are paid.", "Not quite. The lifetime promise is conditioned on paying the premiums.", ["I1-03"])}],
 before_checks=[
  {"type": "traps", "item": "I1-01a", "traps": [
    {"option": 1, "tag": "Backwards", "why": "Paying for a set number of years describes term, the cheaper one."},
    {"option": 2, "tag": "Made up", "why": "Taxes aren't the reason. The cash value is."},
    {"option": 3, "tag": "Made up", "why": "Whole life doesn't require yearly exams. The savings element is what costs more."}]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Priya's coworker says universal life 'isn't real permanent insurance' because its premiums can change. Is universal life permanent?", ["Yes, it's in the permanent family", "No, only whole life is permanent"], 0,
      "Right. Whole life, universal life and variable universal life are all permanent.", "Not quite. Universal life is a form of permanent insurance.", ["I1-02"]),
    P("Which family does variable universal life belong to?", ["Permanent", "Term"], 0,
      "Right. It's permanent, like whole life and universal life.", "Not quite. Variable universal life is permanent insurance.", ["I1-02"])]}])

enrich("I.1-02-paying-for-whole-life", length="long",
 after_story=[{"type": "chat", "part": "The family argument", "lines": [
    {"who": "Marcus's cousin", "text": "Term is a fraction of the price. Whole life is a ripoff."},
    {"who": "You, Marcus's producer", "me": True, "text": "It's cheaper today. The question is how long he needs coverage."}],
   "ask": P("Today, for the same coverage, whole life premiums compared with term are:", ["Several times higher", "About the same", "Lower"], 0,
     "Right. Whole life starts several times higher than term.", "Not quite. Whole life premiums start several times higher than term.", ["I1-05"])}],
 before_checks=[
  {"type": "traps", "item": "I1-05a", "traps": [
    {"option": 0, "tag": "Backwards", "why": "Term is the cheap one early. It's later years where it gets expensive."},
    {"option": 2, "tag": "Sounds fair", "why": "The totals aren't the same. Renewing term into later years eventually costs more."},
    {"option": 3, "tag": "Made up", "why": "Term never builds cash value, and it isn't cheaper throughout."}]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Two 45-year-olds buy the same whole life coverage. One picks 20-pay, the other ordinary whole life. Who pays more each year?", ["The 20-pay buyer", "The ordinary whole life buyer", "They pay the same"], 0,
      "Right. Same coverage, fewer years of payments.", "Not quite. 20-pay squeezes the premiums into 20 years, so each payment is higher.", ["I1-04"]),
    P("Marcus only needs coverage for 10 years, until his mortgage is paid. Which argument for whole life still applies?", ["The long-run savings argument no longer applies", "Whole life is cheaper in year one"], 0,
      "Right. The long-run advantage only shows up if you'd renew term into later years.", "Not quite. Whole life is smaller than renewing term into later years. If he won't need those years, that argument fades.", ["I1-05"])]}],
 numbers=["45", "10 years"])

# ---------- I.2 variable and universal life ----------
enrich("I.2-01-variable-life",
 before_checks=[
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Ellen's policy has a $300,000 face amount, and she chose the option of face amount plus premiums paid. She's paid $40,000 in premiums. The death benefit is:", ["$340,000", "$300,000", "$260,000"], 0,
      "Right. Face amount plus premiums paid.", "Not quite. Under that option it's the face amount plus premiums paid: $340,000.", ["I2-21"]),
    P("Over the next decade Ellen's cash value grows, with a level death benefit. Her net amount at risk:", ["Falls", "Rises", "Stays the same"], 0,
      "Right. More cash value, less of the insurer's money at risk.", "Not quite. It falls as the cash value grows.", ["I2-22"]),
    P("Ellen's cash value drops 15% in a bad year. Who picked the investments behind it?", ["Ellen did, from the options offered", "The insurer, from its general account"], 0,
      "Right. Variable life's cash value follows investments the owner chooses.", "Not quite. In variable life, the owner chooses the investments, typically mutual funds.", ["I2-01"])]}],
 numbers=["$40,000", "$340,000", "$260,000", "15%"])
enrich("I.2-02-universal-life",
 before_checks=[
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Tom skips a year of premiums, but his account value still covers the charges. His coverage:", ["Continues, paid from the account value", "Ends immediately", "Converts to term"], 0,
      "Right. The account value drops, but the policy stays in force while it covers the charges.", "Not quite. Coverage ends only if the account value keeps dropping until it can't cover the charges.", ["I2-11"]),
    P("Tom's sister has flexible-premium variable life. Her cash value can no longer cover fees and expenses. Her policy:", ["May lapse without value", "Stays in force for life", "Becomes paid up"], 0,
      "Right. Premiums can flex, but they have to cover the fees.", "Not quite. It may lapse without value.", ["I2-20"])]}])
# ---------- I.3 term ----------
enrich("I.3-01-term-protection-only", length="long",
 after_story=[{"type": "chat", "part": "Aisha's budget", "lines": [
    {"who": "Aisha", "text": "I can spend about the same each month either way. Which gets my kids the most protection?"},
    {"who": "You, her producer", "me": True, "text": "For pure protection, one type wins."}],
   "ask": P("Which generally gives the largest coverage per premium dollar?", ["Term", "Whole life", "Universal life"], 0,
     "Right. Term gives the most protection for the money.", "Not quite. Term generally offers the largest protection per premium dollar.", ["I3-05"])}],
 before_checks=[
  {"type": "traps", "item": "I3-01a", "traps": [
    {"option": 0, "tag": "Most picked", "why": "The face amount is a death benefit. No death during the term, no payout."},
    {"option": 1, "tag": "Doesn't exist", "why": "Term builds no cash value, so there's nothing to pay."},
    {"option": 2, "tag": "Wrong product", "why": "A standard term policy doesn't refund premiums."}]},
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Aisha dies in year 12 of her 20-year term. The policy:", ["Pays the death benefit", "Pays nothing", "Refunds her premiums"], 0,
      "Right. Death during the term means it pays.", "Not quite. She died during the term, so it pays the death benefit.", ["I3-01"]),
    P("Aisha's sister wants coverage that also builds savings. Is term the right fit?", ["No, term builds no cash value", "Yes"], 0,
      "Right. Savings means a cash value policy.", "Not quite. Term builds no cash value.", ["I3-02"]),
    P("In the early years, term premiums compared with whole life for the same coverage are generally:", ["Lower", "Higher", "The same"], 0,
      "Right. Lower early, no cash value.", "Not quite. Term generally has lower premiums in the early years.", ["I3-02"])]}],
 numbers=["12"])

enrich("I.3-02-renew-convert-reenter",
 before_checks=[
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Luis converts to whole life during the conversion period. Compared with his term premium, his new premium:", ["Will be higher", "Stays the same", "Depends on a new medical exam"], 0,
      "Right. No good health needed, but the new premium is higher.", "Not quite. The new premium will be higher.", ["I3-04"]),
    P("Each time Luis renews his term, his premium:", ["May rise", "Is locked at the original rate", "Drops"], 0,
      "Right. Renewal is guaranteed; the price isn't.", "Not quite. Premiums may rise at each renewal.", ["I3-03"])]}])
# ---------- I.4 annuities ----------
enrich("I.4-01-immediate-or-deferred",
 before_checks=[
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Two years into income payments, Rosa wants to withdraw extra money from the account. Generally:", ["She can't", "She can, with a surrender charge"], 0,
      "Right. Once income payments begin, withdrawals generally aren't available.", "Not quite. Once income begins, she generally can't withdraw from the account.", ["I4-29"]),
    P("An insurer wants to sell one contract form as both an immediate and a deferred annuity. Allowed?", ["No", "Yes"], 0,
      "Right. One form can't be issued as both.", "Not quite. The same form may not be issued as both an immediate and a deferred annuity.", ["I4-41"]),
    P("The years Sam's money grows before any income starts are called:", ["The accumulation phase", "The annuitization phase", "The free look"], 0,
      "Right. Accumulation comes first.", "Not quite. That's the accumulation phase.", ["I4-02"])]}])
enrich("I.4-02-four-annuity-types",
 before_checks=[
  {"type": "cases", "part": "Harder cases", "cases": [
    P("A client says, 'My fixed annuity guarantees today's 4.5% rate forever.' What's actually guaranteed?", ["Only the minimum rate", "The current rate for life"], 0,
      "Right. Only the minimum is guaranteed.", "Not quite. Only the minimum interest rate is guaranteed.", ["I4-03"]),
    P("Which annuity has no limits on gains or losses?", ["A variable annuity", "A RILA", "A fixed indexed annuity"], 0,
      "Right. The owner directs money among funds, uncapped either way.", "Not quite. A variable annuity has no limits on gains or losses.", ["I4-06"]),
    P("Who sets the parameters that limit a RILA's gains and losses?", ["The insurer", "The owner", "The SEC"], 0,
      "Right. The insurer generally sets them.", "Not quite. The insurer generally sets parameters limiting both.", ["I4-12"]),
    P("Which two must register with the SEC?", ["RILAs and variable annuities", "Fixed and fixed indexed annuities"], 0,
      "Right. Those two are securities.", "Not quite. RILAs and variable annuities are the securities.", ["I4-07"])]}],
 numbers=["4.5%"])
enrich("I.4-03-index-crediting",
 before_checks=[
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Cap 5%. The index rises 9%, with no participation rate or spread. Credited:", ["5%", "9%", "4%"], 0,
      "Right. The cap is the maximum.", "Not quite. The cap limits it to 5%.", ["I4-21"]),
    P("Participation rate 80% and a 1% spread. The index rises 10%. Credited:", ["7%", "8%", "9%"], 0,
      "Right. 80% of 10% is 8%, then subtract the 1% spread.", "Not quite. Apply the participation rate first (8%), then subtract the spread: 7%.", ["I4-20", "I4-22", "I4-23"])]}],
 numbers=["5%", "9%", "4%", "10%", "3%", "7%", "13%", "80%", "1%", "8%"])

enrich("I.4-04-floors-and-buffers",
 before_checks=[
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Nora's friend has a 10% floor instead of a buffer. The index falls 25%. Her loss:", ["10%", "15%", "25%"], 0,
      "Right. A floor stops the loss at 10%. Compare: a 10% buffer would have left 15%.", "Not quite. With a floor, the loss stops at the floor: 10%.", ["I4-26", "I4-25"]),
    P("A variable annuity owner paid $100,000, withdrew $20,000, and dies when the account is worth $70,000. With the common death benefit, the beneficiary gets:", ["$80,000", "$70,000", "$100,000"], 0,
      "Right. The greater of $70,000 or payments minus withdrawals ($80,000).", "Not quite. It's the greater of the account value or payments minus withdrawals: $80,000.", ["I4-30"])]}],
 numbers=["25%", "15%", "$100,000", "$20,000", "$70,000", "$80,000"])
# ---------- I.5 joint ----------
enrich("I.5-01-joint-policies",
 before_checks=[
  {"type": "cases", "part": "Harder cases", "cases": [
    P("Compared with two separate individual policies, a first-to-die policy generally costs:", ["Less", "More", "The same"], 0,
      "Right. It costs less than two individual policies.", "Not quite. It costs less than two individual policies.", ["I5-01"]),
    P("Ken dies first under the couple's survivorship policy, of natural causes. The policy pays:", ["Nothing yet: it pays at the last death", "The full benefit to Mei now"], 0,
      "Right. Second-to-die pays when the last insured dies.", "Not quite. A survivorship policy pays when the last insured dies.", ["I5-02"])]}])
print("enriched")
