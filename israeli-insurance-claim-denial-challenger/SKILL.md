---
name: israeli-insurance-claim-denial-challenger
description: "Prepares an objection for the policyholder to send, does not represent them. Reads an Israeli insurer's denial or partial-payment letter against the user's own policy, maps each reason (exclusion, pre-existing condition, non-disclosure, appraiser and more) to the clause and the insurer's duties under the Insurance Contract Law and the CMA claims circular, then drafts an objection letter, a CMA complaint, a deadline sheet and a small-claims note. Use when a home, health, travel, life, disability or critical-illness claim was denied, underpaid or delayed. Denials get reversed on policy text and the insurer's own breaches. Do NOT use for car or road-accident claims (israeli-car-accident-claim), choosing policies (israeli-insurance-comparator), double coverage (israeli-insurance-duplication-checker), filing the suit itself (israeli-small-claims-court), or Bituach Leumi, pension-fund or kupat cholim basic-basket decisions."
license: MIT
compatibility: "Works in any agent. The deadline helper needs Python 3 with no network (terminal agents, or chat apps with code execution). Without code execution, follow the date arithmetic written in Step 4."
---

# Israeli Insurance Claim Denial Challenger

## Legal notice

This is a free information tool operated by an AI model. It reads the insurer's letter against the policy pages and the published rules you provide, and helps you organise your own objection and complaint. All of its outputs are produced automatically by an AI model, with no involvement, review, or approval by an advocate or an insurance agent. The output is not legal advice and not a legal opinion, but a general explanation and a template only: it does not read the full file of your matter, does not check current case law, does not examine medical or engineering findings on their merits, and does not examine your specific circumstances. It does not compare, recommend or arrange insurance policies. An AI model may err, omit data, or present a wrong conclusion.

Any text this tool drafts is an automatic draft for your personal preparation only. You review it, change it, sign it and send it yourself. It is not a document prepared by an advocate and must not be relied on as evidence. This tool is not a substitute for advice that takes account of the particular circumstances and needs of each person. Before starting proceedings, signing a settlement or a waiver, or filing with an authority or a court, consult an advocate. All use of its output is the user's sole responsibility.

## Problem

The insurer's letter says "excluded", "pre-existing condition", "wear and tear" or "you reported late", and most people stop there. Israeli law limits each of those reasons and sets duties for the letter itself. This skill reads YOUR letter against YOUR policy wording, finds where the denial is weak, and turns that into an objection, a regulator complaint and a dated plan.

## Instructions

Work through the steps in order. Facts sit in the step that uses them. Never state a deadline you have not computed from the user's dates.

**Lawyer triggers come first.** Before any map or letter, list every trigger that fired, at the top of the answer, with "see a lawyer (עורך דין) now": limitation MAY HAVE PASSED, URGENT or CLOSE; bodily injury or disability; amount above the small-claims ceiling; the letter alleges fraud or deliberate non-disclosure; non-disclosure on a life or fixed-amount policy made over three years earlier (Section 43); the denial rests on an investigation report or a private investigator. For fraud or an investigation report, produce only the reason map and the referral: no signed reply paragraph on those reasons, because what the user writes can be used against them.

### Intake (ask for all of this before analysing)

Ask for, and list back what you received:

1. **The denial or partial-payment letter** (full text or photo). Note the date and every reason it gives.
2. **The policy**: the pages that cover the event, the exclusions chapter, definitions, and the **policy details page** (דף פרטי הביטוח), which lists personal exclusions. For health and life, also the health declaration / questionnaire the user signed, the date the contract was **first made**, and whether the benefit is a fixed amount or a reimbursement of costs. For home: is the damaged item covered under the **building** chapter (מבנה), the **contents** chapter (תכולה), or only under a **mortgage bank's building policy** (ביטוח מבנה של המשכנתא)? Does the schedule include the **water damage extension** (הרחבת נזקי מים)? Did the water come from this home's plumbing or from a neighbour's or the shared building's?
3. **What was claimed**: receipts, medical documents, photos, the insurer's appraiser or doctor report, any opinion the user obtained.
4. **Dates**: the event, and separately the date hidden damage was **discovered** if later; when the insurer was told; when the written claim went in; when the insurer received **its own claim form**, if it required one; when it last asked for documents and when they were supplied; every **continuing-investigation letter** (or a clear "none was sent"); the denial date; when the objection reached the insurer; the start of the **policy term in force on the event date** (not a later renewal).
5. **Amounts**: claimed, paid, deductible, and the amount still in dispute.
6. **Who the insurer is**: an insurance company, or the kupat cholim supplementary plan (shaban). If it is shaban, see the route note in Step 5.
7. Whether the claimant is a senior citizen, and whether bodily injury or disability is involved. For disability: a monthly loss-of-work-capacity benefit, or a lump sum for a disability percentage (different circulars).

If the user cannot find the policy, the insurer must give a copy on request (Insurance Contract Law Section 5; within 14 business days under the claims circular, Section 8(טו)(1)). Request it in writing as the first action and continue with what you have.

**Check before Step 1:** if the event is a car accident, a road-accident injury, or a Bituach Leumi decision, stop and route (see Gotchas). If the claim is against someone else's liability insurer, say this skill does not model it.

### Step 1: Timeline

Build a dated table: event, notice, claim, each document request and reply, each insurer letter, denial. Mark gaps over 30 days.

### Step 2: Denial-reason map

Quote each reason from the letter, find the clause the insurer relies on, read that clause in the user's policy, and classify the reason. Then apply the matching test:

| Reason class | What the law says | What to look for in the policy and file |
|---|---|---|
| **Home water damage: wear, corrosion, "gradual leak"** (check FIRST) | Standard home policy regulations 1986, Reg. 3(a): where the water extension was bought, it must cover damage first discovered in the period, to the home or contents, from water escaping or leaking from the plumbing of the home or of another property in the shared building, including bursting and overflow. It may exclude only the cost of the water and wear, corrosion and rust **of the boilers, pipes and plumbing themselves**. A policy may change the standard wording only in the insured's favour (Reg. 6). **"The damage began before your policy"**: the trigger is first discovery in the period, so the term in force when the leak was first found covers it, even if it began earlier. | Was the extension bought? Is the damaged item the pipe itself (excludable) or the floor, walls, cabinets or contents it soaked (covered)? A "gradual leakage" clause that cuts deeper than Reg. 3(a) is answered by the regulation. Vacant over 60 consecutive days: not covered (Reg. 3(b)). Details: `references/home-water-claims.md`. |
| **Exclusion** | Section 3 of the Insurance Contract Law: a condition or exclusion must appear next to the topic it concerns or be specially highlighted, otherwise the insurer cannot rely on it. An ambiguous clause drafted by the insurer is read against it (Contracts Law s.25(b1)). | Is the exclusion where it should be, and is it worded to cover these facts? Quote its exact words. |
| **Pre-existing condition (health, critical illness, nursing)** | Pre-existing Condition Regulations 2004: a condition counts only if diagnosed before joining, or in a documented diagnostic process in the six months before joining. A **general** exclusion is valid at most one year from the start of the insurance (insured under 65) or half a year (65 or older), per Regulation 2. A **specific** exclusion on the policy details page lasts as long as it says there (Regulation 3). If the user told the insurer about the condition and the insurer did not expressly exclude it on the details page, the general exclusion does not apply (Regulation 4). The Regulations expressly cover contracts with nursing cover (Regulation 9). A general exclusion is not extended or renewed when the contract is replaced by a similar one: for an individual at the same insurer, for a group at the same or another insurer (Regulation 6). | Start date and age at start; event date; is the exclusion general or listed on the details page? Was the condition disclosed? |
| **Pre-existing condition (travel)** | The 2004 Regulations do not apply to travel insurance (Regulation 8). Instead, the consolidated circular requires the insurer to tell the buyer that the first tier excludes a pre-existing condition and to offer an extension; if it did not, the insured may buy the extension retroactively, even after the event. | How was the policy bought, was the question asked and the extension offered? |
| **Non-disclosure at underwriting** | Section 6: only a written question before the contract binds; a sweeping catch-all question does not, unless it was reasonable. Section 7(c): after an insured event, the insurer pays **proportionally** (the agreed premium versus the premium it would have charged), and is fully released only for fraud or if a reasonable insurer would not have insured at all. Section 8: no remedy if the insurer knew or should have known, or if the undisclosed fact did not affect the event, the liability or its extent. **Three-year bar (Section 43):** once three years have passed from the contract, the insurer has **no** Section 7 remedy, except fraud. It covers life insurance and, through Section 54(a), accident, illness and disability cover paying a pre-agreed amount (often nursing, critical illness, loss of work capacity, personal accident); not cover paying by the actual loss (Section 54(b)), and not home. Circular Appendix B s.3(ה), fraud excepted, also bars a non-disclosure denial in four listed cases, including an unanswered question and information not given by the insured personally: full text in `references/domain-checklist.md`. | The questionnaire text, the answer given, who filled it in, whether the fact is linked to this event. **Contract date** and fixed amount or reimbursement: over three years and fixed (or unclear), run the script with `--nondisclosure` and refer to a lawyer. A fraud allegation must be stated expressly (Appendix B s.3(ו)): if it is, lawyer only (see the top). |
| **Late notice** | Section 22: notify immediately. Section 24: late notice cuts the payment only to what the insurer would have paid had notice been on time, and not at all if the delay had justified reasons or did not prevent or burden the investigation. | What concretely did the delay cost the insurer? "You reported late" alone is not a ground. |
| **"Neglected maintenance" / failed to prevent** | s.61 limits this to damage reasonable measures would have prevented or reduced, and the insurer repays prevention costs; see s.21 and s.29 in `references/home-water-claims.md`. | What should have been done, when, and would it have prevented this damage? |
| **Fraud, staged event, investigation report** | Lawyer only. | Map the reason and stop. |
| **Missing document** | Section 23(b): supply documents within a reasonable time after being asked. Circular 8(א)(5): the insurer may not demand what a reasonable claimant cannot obtain. 8(א)(6): additional documents must be requested within 14 business days of the need arising. | When was each document requested, was it obtainable, was the request late? |
| **Limit, deductible, underinsurance** | Home: the standard policy says s.60 (underinsurance) does **not** apply to the building chapter (Chapter A, 3ב). For contents, a proportional cut applies only if the contents sum was at least 15% below the contents value when the contract was made, and never where the insurer or its agent set the sum (Chapter B, 8ב). Other policies: s.60. | Which chapter? Who set the contents sum? Take the sum insured, the values and the deductible from the schedule and the user's documents only; never estimate a value. Recompute. |
| **"Not medically necessary" / medical opinion** | Circular 8(יא): an expert opinion the insurer relies on must be reasoned and given to the claimant with the decision. Appendix B s.3(א): a denial must answer the claimant's own expert opinion and explain why it was rejected. | Does the policy define medical necessity? Was the opinion supplied? Did the user's doctor write a supporting letter? |
| **Appraiser valuation (home)** | Circular 8(י)(2): the insurer's appraiser may not reject a claim or offer a compromise except on the extent of the damage. 8(ח)(1): the claimant may submit an expert opinion of their own. Standard policy 13(a): reinstatement (replacement) value unless waived in the schedule; without actual repair or replacement, indemnity value (13(b)); reinstatement within 12 months for the home and 90 days for contents (13(g)). | Is the appraiser's report attached? Does it reject on coverage (not allowed) or only on amount? Did it deduct depreciation where the schedule gives replacement value? |
| **Another insurer rejected it** | Appendix B s.3(ד): an insurer may not reject only because another insurer rejected. | Flag if the letter leans on that. |

Write the result as a table: reason as quoted, clause, class, test, finding (strong / weak / needs document), answer. The letter demands the facts and documents behind each reason (Appendix B s.3(ב)); do not tell the user who carries the burden of proof, which is a question for a lawyer. For a home water claim, add the evidence plan from `references/home-water-claims.md` (keep the failed pipe, photos, the plumber's written finding on the source, and an arrangement plumber's summary document).

### Step 3: The insurer's own duties (procedural breaches)

Circular 2016-9-9 of the Capital Market, Insurance and Savings Authority (בירור ויישוב תביעות וטיפול בפניות ציבור) governs claim handling for home, health, travel, personal accident, and the death and disability risks of life policies. **Which version applies:** Section 13(ט) of the amended text (13(ח) in the 2016 original) says a claim is examined under the insurer's rules in force on the date it was filed. Each insurer must publish its rules and deadline table, and previous versions with their validity periods (Section 6), so check the insurer's site for the version on the claim date. **Loss-of-work-capacity (disability income) claims** first received after 2.5.2021 are governed by circular 2020-1-22 instead; the general circular was amended not to apply to them.

Check the letter and the timeline against each duty:

- **Reasons with the clause** (8(ה)): the denial must name the policy terms, condition or exclusion, or the legal provision relied on. Appendix B s.3(ב): it must detail the facts considered and refer to the documents relied on, which the user may request.
- **Decision on time** (8(ב)): within 30 days of having all the documents it asked for, the insurer sends a decision **or** a continuing-investigation notice; where it required its own claim form, the 30 days start no earlier than its receipt. Continuing-investigation notices: at least every 90 days (8(ו)(3)). A late decision letter is a breach only if no continuing-investigation notice went out in time: if the user does not know, ask, and leave it out of the letter until confirmed.
- **Limitation paragraph** (8(ז)(1)): payment, partial-payment, denial and first continuing-investigation notices must state the limitation period prominently and that, as a rule, filing with the insurer does not stop it. If the paragraph was missing, Section 8(ז)(3)-(4) treats the insurer as agreeing that the gap until a compliant notice is not counted (first breach only). For loss of work capacity the same rule is circular 2020-1-22 s.23(ג)-(ד). Note it, but never rely on it to plan a later date.
- **Right to object** (8(ח)): the letter must state the right to object, to submit an own expert opinion, to bring it to the insurer's **public-inquiries officer** (הממונה על פניות הציבור), and to go to a court or the Capital Market Commissioner.
- **Payment and interest** (Insurance Contract Law Section 27): pay within 30 days of having the information and documents; amounts not disputed in good faith within 30 days of the written claim, and they can be claimed separately. Section 28: **linkage differentials from the event date** (or from a later date the benefits were valued at), plus linked interest from the end of 30 days after the claim; benefits in or linked to foreign currency follow s.28(d). Home building chapter (Chapter A): linked to the construction-inputs index, not the CPI (standard policy clause 12(a)). Section 28A: special interest up to twenty times the linked interest on undisputed amounts paid late, computed on the benefits plus their linkage; a court must award it in personal insurances (life, personal accident, illness and hospitalisation, home and contents), and in **nursing** insurance at least ten times the linked interest unless it records special reasons.

List every breach found with the section. Breaches strengthen the objection; they rarely decide coverage on their own, so do not oversell them.

### Step 4: Limitation (compute it, do not guess)

Insurance Contract Law Section 31 has two texts, chosen by the start of the **policy term in force on the event date** (a renewal after the event does not count; a start date after the event is an input error, except a home leak first discovered in that term):

| Term in force on the event date began | Period |
|---|---|
| Before 25.11.2020 | 3 years after the insured event |
| From 25.11.2020 | 3 years; **5 years** for life insurance (death), illness and hospitalisation insurance, and nursing insurance |

"Life insurance" here means a **death** benefit (s.31). A disability or accident rider inside a life policy is not: for disability caused by illness or accident, the period is 3 years from the day the policy terms gave a right to claim.

**As a rule, sending the claim, an objection or a complaint does not stop the clock; filing in court does** (circular 8(ז)(1); Section 31A for policies made or renewed from 25.11.2020; Prescription Law s.15). Exceptions exist, and only a lawyer should apply them: facts hidden from the claimant for reasons outside their control start the clock on discovery (Prescription Law s.8); a written acknowledgement or a part-payment restarts it (s.9); time as a minor or while unable to manage one's affairs with no guardian is not counted (s.10, s.11); a missing limitation paragraph in an insurer letter (circular 8(ז)(3)-(4)).

**War freeze (Prescription Law s.15A):** for a claim whose period had not ended on 25.1.2024, the days from 7.10.2023 to 6.4.2024 are not counted. A period that ended between 7.10.2023 and 24.1.2024 is revived, but a court may refuse for special reasons. For an event between 25.1.2024 and 6.4.2024, plan on the date without the freeze.

Arithmetic by hand: limitation date = base date plus 3 (or 5) years, same day and month (29 February becomes 28 February); if the period overlaps 7.10.2023 to 6.4.2024, add the overlapping days (all 183 when it spans the whole window), and tell the user to file at least one day before that date (another counting gives one day less). Warning points: minus 12 months and minus 3 months. Days left = limitation date minus today. If the date falls on a Saturday, do not plan on Interpretation Law s.10(c) carrying it forward. Travel: the medical-expenses part may count as illness insurance; plan on 3 years. If the term date is unknown, use 3 years. If the user gives a later discovery date, show both dates and plan on the earlier. Three-year bar (s.43): contract date plus 3 years, same day and month.

Run the helper when code execution is available:

```bash
python3 scripts/claim_deadlines.py --policy-type home --event-date 2026-03-02 \
  --policy-start-date 2026-01-01 --claim-date 2026-03-10 --docs-complete-date 2026-04-20 \
  --denial-date 2026-06-01 --objection-sent-date 2026-12-10 --disputed-amount 12200 --today 2026-12-08
```

Policy types: `home`, `health`, `critical_illness`, `nursing`, `travel`, `life` (death only), `disability` (loss of work capacity, monthly benefit, circular 2020-1-22 only), `personal_accident` (including lump-sum disability from an accident or illness rider). Other inputs are listed by `--help` (further dates, `--nondisclosure` with `--contract-date` and `--benefit-basis fixed|indemnity`, `--committee-decision-notice-date`, the lawyer-trigger flags); `--input case.json` takes the same keys. `--self-test` must print `self-test OK`.

**Check:** if the status is CLOSE (under 12 months), URGENT (under 3 months) or MAY HAVE PASSED, say so first, above everything else, with a lawyer referral now. Never tell the user the claim is lost: "may have passed" comes with the exceptions above.

### Step 5: Choose the route

1. **Written objection to the insurer**, addressed to the claims department with a copy to its public-inquiries officer. The insurer must answer a written inquiry within 30 days of **receiving** it (circular 8(יד)); for a senior citizen (67 or over) 21 days, under the amendment in circular 2022-9-2, in force six months after its 2.1.2022 publication. The circular sets no transition rule for inquiries, so this skill's cautious reading applies 21 days only to claims filed from 2.7.2022, and 30 days when the claim date is unknown.
2. **Complaint to the Capital Market Authority** public-inquiries unit if the answer is negative, late or evasive. The online form needs no registration: https://pe.cma.gov.il/sp/sp. The insurer must answer the CMA within 30 days. If still unsatisfied, the user must **apply to the unit again**, otherwise handling ends. Sending the CMA only a copy of the letter to the insurer does not open a complaint. CMA decisions do not bind the user, who may still go to court, and the CMA generally does not handle a matter already in court. Status line *3002.
3. **Small claims court** if the disputed amount is up to 39,900 ₪ (ceiling as of 1.1.2026, Courts Law section 60, index-linked: check the current figure on the filing day). An individual files; an insurance company can be sued. Close to the ceiling, linkage and interest grow the amount: ask a lawyer how to frame it. Hand off the filing itself to `israeli-small-claims-court`.
4. **A lawyer** whenever a trigger at the top fired.

**Shaban route:** a kupat cholim supplementary plan is not an insurance-company policy. Complaints go to the Ministry of Health complaints commissioner under the National Health Insurance Law (online form, free), and disputes to the regional labour court. Private policies sold by insurance companies, including group policies offered through a kupa, follow the CMA route.

**Loss-of-work-capacity route:** claims first received after 2.5.2021 follow circular 2020-1-22: a decision within 20 business days of the insurer's notice that the documents arrived (s.8(ח)), copies of the policy within 3 business days and of signed documents within 7 (s.28). A medical denial can be appealed to a medical committee within 90 business days of the decision (s.10); the claimant may appoint a doctor of their own to it, and the insurer pays at least the lower of the committee-doctor fee ceiling and that doctor's actual cost (s.2, s.10(ג), s.10(ח)). The committee's decision can be appealed to the medical appeals committee within 90 business days of the insurer's notice of it (s.11): give that date to the script. These appeals do not stop limitation, and court stays open at any stage (s.24(ג)). Flag a lawyer.

### Step 6: Output (in this order)

1. **Deadline sheet** first if limitation is CLOSE or worse; otherwise after the map.
2. **Denial-reason map** (table from Step 2) plus the list of procedural breaches (Step 3).
3. **Objection letter draft**, in Hebrew unless the user asks otherwise, from `references/letter-templates.md`: each denial reason answered with the policy clause and the section; confirmed breaches; a concrete demand; a request for the reports relied on; a reply date matching 8(יד). Mark it as a draft the user reviews and signs.
4. **CMA complaint draft**, short, ready to paste into the online form fields (what happened, what the insurer decided, why it is wrong, what is requested).
5. **Deadline sheet** (if not first).
6. **Small-claims readiness note**: amount versus ceiling, documents ready and missing, and whether a lawyer is advised instead.

## Examples

### Example 1: Home water damage, partial payment

Inputs: building and contents policy with the water extension, term in force from 1.1.2026. A pipe joint behind the kitchen cabinets leaked; damage found and reported 2.3.2026. Claim filed 10.3.2026, documents complete 20.4.2026, letter dated 1.6.2026, objection to be sent 10.12.2026, disputed 12,200 ₪. The letter refuses the parquet and the kitchen cabinets under a "gradual leakage and wear" clause, cuts the sofa to the appraiser's value, and says the user reported late. The user does not know whether a continuing-investigation letter was sent.

Map: parquet and fitted cabinets are fixed parts of the home, so the **building** chapter, not contents. Reg. 3(a) lets the policy exclude wear and corrosion of the pipe itself, not the floor and cabinets the water reached; a clause cutting deeper is answered by the regulation. The appraiser may argue only the extent of damage (8(י)(2)); the user commissions an own estimate (8(ח)(1)). Same-day notice is not late (Section 24).

```
python3 scripts/claim_deadlines.py --policy-type home --event-date 2026-03-02 --policy-start-date 2026-01-01 \
  --claim-date 2026-03-10 --docs-complete-date 2026-04-20 --denial-date 2026-06-01 \
  --objection-sent-date 2026-12-10 --disputed-amount 12200 --today 2026-12-08
- Limitation date: 2029-03-02  (815 days left)  STATUS: OK
- Linkage differentials on the benefits run from: 2026-03-02
- Linked interest starts running: 2026-04-09
- Written answer to your objection: 2027-01-09  [30 days from the insurer's receipt]
- Decision letter or continuing-investigation notice: 2026-05-20  <- the letter is dated 12 days after
  this date. It is a breach ONLY if no continuing-investigation notice was sent by 2026-05-20.
- Disputed amount 12,200 ILS fits the ceiling of 39,900 ILS (as of 2026-01-01).
```

Arithmetic: 2.3.2026 + 3 years = 2.3.2029; 10.3 + 30 days = 9.4; 20.4 + 30 days = 20.5, and 1.6 is 12 days later; 10.12 + 30 days = 9.1.2027 (count from receipt). The lateness stays out of the letter until the user confirms no progress letter. Route: objection with the own estimate, then CMA complaint, then small claims.

### Example 2: Private surgery policy, "pre-existing condition"

Inputs: policy from 1.9.2025, insured aged 52; knee surgery 15.10.2026; claim 20.10.2026; documents complete 2.11.2026; denial 30.11.2026, citing an orthopaedic diagnosis in June 2025; copy of the policy requested 8.12.2026. The details page lists no personal exclusion.

Map: a condition diagnosed before joining can be pre-existing (Regulation 1: diagnosed before joining, or in a documented diagnostic process in the six months before). But the exclusion is general, and for an insured under 65 a general exclusion lapses one year after the start, on 1.9.2026, before the surgery (Regulation 2); nothing is listed on the details page (Regulation 3). Finding: strong. Illness insurance from 25.11.2020: 5 years.

```
--policy-type health --event-date 2026-10-15 --policy-start-date 2025-09-01 --claim-date 2026-10-20
--docs-complete-date 2026-11-02 --denial-date 2026-11-30 --copy-request-date 2026-12-08 --today 2026-12-08
- Limitation date: 2031-10-15  (1772 days left)  STATUS: OK
- Decision letter or continuing-investigation notice: 2026-12-02  <- decision letter was on time
- Copy of the policy: 2026-12-28  [14 business days; holidays not removed]
```

### Edge cases (real runs, today 2026-12-08)

```
home, event 2023-09-01, term from 2023-01-01: 2026-09-01 + 183 frozen days = 2027-03-03, URGENT
health, event 2022-03-01, term in force from 2020-02-01 (old text, 3 years):
  2025-03-01 + 183 = 2025-08-31, MAY HAVE PASSED + exceptions + lawyer
home, event 2024-02-29, term 2023-06-01, 52,000 ILS: 2027-02-28 URGENT, above ceiling, lawyer first
travel, claim 2025-09-01, senior, objection received 2026-12-01: answer due 2026-12-22
health, event 2022-03-01, start 2024-02-01: input error (start after event), exit 2
```

Lead the first three with a lawyer referral.

## Bundled Resources

### Scripts
- `scripts/claim_deadlines.py`: deadline sheet (lawyer triggers first, limitation regime and date with the war freeze, warning points, insurer deadlines, conditional lateness, small-claims fit). Python 3 standard library, no network, deterministic with `--today`.

### References
- `references/letter-templates.md`: objection letter and CMA complaint skeletons in Hebrew, with the paragraphs keyed to the reason classes.
- `references/home-water-claims.md`: the standard home policy floor, evidence plan, arrangement plumber rules, neighbour leaks, "neglected maintenance", depreciation and reinstatement.
- `references/domain-checklist.md`: coverage contract for this skill and known traps.

## Gotchas

- **Agents say the claim "paused" limitation, or that it has "passed".** As a rule a claim to the insurer does not stop it, but the Prescription Law exceptions and the war freeze can move the date; never call a claim lost. Agents also default to 3 years everywhere, miss the 5-year period from 25.11.2020, and take the latest renewal instead of the term in force on the event date.
- **Agents accept "wear and tear" for a home leak.** The standard policy allows excluding wear of the pipe itself, not the floor and cabinets it soaked, which are building, not contents.
- **Agents treat non-disclosure as all-or-nothing.** Outside fraud or a reasonable-insurer-would-refuse case the payment is reduced proportionally (Section 7(c)), and Section 8 removes the remedy entirely in several cases. Three years after the contract, life cover and fixed-amount accident, illness and disability cover leave no remedy at all except fraud (Sections 43, 54(a)).
- **Agents accept "pre-existing" without checking the dates.** A general exclusion expires by age at the start; only one listed on the details page can run longer.
- **Agents send shaban disputes to the CMA, or car claims here.** Shaban goes to the Ministry of Health commissioner; car claims to `israeli-car-accident-claim`.

## Reference Links

| Source | URL | What to Check |
|---|---|---|
| Insurance Contract Law (Wikisource) | https://he.wikisource.org/wiki/חוק_חוזה_הביטוח | Sections 3-8, 22-28A, 31, 31A, 43, 54, 60, 68 and the 25.11.2020 split |
| CMA claims circular 2016-9-9 | https://www.gov.il/BlobFolder/dynamiccollectorresultitem/regulation-1101/he/regulation_h_2016-9-9.pdf | Section 8, Appendix B, Section 13 |
| CMA loss-of-work-capacity circular 2020-1-22 | https://www.gov.il/BlobFolder/dynamiccollectorresultitem/2016-9-9ho/he/2016-9-9.pdf | s.10, s.11, s.23, s.24, start date |
| Standard home policy regulations 1986 | https://he.wikisource.org/wiki/תקנות_הפיקוח_על_עסקי_ביטוח_(תנאי_חוזה_לביטוח_דירות_ותכולתן) | Reg. 3, 3ב / 8ב, clauses 12-13 |
| Prescription Law | https://he.wikisource.org/wiki/חוק_ההתיישנות | s.8, 9, 10, 11, 15, 15A war freeze |
| CMA amendment circular 2022-9-2 | https://www.gov.il/BlobFolder/dynamiccollectorresultitem/notice-2022-9-2/he/claim-solution-2022-9-2-pdf.pdf | Senior 21 days, claim-form start, Appendix B 3(ה) |
| Pre-existing Condition Regulations 2004 | https://he.wikisource.org/wiki/תקנות_הפיקוח_על_עסקי_ביטוח_(תנאים_בחוזי_ביטוח)_(הוראות_לענין_מצב_רפואי_קודם) | Regs 1-4, 6, 9 |
| CMA public inquiries | https://www.gov.il/he/pages/consumer-info-public-inquiries | How to file, 30-day insurer reply, re-apply rule |
| Small claims (Judicial Authority) | https://www.gov.il/he/service/filing_a_small_claim | Current ceiling and who may file |
| MoH complaints commissioner (shaban) | https://www.gov.il/he/service/national-health-insurance-law-complaint-submission | Shaban complaints route |

## Troubleshooting

No policy, no clause cited, unclear dates, insurer rules that differ from the circular: see the Troubleshooting section of `references/domain-checklist.md`.
