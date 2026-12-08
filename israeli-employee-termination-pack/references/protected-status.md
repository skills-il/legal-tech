# Protected statuses, prohibited reasons, and events after notice

Detail behind Step 2 and Step 4 of SKILL.md. Every row is a reason to STOP and hand the matter to a labor lawyer. Nothing here tells an employer how to get around a protection; it tells them when they may not act yet, and which body decides.

## 1. Statuses that stop the process

Ask about every row at intake (Step 1) and again on the day the decision letter is handed over (Step 4).

| Status | Window | Who can permit, or what to do | Calculator flag |
|---|---|---|---|
| Pregnancy, 6 months or more of tenure | Whole pregnancy. Applies even if the employer did not know | Permit from the Employment of Women Law commissioner at the Labor Ministry; never if the reason is the pregnancy | `pregnant` |
| Pregnancy, under 6 months | Dismissal because of the pregnancy is forbidden in any case | Lawyer before any step | `pregnant` |
| Notice of intended adoption, a surrogacy arrangement, or a coming foster placement | From the day the employee told the employer until the child arrives, the pregnancy rules apply (adoption and foster care: or nine months from the official notice, whichever comes first) | Permit, as for pregnancy | `adoption_surrogacy_foster_pending` |
| Birth and parenting leave; absence under s.7(c)(2) or (c2) | The leave itself | Absolute ban. No dismissal and no notice dated to take effect inside it. No permit exists | `maternity_leave` |
| 60 days after birth and parenting leave | 60 days from the end of the leave | A permit exists ONLY if the business stopped operating, or the employer was declared bankrupt or put into liquidation, AND the dismissal is unrelated to the birth. A running business waits out the 60 days | `within_60_days_after_maternity` |
| Temporary order (31.3.2026 to 31.3.2027): unpaid leave inside that 60-day window | Unpaid leave of the length the order sets is not counted toward the 60 days | Recount the window with a labor lawyer | (same flag) |
| Absence under s.7(c)(1c), (d)(1) or (d1), for example unpaid leave taken straight after birth leave | The absence and 60 days after it | Permit required; never if the dismissal is related to it | `post_birth_absence_or_unpaid_leave` |
| Fertility or IVF treatment, toward at most two births while employed by this employer (two more births with the current spouse if the earlier children are from a previous spouse); protection within two years of the start of the absence | Absent for treatment: the absence and 150 days after. Not absent: during treatment and 150 days from its start, if the employee told the employer within 3 work days of the notice and brings a doctor's note within 14 days (6 months of tenure required) | Permit required | `fertility_treatment` |
| Stay in a shelter for battered women | The absence and 150 days after it | Permit required | `battered_women_shelter` |
| Absence after a miscarriage (s.7(a)) | The absence | No dismissal, and no notice dated to take effect inside it | `miscarriage_absence` |
| On reserve duty | During service | Permit from the employment committee at the Defence Ministry (ועדת התעסוקה) | `on_reserve_duty` |
| After reserve duty of more than two consecutive days | 30 days after service | Defence Ministry employment committee | `within_30_days_after_reserve_duty` |
| At least 60 reserve days in a calendar year, at least 7 of them consecutive | 60 days after service | Days 1 to 30: Defence Ministry employment committee. Days 31 to 60: the supervision committee at the Labor Ministry (ועדת הפיקוח) | `within_60_days_after_long_reserve_duty` |
| Spouse or co-parent on reserve duty, child under 14 (or a special-needs student) | Temporary order in force from 29.4.2026 until 30 days after the declared special situation on the home front ends: the spouse's service and 14 days after, when the service is emergency service or at least 21 consecutive days | Employment committee permit. The employee must notify in writing within 3 work days of being told of the intent to dismiss | `spouse_on_reserve_duty` |
| Absent sick within the accrued sick-pay entitlement | The absence | Barred (Sick Pay Law s.4A) unless notice was given BEFORE the absence began, or the workplace closed or the employer is bankrupt | `on_paid_sick_leave` |

Dismissing a protected employee without the permit is void, and in several cases also a criminal offence. No permit route exists for birth leave, a miscarriage absence, the sick-leave ban or a prohibited reason, so the calculator's `permit_obtained` never lifts those flags.

## 2. Screen the stated reason before writing anything

Read the employer's reason (intake item 7) before drafting the invitation. STOP if the reason, or the timing, touches any of these:

1. **A prohibited ground** under the Equal Employment Opportunities Law (s.2): sex, sexual orientation, personal status, pregnancy, fertility or IVF treatment, being a parent, age, race, religion, nationality, country of origin, place of residence, views, party, or reserve duty of the employee, their spouse or the other parent of their child. Dismissal is listed among the acts the law covers. Where the employee shows there was no reason in their own conduct for the dismissal, the burden moves to the employer.
2. **Retaliation**: the employee recently complained about the employer or a colleague (Protection of Employees (Exposure of Offences) Law s.2), complained or sued over sexual harassment (the Prevention of Sexual Harassment Law treats harm that stems from such a complaint as prohibited), or complained under the Equal Employment Opportunities Law.
3. **An emergency absence**: the employee was absent, or did not work, because of an instruction given during an attack, or stayed home to watch a child while education institutions were closed (Protection of Employees in Times of Emergency Law s.2).

If any item applies: do not write that reason into the invitation, and do not rephrase it into a neutral-sounding one. Tell the employer that this reason cannot carry a dismissal, and that a labor lawyer must review before any step. The calculator flag is `prohibited_ground_in_reason`.

## 3. Re-check on the day the decision letter is handed over

Ask every row of section 1 again, by message, on the day of delivery. A status that appeared since the hearing (a pregnancy disclosed at the hearing, a reserve call-up, a sick absence) sends the process back to Step 2.

## 4. Events after notice was given

| Event | Effect | What to do |
|---|---|---|
| Pregnancy disclosed after notice | The protection does not depend on the employer knowing | Stop, lawyer, permit question |
| Fertility treatment disclosed within 3 work days of the notice (doctor's note within 14 days) | Protection applies | Stop, lawyer, permit |
| Spouse on qualifying reserve duty, employee notifies in writing within 3 work days | Protection applies, and the spouse's service period is not counted in the notice | Stop, lawyer, committee permit |
| Employee called up for reserve duty during the notice | The notice count stops when the service starts and resumes 30 days after it ends (service longer than two days) | Enter `reserve_duty_during_notice`; the calculator moves the end date |
| Birth leave, a s.9(c) absence, or a shelter stay that falls inside the notice | These periods are not counted in the notice | Enter them as `other_notice_pauses` after a lawyer confirms the dates |
| Sick absence that began after notice was given | The sick-leave ban does not apply when notice preceded the absence; employment ends at the end of the notice | Keep the end date; pay sick pay as usual |

**Not settled here (ask a labor lawyer):** whether days 31 to 60 after long reserve service also stop a notice that was already running, and how a s.9 period that starts during the notice interacts with pay in lieu.

## Calculator output for a pregnant employee

`scripts/examples/edge_protected_pregnancy.json`, exit code 3:

```
STOP: protected status or prohibited ground. No hearing invitation, no dismissal letter and no final-pay run until a labor lawyer has checked it and any permit is in hand.
  - Pregnancy (Employment of Women Law s.9(a)): with 6 months tenure, permit from the Labor Ministry (Employment of Women Law commissioner); never if the reason is the pregnancy. Applies even if the employer did not know.
```
