---
name: israeli-employee-termination-pack
description: "Prepares documents for the employer to review, does not replace a labor lawyer. Walks a small Israeli employer through dismissing one employee in legal order, a protected-status stop check first (pregnancy, fertility treatment, birth leave, reserve duty, sick leave), then hearing invitation, minutes and decision letter, then final pay with a calculator for notice, severance, Section 14 top-up gap, vacation and havraa, plus the fund release letter, Form 161 data and deadlines. Use when an employer or bookkeeper says 'I want to fire an employee', 'how do I run a shimua' or 'does Section 14 cover severance'. Wrong order and unpaid top-ups drive claims. Do NOT use for an employee's own rights or hearing (israeli-workplace-rights-navigator), drafting (israeli-employment-contracts) or reviewing a contract, a resignation, hiring, net pay (israeli-payroll-calculator), tax on severance, or several dismissals, closures or unionised workplaces."
license: MIT
compatibility: "Runs on any agent. The calculator needs Python 3 (a terminal agent, or a chat app with code execution such as Claude.ai, Claude Desktop or ChatGPT). No network access is needed. Without code execution, follow the arithmetic written out in Step 5 and Step 6."
---

# Israeli Employee Termination Pack

## Legal notice

This is a free information tool operated by an AI model. It explains the law and the procedure and helps you organise your own documents. All of its outputs are produced automatically by an AI model, with no involvement, review, or approval by an advocate. The output is not legal advice and not a legal opinion, but a general explanation and a template only: it does not read the full file of your matter, does not check current case law, and does not examine your specific circumstances. An AI model may err, omit data, or present a wrong conclusion.

Any text this tool drafts is an automatic draft for your personal preparation only. It is not a document prepared by an advocate and must not be relied on as evidence. This tool is not a substitute for advice that takes account of the particular circumstances and needs of each person. Before starting proceedings, signing a document, or filing with an authority or a court, consult an advocate. All use of its output is the user's sole responsibility.

## Problem

A small employer letting someone go usually knows a hearing, notice and severance exist, but not the order they must happen in, nor the arithmetic on their own data. The costliest mistakes are firing someone legally protected (pregnancy, reserve duty) and assuming pension deposits "cover severance" when Section 14 covered only part of the wage or started late. This skill runs the rules in sequence, stops at the protected-status check, and computes the gap on the employer's own numbers before any letter is sent.

## Instructions

Work through the steps in order. Do not draft a dismissal letter before Step 2 and Step 3 are complete: the order is itself part of the law.

### Step 1: Intake

Ask for these facts, in one message, and do not guess any of them:

1. Start date, job title, pay basis (monthly, or hourly / daily), and confirmation that the employer is ending the employment. A resignation is out of scope (the calculator exits with code 4).
2. Wage, by component: basic salary, each fixed allowance, expense reimbursements and overtime. For hourly pay: the hourly rate, the average monthly hours over the whole employment, and the total pay in the 3 consecutive fullest months of the last 12 (for vacation).
3. Employment scope, with the dates of any change to it, and every unpaid-leave period with its dates.
4. Pension, per period from the fund statement: whether the employee had an active pension fund before joining (it moves the date deposits were due); when deposits started; the benefits (tagmulim) rate; the severance rate, and how much of it Section 14 covers (contract clause or general approval, from which date); any top-up deposited without a written Section 14 notice, and its balance; and whether deposits were on the full wage.
5. Unused vacation balance in days, as shown on the last payslip, the date that balance is stated as of, and whether the workplace counts vacation in 5-day weeks, 6-day weeks, or calendar days.
6. Havraa (convalescence pay): up to which date it was paid, any unpaid year in the last 7, and the day rate paid for 1.7.2025 to 30.6.2026 (418 or 451.5).
7. The reason for dismissal, in the employer's own words, with dates of specific incidents.
8. Protected status: every row of the Step 2 table, asked one by one.
9. Recent events: a complaint or claim by the employee (wages, harassment, discrimination, a report of wrongdoing), and any absence because of a Home Front instruction or to watch a child while schools were closed.
10. Whether a collective agreement, an industry extension order or the contract gives more than the statutory minimum, and whether more than one employee is being let go at once.

**Check before continuing:** if item 10 shows a collective agreement, a workers' committee, or several dismissals at once, stop. Those cases have their own consultation duties and are out of scope; say so and route to a labor lawyer.

### Step 2: Protected-status stop check and reason screen

This step comes first because a dismissal of a protected employee without a permit is void, and in several cases a criminal offence, no matter how good the hearing was. Detail and calculator flags: `references/protected-status.md`.

| Status | Rule | What the employer needs |
|---|---|---|
| Pregnancy, at least 6 months tenure | No dismissal without a permit from the Employment of Women Law commissioner (הממונה על חוק עבודת נשים); never if the reason is the pregnancy. Applies even if the employer did not know | Permit request to the commissioner |
| Pregnancy, under 6 months | Dismissal because of the pregnancy is still forbidden | Lawyer before acting |
| Notice of adoption, surrogacy or a foster placement | Treated like pregnancy until the child arrives | Permit request |
| Birth and parenting leave | Absolute ban; no notice dated to take effect inside it | Wait |
| 60 days after birth leave | A permit exists only if the business stopped operating or the employer is bankrupt or in liquidation, and the dismissal is unrelated to the birth | A running business waits out the 60 days |
| Unpaid leave or other absence straight after birth leave, and 60 days after it | Permit required, never if related to the birth | Permit request |
| Fertility treatment | The absence for treatment and 150 days after it, or, without absence, if the employee reports the treatment within 3 work days of the notice | Permit request |
| Shelter for battered women | The absence and 150 days after it | Permit request |
| Absence after a miscarriage | No dismissal and no notice dated inside the absence | Wait |
| On reserve duty | No dismissal during service | Employment committee at the Defence Ministry (ועדת התעסוקה) |
| After reserve duty of more than two consecutive days | 30 days after the service | Defence Ministry employment committee |
| 60 or more reserve days in a calendar year, at least 7 in a row | 60 days after the service | Days 1 to 30 the Defence Ministry committee, days 31 to 60 the supervision committee at the Labor Ministry |
| Spouse or co-parent on reserve duty (temporary order from 29.4.2026 until 30 days after the home-front special situation ends) | Parent of a child under 14: the spouse's service (emergency, or 21 consecutive days or more) and 14 days after, if the employee notifies in writing within 3 work days of hearing of the intended dismissal | Employment committee permit |
| Absent sick within the accrued sick-pay entitlement | No dismissal (Sick Pay Law, section 4A) unless notice was given before the absence | Wait until the entitlement ends |

**Reason screen.** Before writing the invitation, read the stated reason. If it rests on, or follows closely after, a ground the Equal Employment Opportunities Law prohibits (among them pregnancy, fertility treatment, parenthood, age, sex, religion, origin, views, or reserve duty of the employee or their spouse), a complaint the employee made, or an absence during an emergency, stop. Do not write that reason into any letter and do not rephrase it into a neutral one; tell the employer a labor lawyer must review first.

**Reasons already given with dates?** Then in the same reply ask the Step 2 questions and draft the hearing invitation (Template 1) from those incidents, headed "draft: do not hand over until you confirm no row and no screened reason applies". If a row is confirmed later, withdraw the draft. A reason the screen catches gets no draft.

**If any row or the screen applies: STOP.** Do not produce a hearing invitation, a dismissal letter, or a final-pay run. Tell the employer which row applies, that the next step is a permit request (or waiting out the period), and that a labor lawyer should prepare it. The calculator refuses to run (exit code 3) on a protected flag; `"permit_obtained": true` lifts only rows with a permit route.

**Check before continuing:** the employer confirmed in writing (a message is enough) that no row applies and that the reason is the one written in item 7.

### Step 3: Hearing (shimua)

No statute sets out the hearing, but the labor courts require it of every employer, including a small private one. Its purpose is to let the employee answer before the decision is made.

1. **Invitation, in writing**, using `references/document-templates.md` Template 1. It must state the specific reasons with dates and incidents (not "performance issues"), list the documents the decision would rely on and offer copies, give the date, time and place, and say the employee may bring a representative of their choice (a lawyer, a workers' committee representative, or a family member).
2. **Adequate time to prepare.** The law sets no minimum, but regional labor courts have held that 24 hours, or even 2 work days, is not enough. Propose at least several work days, and agree to a reasonable postponement if asked.
3. **The meeting.** Listen to everything the employee says "בנפש חפצה ובלב פתוח" (with a genuinely open mind). Do not appoint a replacement before the hearing and do not announce the dismissal during it or immediately after: courts read that as proof the decision was made in advance. If the employee discloses a pregnancy, treatment, or call-up at the hearing, go back to Step 2.
4. **Minutes**, using Template 2: record the employee's response to each reason, then let the employee read them, sign with the date, and receive a copy. If the employee refuses to sign, note the refusal and keep the copy offer on record.
5. **Decision after real consideration.** Wait, check what the employee raised, and have the employer write their own answer to each point. Those answers go into the decision letter word for word; never invent them.

**Check before continuing:** minutes exist, the employer has written an answer to each point the employee raised, and some time has passed between the hearing and the decision.

### Step 4: Decision letter, re-check, and notice period

**Re-check on the day of delivery.** Ask every Step 2 row again before handing over the decision letter (Template 3). After delivery (`references/protected-status.md` section 4): a pregnancy disclosed later, or fertility treatment or a spouse's reserve service reported within 3 work days, means stop and call the lawyer. Reserve duty during the notice stops the count for the service days, and when the service is longer than two consecutive days, until 30 days after it ends (enter `reserve_duty_during_notice`; the calculator moves the end date). A sick absence starting after notice does not block it.

Prior Notice Law. Seniority is counted in full months (partial months are not counted), unpaid leave is excluded, and notice runs in calendar days.

**Monthly-salary employee (section 3):**

| Seniority at notice | Notice |
|---|---|
| First 6 months | 1 day per month worked |
| Months 7 to 12 | 6 days plus 2.5 days for each month after the sixth |
| After the first year | One month |

**Hourly or daily-wage employee (section 4):**

| Seniority at notice | Notice |
|---|---|
| First year | 1 day per month worked |
| Second year | 14 days plus 1 day for every 2 months in that year |
| Third year | 21 days plus 1 day for every 2 months in that year |
| After the third year | One month |

Choose one of two options and use the same dates in every document and in the calculator:

- **A. The employee works the notice** (`"notice_mode": "work"`). Employment ends on the last day of the notice, and rights keep accruing until then.
- **B. Pay in lieu of notice** (`"notice_mode": "pay_in_lieu"`). The employer waives the work and the employment ends at once: the end date in the letter, the certificate, the fund letter and Form 161 is the delivery date, and rights stop accruing that day. Pay in lieu = monthly wage ÷ 30 × the notice days (a full month's notice is one monthly wage), on the ordinary wage as computed for severance; for varying hours, average monthly hours over the whole employment × the last hourly rate.

Anything in between (home on full pay while employment continues) needs the lawyer to word the letter. Vacation may be placed inside a worked notice only in good faith and for work needs, and at least 14 notice days must stay free of vacation.

**Check before continuing:** the decision letter states the date it is given, which option applies, and the last day of employment.

### Step 5: Severance and the Section 14 gap

Severance Pay Law section 12: one month's last wage for each year of employment, partial years proportionally, after at least one year. The 1983 wage-worker regulations raised an hourly or daily-wage employee to the same one month per year. For an hourly employee with varying hours, the wage is the last hourly rate times the average monthly hours over the whole employment.

**The severance base** is the ordinary wage: basic salary plus fixed allowances such as seniority, cost of living, family, department or profession. Expense reimbursements (car, phone, travel) and genuine overtime are not part of it.

**Counting the period.** The last day of employment counts: 1 January to 31 December is a full year. Unpaid leave counts toward the one-year eligibility, but for the amount only the first 14 days of unpaid leave in each work year count; the rest is excluded. Enter every unpaid-leave period with its dates.

Section 14 of the law lets monthly fund deposits replace severance, but only where a collective agreement or the general ministerial approval applies, and only to the extent deposited. Since 2008 the pension extension order applies Section 14 to its own severance deposits, phased in from 0.834% in 2008 up to 6% since 2014 (alongside 6.5% for benefits, in the 18.5% total since January 2017). Full replacement needs 8.33% of the wage every month. An employer depositing the extra 2.33% may notify the fund in writing, with a copy to the employee, that Section 14 covers that top-up too.

Compute the employer's direct payment period by period, splitting a period wherever the rate, the share of the wage deposited on, or the scope changed:

1. **Rate gap** (Section 14 periods covering less than 8.33%): last wage × share of wage deposited on × months × (8.33% minus the rate Section 14 covers). A 2.33% top-up deposited with no written Section 14 notice is NOT part of this rate.
2. **Salary-share gap** (deposits on only part of the ordinary wage, for example capped at the average wage of 13,769 ₪ for 2026, or leaving out a fixed allowance that belongs in the base): last wage × (1 minus the share deposited on) × months ÷ 12. That part earns full severance.
3. **Months with no Section 14 coverage** (before deposits started, for example the 6-month waiting period of an employee with no prior pension, or a period with no Section 14 clause): last wage × months ÷ 12.
4. **Credit:** the severance balance built up WITHOUT Section 14 (for example that un-notified top-up) is released to the employee and deducted from the total of items 1 to 3. If it is larger than that total, ask a labor lawyer who the excess belongs to.

Kolzchut's own example: 6% deposited for 60 months on a last salary of 10,000 ₪ leaves 13,980 ₪ to pay directly (2.33% × 10,000 × 60). The calculator reproduces it in its self-test.

If the scope changed a lot, ask the lawyer which wage applies to each period (the calculator uses the last wage). Under 12 months of employment there is no statutory severance; fund balances follow the fund rules.

**Pension audit.** While the fund statement is open, check that the employer deposited benefits (tagmulim) at 6.5% from the first day the employee was entitled. An employee can claim missing employer deposits retroactively, so list any gap as an open item for the lawyer.

**Check before continuing:** every month of employment sits in exactly one bucket (Section 14 at a known rate and wage share, or not covered).

### Step 6: Final pay

1. **Vacation redemption**: unused days × the value of one day. Monthly salary: wage ÷ 21.67 (5-day week), ÷ 25 (6-day week), or ÷ 30 (calendar-day accrual). Hourly: total pay in the 3 consecutive fullest months of the last 12 (the 3 months in a row with the most work days), ÷ 3, ÷ 21.67 (5-day week). The payslip balance is the starting point; add accrual for months worked after its date (`vacation_balance_date`). On a 5-day week the Annual Leave Law gives 12 days a year in seniority years 1 to 5 (calendar years); a final year worked in full earns all 12. State the added days.
2. **Havraa**: owed only after 12 months of employment, then retroactively from day one. Days per year by seniority (private sector): year 1, 5 days; years 2 to 3, 6; years 4 to 10, 7; years 11 to 15, 8; years 16 to 19, 9; year 20 on, 10. Pro rata to the scope in each period (enter `havraa_scope_periods` if it changed) and to partial years. Hourly: weekly hours × days × day rate ÷ 42, or for varying hours the average monthly hours of the last 12 months ÷ 182 as the scope. Unpaid leave earns no havraa and no havraa seniority. The day rate depends on the havraa year (1 July to 30 June), not on the payment date: 418 ₪ from 1.7.2023, then 451.5 ₪ for the year 1.7.2025 to 30.6.2026 (published on 18.08.2026). Havraa for that year already paid at 418 ₪ needs a top-up of 33.50 ₪ per day: enter `havraa_paid_periods` with `rate_paid`. The rate for the year starting 1.7.2026 had not been published when this skill was written, so the calculator uses 451.5 ₪ for it and flags it.
3. **Pay in lieu of notice** from Step 4, option B only.
4. **Last salary** for the days actually worked, due on the date it would have been due had the employee kept working (Protection of Wages Law, section 12: for a monthly wage, the end of the month), and late from the tenth day after that. Compute it the way payroll normally prices a partial month and write the method down (the worked example uses 12,000 ÷ 31 × 15).

Run the calculator:

```bash
python3 scripts/termination_calc.py case.json            # readable summary + JSON
python3 scripts/termination_calc.py --example            # the worked example below
python3 scripts/termination_calc.py --self-test
```

See `scripts/examples/` for input files. Every field is described in the script's docstring.

### Step 7: Closing documents and deadlines

1. **Pension-fund release letter** (Template 4): tells the fund that the severance balance is released to the employee. Give it within 15 days of the date severance is due. Never make it, or the severance, conditional on the employee signing a waiver.
2. **Form 161** (notice of retirement from work, טופס 161, the new form with Parts A, B and C): the employer fills Part A, on paper or in the Tax Authority's digital reporting system, and gives the form to the employee. The employee fills Part B, where the tax choices on the severance are made (with the bookkeeper), and returns it to the employer. If the employer then fills Part C2, the employee takes the form to the assessing officer. Use the data sheet in Template 5 to collect the figures; copy them into the official form only in the fields it labels, and have the bookkeeper or payroll provider file it.
3. **Employment certificate** (Template 6): a written confirmation of the start and end dates, within 14 days of the last work day or within 7 days of a written request, whichever is earlier (Prior Notice Law, section 8).
4. **National Insurance (Bituach Leumi)**: for unemployment benefit the employee needs the wage data (Form 100) transmitted, and a signed, stamped employer confirmation of the reason and the end date (Template 7), matching the decision letter.
5. **Receipt and release (כתב קבלה וסילוק), optional:** only after everything has been paid, never as a condition for any payment or the fund letter. It binds the employee only where they were fully aware of their rights and their breakdown, so Template 8 is an itemised skeleton for the lawyer to finish, not a document to hand over as is.
6. **Late-payment exposure**: severance is due on the day employment ends. Unpaid after 15 days it is "late": from day 16 to day 30 linkage differentials are added, and after day 30 linkage plus 20% for every month. Courts may reduce this where the employer delivered Form 161 and paid within a reasonable time, which in practice depends on getting the fund's balance confirmation quickly.

### Step 8: Output

Deliver, in this order:

1. The protected-status and reason-screen result (Step 2) in one line.
2. The hearing invitation (Template 1) and the minutes form (Template 2), filled with the employer's facts.
3. A reminder that the decision letter (Template 3) is drafted only after the hearing, with the employer's own answers, and the draft itself, marked "draft, after the hearing only".
4. The calculator summary with each line's arithmetic, the totals, the deadline dates, and its closing notice line.
5. Templates 4 to 7, and Template 8 only if asked.
6. A short list of open items (an unpublished havraa rate, a havraa top-up, a disputed vacation balance, a missing fund statement, missing benefits deposits) and the recommendation to have a labor lawyer review the package before it is handed over.

## Examples

### Worked example: clinic receptionist, monthly salary, Section 14 at 6%

Input (`scripts/examples/worked_example.json`): started 2019-03-01, monthly salary 12,000, full time, decision letter handed over 2026-12-15 with pay in lieu (option B, so employment ends that day), no prior pension so deposits started 2019-09-01 at the 6% severance rate on the full wage with a Section 14 clause, 9 vacation days left (5-day week), havraa paid through 2026-06-30 with the 2025/26 year paid at 418, and 5,806.45 still owed for the 15 days of December. No protected status. Real output of `python3 scripts/termination_calc.py --example`:

```
Wage basis: 12,000.00 (ordinary monthly wage)
Notice: seniority 93 full months at notice -> one month [one month (after the first year)]
  mode=pay_in_lieu, last day of employment 2026-12-15, pay in lieu 12,000.00
Severance: 93.4839 months (last day counted); full statutory 93,483.87
  Section 14 2019-09-01..2026-12-15: 87.4839 months at 6.0% on share 1.0 -> rate gap 24,460.49 + salary-share gap 0.00
  Months with no Section 14: 6.0 -> 6,000.00
  Liability beyond Section 14: 30,460.49 minus non-Section-14 fund balance 0.00
  Employer pays directly: 30,460.49 (plus releasing the fund balances)
Vacation: 9.0 days x 553.76 (12000.0 / 21.67) = 4,983.85
Havraa: 1,444.31 over 6 month(s) [rate after 30.06.2026 not yet published: last published rate used]
  Top-up on periods paid at an older rate: 234.50
Totals (gross, before tax and deductions):
  pay_in_lieu_of_notice: 12,000.00
  severance_employer_pays: 30,460.49
  vacation_redemption: 4,983.85
  havraa: 1,444.31
  havraa_topup_paid_periods: 234.50
  last_salary: 5,806.45
  gross_total_employer_pays: 54,929.60
Deadlines:
  severance_due: 2026-12-15
  severance_late_from: 2026-12-31
  ...
Estimate for the employer's own preparation, produced automatically. It is not legal advice; have a labor lawyer check it before paying or handing anything over.
```

Arithmetic, by hand: 1 September 2019 through 15 December 2026, last day included, is 87 months plus 15 of December's 31 days. Rate gap = 12,000 × (87 + 15/31) × 2.33 ÷ 100 = 24,460.49. The first 6 months had no deposits: 12,000 × 6 ÷ 12 = 6,000. Havraa for July to 15 December 2026: seniority year 8, so 7 days a year; 7 ÷ 12 × (5 + 15/31) months × 451.5 = 1,444.31. Havraa year 2025/26 (7 days) was paid at 418, so 7 × 33.50 = 234.50 is added. The employer pays 30,460.49 severance directly and releases the fund balance with the letter, which together equal one month per year.

### Edge case 1: hourly cleaner, deposits on only part of the wage

`scripts/examples/edge_hourly_partial_s14.json`: hourly 45 per hour, 120 average monthly hours (a monthly-wage equivalent of 5,400), started 2025-07-01, notice 2026-12-01 worked out (option A), Section 14 at 6% but deposited on only 0.8 of the wage, havraa paid through 2026-06-30 at an unknown rate. Real output (excerpt):

```
Notice: seniority 17 full months at notice -> 16.0 days [14 + 2 days (second year)]
  mode=work, last day of employment 2026-12-17, pay in lieu 0.00
Severance: 17.5484 months (last day counted); full statutory 7,896.77
  Section 14 2025-07-01..2026-12-17: 17.5484 months at 6.0% on share 0.8 -> rate gap 1,766.35 + salary-share gap 1,579.35
  Employer pays directly: 3,345.71 (plus releasing the fund balances)
...
  CHECK: 3.3 days of 1.7.2025-30.6.2026 already paid; if paid at 418 the top-up is 110.55 (not in the total)
```

The second-year hourly notice is 14 days plus 1 day per 2 months of that year (5 full months into year 2 gives 2), so 16 days. 1 July 2025 through 17 December 2026 is 17 months plus 17 of December's 31 days. The 0.2 share of the wage that never had deposits earns full severance (5,400 × 0.2 × (17 + 17/31) ÷ 12 = 1,579.35), on top of the 2.33% rate gap on the 0.8 share that did (5,400 × 0.8 × (17 + 17/31) × 2.33 ÷ 100 = 1,766.35). The CHECK line asks what rate the 2025/26 havraa was paid at.

### Edge case 2: pregnant employee

`scripts/examples/edge_protected_pregnancy.json`, the worked example with `"pregnant": true`, exits with code 3 and prints a STOP naming the row. The real output is in `references/protected-status.md`.

## Bundled Resources

### Scripts

- `scripts/termination_calc.py`: offline, standard-library Python. Notice (with reserve-duty pauses), pay in lieu, severance and the Section 14 gap period by period, vacation, havraa by havraa year with top-ups, totals and deadlines. Exit 3 on a protected flag, exit 4 on a resignation. `--self-test` covers the tables, Kolzchut's Section 14 example, the one-year boundary, unpaid leave, the havraa top-up, the credit and a notice pause.
- `scripts/examples/`: the worked example and both edge cases as input files.

### References

- `references/protected-status.md`: every protected status with its window and permit body, the reason screen, the re-check on delivery, and events after notice.
- `references/document-templates.md`: hearing invitation, hearing minutes, decision letter, pension-fund release letter, Form 161 data sheet, employment certificate, National Insurance confirmation, receipt-and-release skeleton (Hebrew, with English notes).
- `references/domain-checklist.md`: every table and figure this skill relies on, with the year each applies to.

## Gotchas

1. **Agents write the dismissal letter first.** Asked to "draft a termination letter", models produce one immediately. The letter comes after Step 2 and the hearing; before the hearing only the invitation exists.
2. **"We deposit to pension, so severance is covered."** Only 8.33% on the full wage, from the first month, with Section 14 covering all of it, does; 6% leaves a 2.33% gap, and a cap or a late start leaves more.
3. **Using the payment date for the havraa rate.** The rate belongs to the havraa year the days were earned in, and a rate published later must be topped up, including on havraa already paid.
4. **Monthly notice table for an hourly worker.** The hourly table runs for three years before reaching a month; agents often apply the monthly one-month-after-a-year rule.
5. **Hearing the same day.** Agents schedule the hearing "tomorrow morning". Courts have held 24 hours, and even 2 work days, insufficient.
6. **Laundering a prohibited reason.** Agents tidy "she keeps leaving for treatments" into "attendance issues". Stop instead.
7. **"Permit request" after birth leave.** In those 60 days a running business cannot get a permit; it waits.

## Reference Links

The full source list, with what to check on each page, is at the end of `references/domain-checklist.md`.

| Source | URL |
|---|---|
| Severance Pay Law | https://he.wikisource.org/wiki/חוק_פיצויי_פיטורים |
| Kolzchut, hearing | https://www.kolzchut.org.il/he/שימוע_לפני_פיטורים |
| Kolzchut, Section 14 | https://www.kolzchut.org.il/he/סעיף_14_לחוק_פיצויי_פיטורים |
| Kolzchut, havraa | https://www.kolzchut.org.il/he/דמי_הבראה |
| Tax Authority, Form 161 | https://www.gov.il/he/service/notice-of-retirement |

## Troubleshooting

### The calculator exits with code 3 or 4

Code 3: a protected-status or reason flag is set. Do not work around it by deleting the flag. A permit in hand lifts only rows that have a permit route. Code 4: the case is not a dismissal.

### Other errors

"No havraa rate in the table", a disputed vacation balance, and early fund years at a lower rate: see the troubleshooting notes at the end of `references/domain-checklist.md`.
