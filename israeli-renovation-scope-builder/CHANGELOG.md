# Changelog

## 1.1.2 (2026-12-24)

- **Ending the contract.** Covers cancellation for breach without a contract clause (סעיפים 7 and 8 of חוק החוזים (תרופות)), including the limit, for a breach that is not fundamental, where cancelling would be unjust, and says that suspending work without a clause depends on whether payment was due first or at the same time (סעיף 43 of חוק החוזים (חלק כללי)).
- **Indemnity.** Without an indemnity clause, a homeowner sued by a neighbour has to prove a separate claim against the tradesperson.
- **Cash.** Gives the breakpoint: ten percent of the price above 6,000 and below 60,000 ש"ח, and 6,000 from 60,000 up, on the price including VAT.
- **Risk before handover.** Applies while the property is in the contractor's hands (סעיף 6(ב)).
- **Payment dates.** An ordinary עמותה is not treated as a business payer. State bodies and local authorities have longer dates for building work (סעיפים 3(ב), 3(ו)). For budgeted and statutory bodies, ask which date applies (סעיפים 3(ה), 10(א)).
- **Limitation.** An acknowledgment restarts the period when made in writing or before a court, unless it came with a limitation plea; partial performance counts as one.
- **Registrar complaint.** Described as a separate route; ask the Registrar how a pending claim affects it.
- **ממ"ד.** The permit exemption is described as a temporary order whose printed three years have ended, so its status must be confirmed in writing. Applications filed during that period stay covered.
- **Canopies.** The 45-day notice applies to a גגון or סוכך only above 20 sq m (תקנה 11(ד)).
- **Invoices.** The duty to issue a חשבונית עסקה is cited to סעיף 45 of the VAT Law.
- **Contractor thresholds.** The 2026 amounts are cited to the notice in ק"ת 12400.
- **Wording.** The skill helps you write your own document, and its outputs are headed as drafts.
- **Safety.** Follows the regulations in force from 16 October 2026: who is the מבצע בניה, the online notice, and when no מנהל עבודה has to be appointed.
- **Payment schedule script.** New `--pre-work` option adds up every payment due before work starts, and the script always prints a front-loading check.

## 1.1.0 (2026-08-27)

Three corrections and four coverage additions.

- **Cash payments are not a flat 6,000 ש"ח cap.** סעיף 2 of חוק לצמצום השימוש במזומן triggers on the TRANSACTION PRICE exceeding the Schedule amount, not on the size of the payment, and the definition of "תשלום במזומן" in סעיף 1 carves out only the LOWER of ten percent of the price and the Schedule amount. סעיף 2(ג) binds the paying homeowner too.
- **Dispute forum.** The table separates disputes under the תקנון (the supervisor, סעיף 72(א)) from a neighbour's damage claim (court, and small claims within the ceiling).
- **Standard forms.** Covers חוק החוזים האחידים for both sides: the סעיף 4 presumptions and the terms void under סעיף 5.
- Added: ערבות ביצוע / ערבות בדק as an alternative to a cash retention, with the point that its term must outlast the longest per-trade warranty; naming the מבצע בניה and who appoints the מנהל עבודה; a complaint route to רשם הקבלנים; and the פרק א general preconditions that make every exemption conditional, so "exempt" is never answered without the rider.

### Sources

- Small claims ceiling: the statute enacts 30,000 ש"ח index-linked, and 39,900 comes from the annual notice of the Director of Courts (מנהל בתי המשפט) under סעיף 2(ג) of צו בתי המשפט (שינוי סכום התביעה בתביעות קטנות), התשס"ח-2008, published in י"פ התשפ"ו עמ' 3641.
- Construction-waste container: who bears the fine for placing a `מכולה` on a public road without a permit is a matter of the local `חוק עזר` and varies between authorities.

## 1.0.0 (2026-08-11)

Initial release.

- Scope-of-work builder (כתב כמויות פשוט) with a six-column line format and a mandatory Excluded column, plus a trade checklist so a scope cannot silently omit a trade.
- Milestone payment schedule tied to verified completion rather than to dates, with a retention anchored in the deduct-and-self-cure remedy of סעיף 4 to make it collectable.
- The correct legal frame: a renovation is a חוזה קבלנות, a dispositive statute carrying NO warranty schedule of its own. The בדק periods that dominate Hebrew search results come from חוק המכר (דירות) and govern a new apartment from a developer, not a renovation.
- Permit gate built on סעיף 145(א)(2), which requires a permit for "וכל תיקון בו", with all five statutory conditions of the שינוי פנימי carve-out enumerated separately so a job can be tested against each.
- Exempt-work conditions: סורגים (ת"י 1635 plus an escape-opening bar, notice to the licensing authority AND the fire authority), מצללה (50 sq m or a quarter of the free area, whichever is larger, and a 40 percent gap definition that disqualifies a solid roof), מזגן (60,000 BTU, and no notice duty).
- Both limbs of the קבלן רשום rule: the indexed monetary threshold with its as-of date and the 1 January indexation mechanism, and the separate limb making any work touching the שלד require a registered contractor at any value.
- Two distinct noise cut-offs, 20:00 for renovation work under תקנה 4 and 19:00 for machinery under תקנה 5, both binding whoever permits the work, so the homeowner is exposed and not only the tradesperson.
- Electrical licensing grades, and the rule that a בודק of סוג 1 or 2 may not inspect work he both designed and executed, so the certificate is a contract term and is not presented as a statutory duty.
- Payment-regime branch on who is paying: חוק מוסר תשלומים לספקים does not reach a private homeowner, but does reach a business payer.
- Drafted from both sides, with the tradesperson's legitimate protections (mobilisation, price escalation, access relief, the סעיף 5 lien) written in rather than omitted.
- Optional `scripts/payment_schedule.py`, pure local arithmetic with no default split, that checks the schedule closes at one hundred percent and that the retention survives handover. Every check it performs is also stated inline for agents that cannot run scripts.
- Correction carried in the skill because renovation guides assert the opposite: there is no 14-day consumer right to cancel a renovation engagement.
- Counterparty identification (ת.ז. / ח.פ.), a personal guarantee where the contractor is a company, and checking that a פנקס הקבלנים registration is current rather than merely present.
- The cash-payment cap under חוק לצמצום השימוש במזומן, which binds the paying homeowner and not only the tradesperson, and the post-dated-cheque trap that otherwise defeats the retention.
- A named milestone verifier, a termination clause, a suspension-for-non-payment clause, and an indemnity distinct from insurance.
- A chronological pre-payment sequence naming the four irreversible moments, including first-fix photography and the flood test that must be witnessed before tiling rather than requested at handover.
- Dispute routing: owner-versus-owner disputes in a בית משותף about rights or duties under the תקנון or the sections סעיף 72(א) lists go to the מפקח על רישום המקרקעין. Small claims is individual-only and capped.
- The two distinct common-property majorities kept apart: unanimity for הצמדה under סעיף 62(א), three quarters and two thirds for הרחבה building under סעיף 71ב.
- Gas added to the trade checklist as licensed work under חוק הגז.
