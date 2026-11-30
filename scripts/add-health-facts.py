"""Facts for the NJ Accident and Health exam. Every fact quotes its saved source verbatim and gets one question.
Safe to run again: existing fact ids are skipped. Batch 1: individual health policy provisions (N.J.S.A. 17B:26)."""
import json, os
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "exams", "nj-health", "topics")


def F(fid, topic, source, statement, quote, stem, options, answer, explanation, kind="recall", style=None):
    item = dict(id=fid + "a", version=1, kind=kind, difficulty=0, stem=stem, options=options, answer=answer, explanation=explanation)
    if style:
        item["optionStyle"] = style
    return dict(id=fid, topic=topic, source=source, statement=statement, quote=quote, item=item)


FACTS = [
# ---------- II.1 Mandatory provisions ----------
F("HII1-01", "II.1", "njsa-17b-26-3", "Every individual health policy in New Jersey must contain the required uniform provisions, worded as in the statute or in approved wording that is not less favorable to the insured.",
  "may, at its option, substitute for one or more of such provisions corresponding provisions of different wording approved by the commissioner which are in each instance not less favorable in any respect to the insured",
  "An insurer wants to reword one of the required provisions in its individual health policy. When is that allowed?",
  ["Whenever the producer explains the change to the buyer", "If the commissioner approves wording no less favorable to the insured", "Only for policies sold to groups of ten or more", "If the new wording saves the insured premium"], 1,
  "The required provisions must appear as written in the statute, or in different wording the commissioner approves that is not less favorable in any respect to the insured."),
F("HII1-02", "II.1", "njsa-17b-26-4", "Under the entire contract provision, the policy plus endorsements and attached papers is the whole contract; changes need an executive officer's approval endorsed on the policy, and no agent can change it or waive its provisions.",
  "No agent has authority to change this policy or to waive any of its provisions.",
  "A producer tells a client he'll waive the policy's waiting period for her. Under the entire contract provision, what is that promise worth?",
  ["Nothing unless an insurer officer endorses the change on the policy", "It binds the insurer once the client signs a copy of it", "It binds the insurer for the first policy year only", "It holds if the producer confirms it in an email"], 0,
  "Only a change approved by an executive officer of the insurer and endorsed on or attached to the policy is valid. No agent can change the policy or waive its terms.", "scenario"),
F("HII1-03", "II.1", "njsa-17b-26-5", "Under the time limit on certain defenses, after 2 years from issue no misstatement in the application, except a fraudulent one, can be used to void the policy or deny a claim starting after that period.",
  "After 2 years from the date of issue of this policy no misstatements, except fraudulent misstatements, made by the applicant in the application for such policy shall be used to void the policy",
  "Three years after issue, an insurer finds an innocent mistake on the application. Can it use the mistake to deny a claim that started this year?",
  ["Yes, any misstatement can void a health policy", "Yes, if the insurer refunds all the premiums", "No, after 2 years only fraudulent misstatements can be used", "No, but it can cancel the policy at renewal"], 2,
  "After 2 years from issue, misstatements other than fraudulent ones can't be used to void the policy or deny a claim that begins after that period.", "scenario"),
F("HII1-04", "II.1", "njsa-17b-26-5", "After 2 years from issue, a claim can't be reduced or denied because a condition existed before coverage began, unless the policy excludes that condition by name or specific description.",
  "No claim for loss incurred or disability (as defined in the policy) commencing after 2 years from the date of issue of this policy shall be reduced or denied on the ground that a disease or physical condition not excluded from coverage by name or specific description",
  "A claim begins 30 months after issue. The insurer learns the condition existed before coverage, but the policy never excluded it by name. Can the insurer deny the claim on that ground?",
  ["Yes, any condition that existed before coverage is excluded", "No, since the claim began after 2 years and the condition wasn't excluded by name", "Yes, if the insured didn't know about the condition", "No, but it may cut the benefit in half"], 1,
  "A loss beginning after 2 years from issue can't be reduced or denied because the condition existed before coverage, unless the policy excluded it by name or specific description.", "scenario"),
F("HII1-05", "II.1", "njsa-17b-26-6", "The required grace period is at least 7 days for weekly premium policies, 10 days for monthly premium policies, and 31 days for all other policies, and the policy stays in force during it.",
  "insert a number not less than “7” for weekly premium policies, “10” for monthly premium policies and “31” for all other policies",
  "What is the minimum grace period for an individual health policy with premiums due monthly?",
  ["7 days", "10 days", "31 days", "60 days"], 1,
  "The minimum is 7 days for weekly premiums, 10 days for monthly premiums, and 31 days for all other modes.", style="ordered"),
F("HII1-06", "II.1", "njsa-17b-26-6", "The grace period applies to each premium after the first, and the policy continues in force during it.",
  "will be granted for the payment of each premium falling due after the first premium, during which grace period the policy shall continue in force",
  "A client's quarterly premium is due, and she pays it within the grace period. What was her coverage status in the days before she paid?",
  ["Suspended until the payment arrived", "In force throughout the grace period", "Covering accidents but not sickness", "Lapsed, then reinstated when she paid"], 1,
  "The policy continues in force during the grace period granted for each premium after the first.", "scenario"),
F("HII1-07", "II.1", "njsa-17b-26-7", "If the insurer accepts a late premium without asking for a reinstatement application, the policy is reinstated.",
  "without requiring in connection therewith an application for reinstatement, shall reinstate the policy",
  "A client's health policy lapsed. Weeks later, the insurer accepts her late premium without asking for an application. What happens?",
  ["The policy stays lapsed pending underwriting", "The insurer refunds the late premium", "The policy is reinstated", "She waits 45 days for a decision"], 2,
  "Accepting the premium without requiring a reinstatement application reinstates the policy.", "scenario"),
F("HII1-08", "II.1", "njsa-17b-26-7", "If the insurer requires a reinstatement application and issues a conditional receipt, the policy is reinstated when approved or on the 45th day after the receipt unless the insurer has disapproved it in writing.",
  "upon the forty-fifth day following the date of such conditional receipt unless the insurer has previously notified the insured in writing of its disapproval",
  "An insurer takes a reinstatement application with the premium, gives a conditional receipt, and then says nothing. When is the policy reinstated?",
  ["On the 10th day after the receipt", "On the 31st day after the receipt", "On the 45th day after the receipt", "On the 60th day after the receipt"], 2,
  "Without approval or written disapproval, the policy is reinstated on the 45th day after the conditional receipt.", style="ordered"),
F("HII1-09", "II.1", "njsa-17b-26-7", "A reinstated health policy covers accidental injuries sustained after reinstatement, and sickness only if it begins more than 10 days after reinstatement.",
  "loss due to such sickness as may begin more than 10 days after such date",
  "A policy was reinstated on June 1. The insured gets sick on June 6. Is the sickness covered?",
  ["Yes, coverage is fully restored on reinstatement", "No, June 6 is too soon after reinstatement", "Yes, if the insured was healthy at reinstatement", "No, sickness after a lapse is excluded for a year"], 1,
  "Accidents are covered from reinstatement, but sickness is covered only if it begins more than 10 days after reinstatement.", "scenario"),
F("HII1-10", "II.1", "njsa-17b-26-8", "Written notice of claim must be given within 20 days after a covered loss occurs or begins, or as soon as reasonably possible.",
  "Written notice of claim must be given to the insurer within 20 days after the occurrence or commencement of any loss covered by the policy",
  "How soon after a covered loss must written notice of claim be given to the insurer?",
  ["Within 10 days", "Within 20 days", "Within 31 days", "Within 90 days"], 1,
  "Notice is due within 20 days after the loss occurs or begins, or as soon after that as is reasonably possible.", style="ordered"),
F("HII1-11", "II.1", "njsa-17b-26-9", "If the insurer doesn't send claim forms within 15 days after notice of claim, the claimant can meet the proof of loss requirement with his or her own written proof.",
  "If such forms are not furnished within 15 days after the giving of such notice the claimant shall be deemed to have complied",
  "A claimant gave notice of claim 20 days ago and still has no claim forms. What can she do?",
  ["Wait, since proof of loss requires the insurer's forms", "Submit her own written proof covering the loss", "Sue the insurer immediately", "Ask the producer to approve the claim"], 1,
  "If forms don't arrive within 15 days after notice, the claimant complies by submitting written proof of the occurrence, character and extent of the loss within the proof of loss deadline.", "scenario"),
F("HII1-12", "II.1", "njsa-17b-26-10", "Written proof of loss is due within 90 days after the loss, and a late proof is still accepted if it wasn't reasonably possible sooner, but no later than 1 year after it was due unless the claimant lacked legal capacity.",
  "in no event, except in the absence of legal capacity, later than 1 year from the time proof is otherwise required",
  "Proof of loss was due in March, but the claimant was hospitalized and couldn't send it. What is the latest it can be accepted, assuming she has legal capacity?",
  ["30 days after it was due", "90 days after it was due", "1 year after it was due", "2 years after it was due"], 2,
  "Late proof is accepted if it wasn't reasonably possible on time, but no later than 1 year after it was due, except when the claimant lacks legal capacity.", "scenario", style="ordered"),
F("HII1-13", "II.1", "njsa-17b-26-11", "Claims other than periodic payments are paid immediately on receiving written proof of loss; periodic benefits are paid at least monthly.",
  "(insert period for payment which must not be less frequently than monthly)",
  "An insured is receiving disability income benefits under an individual policy. How often must the insurer pay those periodic benefits, at a minimum?",
  ["Weekly", "Monthly", "Quarterly", "Annually"], 1,
  "Accrued periodic benefits must be paid no less often than monthly. Other claims are paid immediately on receipt of written proof of loss.", style="ordered"),
F("HII1-14", "II.1", "njsa-17b-26-12", "Loss of life benefits go to the named beneficiary or, if none, to the insured's estate; all other benefits are payable to the insured.",
  "All other indemnities will be payable to the insured.",
  "Under the payment of claims provision, who receives disability benefits under an individual health policy?",
  ["The insured", "The beneficiary", "The policyowner's estate", "The insured's employer"], 0,
  "Only loss of life benefits follow the beneficiary designation (or go to the estate). All other benefits are payable to the insured."),
F("HII1-15", "II.1", "njsa-17b-26-12", "Under an optional facility of payment clause, if benefits are payable to the estate or to a minor or someone unable to give a valid release, the insurer may pay up to $1,000 to a relative it deems equitably entitled.",
  "insert an amount which shall not exceed $1,000.00",
  "A small benefit is payable to the insured's estate. Under the facility of payment clause, up to how much may the insurer pay to a relative it deems equitably entitled?",
  ["$500", "$1,000", "$2,000", "$5,000"], 1,
  "The facility of payment clause lets the insurer pay up to $1,000 to a blood relative or relative by marriage it deems equitably entitled, which fully discharges it to that extent.", style="ordered"),
F("HII1-16", "II.1", "njsa-17b-26-12", "At the insurer's option, medical benefits may be paid directly to the hospital or provider unless the insured asks otherwise in writing by the time proof of loss is filed.",
  "be paid directly to the hospital or person rendering such services",
  "Can an insurer pay a hospital directly for the insured's covered bill?",
  ["No, benefits go to the insured, who pays the hospital", "Yes, at its option, unless the insured objects in writing", "Yes, once a court approves the assignment", "No, unless the hospital is in the insurer's network"], 1,
  "The policy may let the insurer pay hospital, nursing, medical or surgical benefits directly to the provider, unless the insured requests otherwise in writing by the time proof of loss is filed."),
F("HII1-17", "II.1", "njsa-17b-26-13", "The insurer may, at its own expense, examine the insured as often as reasonably required while a claim is pending, and perform an autopsy where not forbidden by law.",
  "The insurer at its own expense shall have the right and opportunity to examine the person of the insured when and as often as it may reasonably require during the pendency of a claim",
  "While a disability claim is pending, the insurer asks the insured to see its doctor. Who pays for the exam?",
  ["The insured", "The insurer", "The insured's health plan", "The cost is split evenly"], 1,
  "The insurer has the right to examine the insured as often as reasonably required during a claim, at its own expense.", "scenario"),
F("HII1-18", "II.1", "njsa-17b-26-14", "No lawsuit on the policy may be brought until 60 days after proof of loss is furnished, or later than 3 years after proof of loss was required.",
  "prior to the expiration of 60 days after written proof of loss has been furnished",
  "An insured sent written proof of loss 30 days ago and the claim is still unpaid. Can she sue the insurer on the policy yet?",
  ["Yes, immediately", "No, she must wait until 60 days after furnishing proof of loss", "No, she must wait 1 year", "Yes, once a producer confirms the claim"], 1,
  "A suit can't be brought until 60 days after written proof of loss is furnished, and no later than 3 years after proof was required.", "scenario"),
F("HII1-19", "II.1", "njsa-17b-26-14", "A lawsuit on an individual health policy can't be brought later than 3 years after proof of loss was required to be furnished.",
  "No such action shall be brought after the expiration of 3 years after the time written proof of loss is required to be furnished.",
  "What is the latest an insured can sue on an individual health policy, measured from when proof of loss was required?",
  ["1 year", "2 years", "3 years", "6 years"], 2,
  "The legal actions provision allows suit no later than 3 years after the time written proof of loss is required.", style="ordered"),
F("HII1-20", "II.1", "njsa-17b-26-15", "Unless the insured names an irrevocable beneficiary, the insured can change the beneficiary or assign the policy without the beneficiary's consent.",
  "the consent of the beneficiary or beneficiaries shall not be requisite to surrender or assignment of this policy or to any change of beneficiary",
  "An insured named her sister as revocable beneficiary on an accident policy and now wants to name her husband. Whose consent does she need?",
  ["Her sister's", "The insurer's medical director's", "No one else's, since the designation is revocable", "Her husband's"], 2,
  "Unless the designation is irrevocable, the right to change beneficiary belongs to the insured and the beneficiary's consent isn't needed.", "scenario"),
# ---------- II.2 Optional provisions ----------
F("HII2-01", "II.2", "njsa-17b-26-16", "Optional provisions may appear in a policy only in the statute's words or in approved wording not less favorable to the insured.",
  "unless such provisions are in the words in which the same appear in the applicable section",
  "An insurer adds a change of occupation clause to its health policy. How must it be worded?",
  ["Any way the insurer chooses, since the clause is optional", "As in the statute, or in approved wording not less favorable to the insured", "As the producer explains it at sale", "Only in the wording the NAIC publishes"], 1,
  "Optional provisions don't have to be included, but if they are, they must use the statute's words or approved wording that is not less favorable to the insured."),
F("HII2-02", "II.2", "njsa-17b-26-17", "Under the change of occupation provision, if the insured moves to a more hazardous occupation, benefits are reduced to what the premium paid would buy at that occupation's rates.",
  "the insurer will pay only such portion of the indemnities provided in this policy as the premium paid would have purchased at the rates and within the limits fixed by the insurer for such more hazardous occupation",
  "An accountant with a disability policy becomes a roofer and is hurt on the job. Under a change of occupation clause, what does the insurer pay?",
  ["The full benefit, since the policy was issued to an accountant", "Nothing, since he didn't report the new job", "What his premium would have bought at a roofer's rates", "Half the benefit, by law"], 2,
  "With a move to a more hazardous occupation, benefits are cut to what the premium paid would have purchased at the rates for that occupation.", "scenario"),
F("HII2-03", "II.2", "njsa-17b-26-17", "If the insured moves to a less hazardous occupation, the insurer reduces the premium rate and refunds the excess unearned premium on proof of the change.",
  "will reduce the premium rate accordingly, and will return the excess pro rata unearned premium",
  "A firefighter with a disability policy becomes an office manager and sends proof of the change. Under a change of occupation clause, what happens?",
  ["Nothing changes until the next renewal", "The insurer lowers the rate and refunds the excess unearned premium", "The benefit amount increases to match the old premium", "The policy is reissued with a new waiting period"], 1,
  "For a less hazardous occupation, the insurer reduces the premium rate and returns the excess pro rata unearned premium.", "scenario"),
F("HII2-04", "II.2", "njsa-17b-26-18", "Under the misstatement of age provision, benefits are adjusted to what the premium paid would have purchased at the correct age.",
  "all amounts payable under this policy shall be such as the premium paid would have purchased at the correct age",
  "An insured understated her age on a health policy application. Under the misstatement of age provision, what happens when she files a claim?",
  ["The claim is denied for misrepresentation", "Benefits are adjusted to what her premium would buy at her correct age", "The insurer pays in full and bills the premium difference", "The policy is rescinded and premiums refunded"], 1,
  "The insurer pays what the premium paid would have purchased at the correct age.", "scenario"),
F("HII2-05", "II.2", "njsa-17b-26-19", "Under the other insurance in this insurer provision, coverage above the insurer's stated limit across its own policies is void and the premiums for that excess are returned.",
  "the excess insurance shall be void and all premiums paid for such excess shall be returned",
  "An insured holds two accident policies from the same insurer, together exceeding the limit the policy states. What happens to the excess?",
  ["It is paid in full, since both premiums were paid", "It isn't owed, and the extra premium comes back", "It is converted to life insurance", "It is held until the next policy anniversary"], 1,
  "Coverage above the stated limit across the same insurer's policies is void, and the premiums paid for the excess are returned.", "scenario"),
F("HII2-06", "II.2", "njsa-17b-26-20", "Under the insurance with other insurers provision, if the insurer wasn't told of other coverage for the same expense before the loss, it pays only its proportionate share and refunds the excess premium.",
  "of which this insurer has not been given written notice prior to the occurrence or commencement of loss",
  "An insured has two medical expense policies from different insurers, and never told the second insurer about the first. Under the insurance with other insurers provision, what does the second insurer pay?",
  ["The full amount of its benefit", "Only its proportionate share of the loss, plus a premium refund for the excess", "Nothing, since undisclosed coverage voids the policy", "Whatever the first insurer doesn't pay"], 1,
  "If it had no written notice of the other coverage before the loss, the insurer is liable only for its pro rata share and returns the excess premium.", "scenario"),
F("HII2-07", "II.2", "njsa-17b-26-22", "Under the relation of earnings to insurance provision, if total disability benefits from all coverage exceed the insured's earnings, the insurer pays only a proportionate share, but total benefits won't be cut below $200 a month or the stated benefit, whichever is less.",
  "shall not operate to reduce the total monthly amount of benefits payable under all such coverage upon the insured below the sum of two hundred dollars",
  "What is the purpose of the relation of earnings to insurance provision in a disability income policy?",
  ["To raise benefits each year with inflation", "To keep him from collecting more than he made at work", "To pay a bonus for returning to work early", "To refund premiums if no claim is ever made"], 1,
  "If total loss of time benefits from all coverage exceed the insured's earnings, the insurer pays only a proportionate share, so the insured isn't paid more than he earned."),
F("HII2-08", "II.2", "njsa-17b-26-23", "Under the unpaid premium provision, any premium due and unpaid when a claim is paid may be deducted from the claim payment.",
  "any premium then due and unpaid or covered by any note or written order may be deducted therefrom",
  "An insured files a $2,000 claim while a $150 premium is due and unpaid. Under the unpaid premium provision, what can the insurer do?",
  ["Deny the claim until the premium is paid", "Deduct the $150 from the claim payment", "Cancel the policy and pay nothing", "Pay $2,000 and sue for the premium"], 1,
  "When a claim is paid, any premium then due and unpaid may be deducted from the payment.", "scenario"),
F("HII2-09", "II.2", "njsa-17b-26-24", "Under the cancellation provision, the insurer may cancel with at least 5 days' written notice and refunds unearned premium pro rata; if the insured cancels, the refund uses the short-rate table.",
  "If the insurer cancels, the earned premium shall be computed pro-rata.",
  "Under the optional cancellation provision, how is the refund figured when the insurer cancels the policy?",
  ["Short-rate, with a cancellation charge", "Pro rata, for the unused time", "No refund is due", "Half the annual premium"], 1,
  "If the insurer cancels, the earned premium is computed pro rata. If the insured cancels, the short-rate table applies."),
F("HII2-10", "II.2", "njsa-17b-26-24", "Under the cancellation provision, the insurer must give written notice of at least five days, and cancellation doesn't affect claims that began before it took effect.",
  "Cancellation shall be without prejudice to any claim originating prior to the effective date of cancellation.",
  "An insurer cancels a policy under its cancellation provision. The insured had a claim that began two weeks earlier. What happens to that claim?",
  ["It is denied, since the policy is canceled", "It is still payable as usual", "It is paid at half the benefit", "It is refiled with a new insurer"], 1,
  "Cancellation is without prejudice to any claim that began before the cancellation's effective date.", "scenario"),
F("HII2-11", "II.2", "njsa-17b-26-25", "Under the conformity with state statutes provision, any policy provision that conflicts with the laws of the insured's state on the effective date is amended to meet that state's minimum requirements.",
  "is hereby amended to conform to the minimum requirements of such statutes",
  "A policy provision conflicts with the law of the state where the insured lives on the policy's effective date. Under the conformity with state statutes provision, what happens?",
  ["The whole policy is void", "The provision is read to meet the state's minimums", "The insured picks which version applies", "The insurer reissues the policy within 30 days"], 1,
  "The conflicting provision is amended to conform to the minimum requirements of that state's statutes."),
F("HII2-12", "II.2", "njsa-17b-26-26", "Under the illegal occupation provision, the insurer isn't liable for a loss to which committing or attempting a felony, or working in an illegal occupation, contributed.",
  "a contributing cause was the insured's commission of or attempt to commit a felony",
  "An insured is injured while attempting a burglary, a felony. If the policy has the illegal occupation provision, is the injury covered?",
  ["Yes, all accidental injuries are covered", "No, the felony contributed to the loss", "Yes, unless the insured is convicted", "Only the first $1,000 is covered"], 1,
  "The insurer isn't liable for a loss to which committing or attempting a felony, or an illegal occupation, was a contributing cause.", "scenario"),
F("HII2-13", "II.2", "njsa-17b-26-27", "Under the intoxicants and narcotics provision, the insurer isn't liable for losses resulting from intoxication or narcotics, unless the narcotic was taken on a physician's advice.",
  "unless administered on the advice of a physician",
  "An insured is hurt in a fall while under the influence of a narcotic his doctor prescribed and told him to take. Under the intoxicants and narcotics provision, is the loss excluded?",
  ["Yes, any narcotic use excludes the loss", "No, a doctor-advised narcotic is an exception", "Yes, unless he fell at his own home", "No, the provision applies only to alcohol"], 1,
  "The exclusion doesn't apply when the narcotic was administered on the advice of a physician.", "scenario"),
# ---------- IV.3 Dependent children benefits ----------
F("HIV3-01", "IV.3", "njsa-17b-26-2b", "Coverage for an unmarried dependent child who is incapable of self-sustaining employment because of intellectual disability or physical handicap doesn't end at the limiting age if proof is sent within 31 days of reaching that age.",
  "if the policyholder has within 31 days of such dependent's attainment of the limiting age submitted proof of such dependent's incapacity",
  "A covered child with a physical handicap that began before age 19, and who can't support himself, is reaching the policy's limiting age. What must the parent do to keep his coverage?",
  ["Send proof of his condition by his 19th birthday", "Send proof of his condition within 31 days of reaching the limit", "Nothing, since coverage simply continues", "Reapply for him at every renewal"], 1,
  "Coverage continues while the policy stays in force and the condition lasts, if proof of incapacity is submitted within 31 days of the child reaching the limiting age.", "scenario"),
F("HIV3-02", "IV.3", "njsa-17b-26-2g", "Individual policies that cover dependents on an expense incurred basis must cover a newborn from the moment of birth, including congenital defects and birth abnormalities.",
  "shall be payable with respect to a newly born child of that insured from the moment of birth",
  "A family health policy covers dependents. When does coverage for the insured's newborn begin?",
  ["At birth", "30 days after birth", "90 days after birth", "At the next policy renewal"], 0,
  "Benefits for children are payable for a newborn from the moment of birth, including care for congenital defects and birth abnormalities.", style="ordered"),
F("HIV3-03", "IV.3", "njsa-17b-26-2g", "If an extra premium is required for a child, the policy may require notice of the birth and the premium within 90 days for newborn coverage to continue past 90 days.",
  "must be furnished to the insurer within 90 days after the date of birth in order to have the coverage continue beyond such 90-day period",
  "A policy charges an added premium for each child. To keep a newborn covered beyond the first weeks, by when may the policy require notice of the birth and payment?",
  ["Within 10 days after birth", "Within 31 days after birth", "Within 90 days after birth", "By the next policy anniversary"], 2,
  "If a specific premium is required, the policy may require notice of birth and payment within 90 days for coverage to continue beyond 90 days.", style="ordered"),
]


def main():
    os.makedirs(T, exist_ok=True)
    by = {}
    for f in FACTS:
        by.setdefault(f["topic"], []).append(f)
    added = 0
    for topic, facts in by.items():
        path = os.path.join(T, f"{topic}.json")
        tf = json.load(open(path)) if os.path.exists(path) else {"exam": "nj-health", "topic": topic, "facts": []}
        have = {x["id"] for x in tf["facts"]}
        for f in facts:
            if f["id"] in have:
                continue
            it = f["item"]
            if it.get("optionStyle") != "ordered":  # spread keys across A-D
                want = sum(map(ord, f["id"])) % 4
                o = it["options"]; k = (it["answer"] - want) % 4
                it["options"] = o[k:] + o[:k]; it["answer"] = want
            tf["facts"].append({"id": f["id"], "statement": f["statement"], "source": f["source"], "quote": f["quote"], "items": [f["item"]]})
            added += 1
        open(path, "w").write(json.dumps(tf, indent=2, ensure_ascii=False) + "\n")
    print("added", added, "facts")


main()
