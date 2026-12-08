#!/usr/bin/env python3
"""Deadline sheet for a denied or underpaid Israeli insurance claim.

Works out, from the dates the policyholder gives:
  * the limitation date under section 31 of the Insurance Contract Law 5741-1981,
    choosing between the old text and the text for policies made or renewed from
    25.11.2020 (5 years for life (death), illness/hospitalisation and nursing
    insurance; 3 years otherwise), with the Prescription Law s.15A war freeze
    (7.10.2023 to 6.4.2024 not counted) and the 12-month and 3-month warning points;
  * the insurer's own deadlines under the Insurance Contract Law (sections 27, 28)
    and the Capital Market Authority claims circular 2016-9-9 as amended by
    circular 2022-9-2 (sections 8(ב), 8(ו)(3), 8(יד), 8(טו)), or circular 2020-1-22
    for loss-of-work-capacity claims first received after 2.5.2021;
  * whether the disputed amount fits under the small-claims ceiling;
  * which "see a lawyer" triggers fired. They are printed FIRST.

The script never prints a bare "PASSED". A limitation date that seems to have
gone by is reported as "MAY HAVE PASSED" with the exceptions that can still save
the claim, and a lawyer referral.

Pure Python 3 standard library. No network. Deterministic: pass --today to fix the
reference date. Business-day counts skip Friday and Saturday only; Israeli public
holidays are NOT removed, so a business-day deadline may in practice fall a few days
later than printed. An insurer deadline is called a breach only when it is clear.

Usage:
  python3 claim_deadlines.py --input case.json [--json out.json]
  python3 claim_deadlines.py --policy-type home --event-date 2026-03-02 \
      --policy-start-date 2026-01-01 --claim-date 2026-03-10 \
      --docs-complete-date 2026-04-20 --denial-date 2026-06-01 --today 2026-12-08
  python3 claim_deadlines.py --self-test

Input JSON keys (all dates YYYY-MM-DD, all optional except policy_type and event_date):
  policy_type          home | health | critical_illness | nursing | travel | life |
                       disability | personal_accident
                       Pick the COVER that the claim is under, not the name of the
                       policy: "life" is a death benefit only. "disability" is
                       loss of work capacity (a monthly benefit, circular 2020-1-22)
                       ONLY. A lump sum for a disability percentage from an accident
                       or illness rider is personal_accident (circular 2016-9-9); an
                       illness rider paying medical costs is health.
  event_date           the insured event as the policy defines it (for a leak, the
                       date the user believes it began if known, otherwise the
                       discovery date; for an illness benefit, usually the diagnosis
                       or the procedure)
  discovery_date       hidden damage: the date it was first discovered, if later
                       than event_date (prints a second, later date; status stays on
                       the earlier one). For home water damage this is the cover
                       trigger: standard policy Reg. 3(a) covers damage FIRST
                       DISCOVERED in the period.
  policy_start_date    start of the policy TERM IN FORCE ON THE EVENT DATE (the
                       renewal before the event, not the latest renewal). Decides the
                       limitation regime. Must not be after event_date, except for a
                       home claim whose discovery_date falls in that term.
  contract_date        when the policy contract was FIRST made (for the s.43
                       three-year bar on non-disclosure remedies); defaults to
                       policy_start_date with a note
  benefit_basis        fixed | indemnity: does the cover pay a pre-agreed amount
                       (s.54(a), s.43 applies) or the actual loss (s.54(b), it does
                       not)? Defaults to fixed for critical_illness and
                       personal_accident; asked for nursing, disability, health, travel
  nondisclosure        true if the insurer relies on non-disclosure at underwriting
  committee_decision_notice_date  loss of work capacity: when the insurer notified
                       the medical committee's decision (starts the s.11 appeal)
  right_to_claim_date  disability from illness or accident: the date the policy
                       first gave a right to claim (limitation runs from here)
  notice_date          when the insurer was told of the event
  claim_date           when the written claim was submitted
  claim_form_date      when the insurer received ITS claim form, if it required one
  docs_complete_date   when the insurer had every document it asked for
  first_progress_notice_date  first "continuing investigation" letter, if any (one
                       dated after the 30-day date makes the delay a breach)
  last_progress_notice_date   last "continuing investigation" letter, if any
  no_progress_notice   true ONLY if the user confirms no continuing-investigation
                       letter was ever sent (needed before a late decision is called
                       a breach)
  denial_date          date of the denial or partial-payment letter
  objection_sent_date  when the written objection went to the insurer
  objection_received_date  when the insurer received it (the reply counts from here)
  copy_request_date    when the policyholder asked for a copy of the policy
  senior_citizen       true if the claimant is 67 or over
  disputed_amount      ILS amount still in dispute
  limitation_paragraph_missing  true if a payment/denial/first progress letter
                       left out the limitation paragraph the circular requires
  bodily_injury, fraud_alleged, investigation_report  true if they apply (lawyer)
"""
import argparse
import datetime as dt
import json
import sys

SMALL_CLAIMS_CEILING = 39900  # ILS, as of 1.1.2026 (Courts Law s.60(a)(1), index-linked)
SMALL_CLAIMS_CEILING_FROM = "2026-01-01"
SMALL_CLAIMS_CEILING_YEAR = 2026
REGIME_CHANGE = dt.date(2020, 11, 25)  # s.31 amended text: policies made/renewed from here
FIVE_YEAR_TYPES = {"life", "health", "critical_illness", "nursing"}
TYPES = {"home", "health", "critical_illness", "nursing", "travel", "life", "disability",
         "personal_accident"}
FREEZE_START = dt.date(2023, 10, 7)   # Prescription Law s.15A
FREEZE_END = dt.date(2024, 4, 6)
FREEZE_LAW_START = dt.date(2024, 1, 25)  # amendment no. 8 in force
SENIOR_RULE_FROM = dt.date(2022, 7, 2)   # circular 2022-9-2 (2.1.2022) + six months; cautious reading
LTD_CIRCULAR_START = dt.date(2021, 5, 2)  # circular 2020-1-22: claims first received AFTER this
LAWYER = "See a lawyer now (עורך דין). This sheet is not legal advice."
S43_FIXED_DEFAULT = {"critical_illness", "personal_accident"}  # pay a pre-agreed amount by nature
S43_ASK = {"nursing", "disability", "health", "travel"}  # fixed amount or reimbursement: ask

EXCEPTIONS = [
    "Prescription Law s.8: facts hidden from you for reasons outside your control "
    "(for example a leak you could not see) start the clock when you learned them.",
    "Prescription Law s.9: a written acknowledgement by the insurer of your right, or a "
    "part-payment, can restart the clock (courts differ on part-payments: ask a lawyer).",
    "Prescription Law s.10 and s.11: time while the claimant was a minor, or could not "
    "manage their affairs and had no guardian, is not counted.",
    "Prescription Law s.15A: 7.10.2023 to 6.4.2024 is not counted for claims still "
    "running on 25.1.2024 (already applied above where it fits).",
    "Claims circular s.8(ז)(3)-(4): if an insurer letter left out the limitation paragraph, "
    "the gap until a compliant letter may not be counted (first breach only).",
]
LTD_PARAGRAPH = ("circular 2020-1-22 s.23(ג)-(ד)")


def is_ltd(case):
    claim = d(case.get("claim_date"))
    return case["policy_type"] == "disability" and (claim is None or claim > LTD_CIRCULAR_START)


def exceptions(case):
    if not is_ltd(case):
        return EXCEPTIONS
    return EXCEPTIONS[:-1] + [
        "Loss-of-work-capacity circular 2020-1-22 s.23(ג)-(ד): if an insurer letter left out the "
        "limitation paragraph, the gap until a compliant letter may not be counted (first breach only)."]


def d(s):
    if s in (None, ""):
        return None
    return dt.date.fromisoformat(s)


def add_years(day, years):
    try:
        return day.replace(year=day.year + years)
    except ValueError:  # 29 February
        return day.replace(year=day.year + years, day=28)


def add_months(day, months):
    m = day.month - 1 + months
    y = day.year + m // 12
    m = m % 12 + 1
    last = [31, 29 if y % 4 == 0 and (y % 100 != 0 or y % 400 == 0) else 28,
            31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
    return dt.date(y, m, min(day.day, last))


def add_business_days(day, n):
    """Skip Friday (4) and Saturday (5). Holidays are not removed."""
    cur = day
    while n > 0:
        cur += dt.timedelta(days=1)
        if cur.weekday() not in (4, 5):
            n -= 1
    return cur


def war_freeze(base, raw_end):
    """Days added by Prescription Law s.15A, and a note. Counting starts the day after base."""
    if raw_end < FREEZE_START or base >= FREEZE_END:
        return 0, None
    if base >= FREEZE_LAW_START:
        days = (FREEZE_END - base).days
        return 0, (f"The event fell inside the war period after 25.1.2024. Prescription Law s.15A "
                   f"may add up to {days} days; the date above ignores them. Ask a lawyer before "
                   f"relying on any later date.")
    start = max(base + dt.timedelta(days=1), FREEZE_START)
    days = (FREEZE_END - start).days + 1
    note = (f"Prescription Law s.15A applied: {start.isoformat()} to {FREEZE_END.isoformat()} "
            f"({days} days) is not counted. Without it the date would be {raw_end.isoformat()}. "
            f"Another way of counting gives one day less: file at least one day before the date shown.")
    if raw_end < FREEZE_LAW_START:
        note += (" The period had already ended before 25.1.2024; s.15A(ג) revives it, but a court "
                 "may refuse for special reasons (s.15A(ד)).")
    return days, note


def limitation(case):
    ptype = case["policy_type"]
    start = d(case.get("policy_start_date"))
    event = d(case["event_date"])
    notes = []
    disc = d(case.get("discovery_date"))
    if start is not None and start > event:
        if ptype == "home" and disc and disc >= start:
            notes.append("The term began after the estimated start of the damage but before it was first "
                         "discovered. Standard home policy Reg. 3(a) covers water damage FIRST DISCOVERED in "
                         "the period, so this term covers it: that answers 'the damage began before your "
                         "policy'. Limitation is still counted from the earlier date (cautious).")
        else:
            raise ValueError("policy_start_date is after event_date. Give the start of the policy term "
                             "that was in force ON the event date (not a later renewal). For hidden home "
                             "water damage give discovery_date as well.")
    if start is None:
        regime, years = "unknown", 3
        notes.append("Policy term date not given: using 3 years, the shorter period, until the "
                     "start of the term in force on the event date is known.")
    elif start >= REGIME_CHANGE:
        regime = "from-2020-11-25"
        years = 5 if ptype in FIVE_YEAR_TYPES else 3
    else:
        regime, years = "before-2020-11-25", 3
    if ptype == "life":
        notes.append("'life' means a death benefit (s.31). A disability, accident or illness rider "
                     "inside a life policy: rerun as disability, personal_accident or health.")
    if ptype == "travel" and regime == "from-2020-11-25":
        notes.append("Travel: the medical-expenses part may count as illness insurance (5 years); "
                     "luggage and cancellation do not. Shown: 3 years, the safe reading.")
    if ptype == "personal_accident" and regime == "from-2020-11-25":
        notes.append("Personal accident: an accidental-death benefit may count as life insurance "
                     "(5 years). Shown: 3 years, the safe reading.")
    base, base_label = event, "event date"
    if ptype in ("disability", "personal_accident") and case.get("right_to_claim_date"):
        base = d(case["right_to_claim_date"])
        base_label = "date the policy first gave a right to claim (disability)"
    elif ptype in ("disability", "personal_accident"):
        notes.append("If the claim is for disability from illness or accident, the period runs from "
                     "the date the policy first gave a right to claim. Give right_to_claim_date.")
    raw_end = add_years(base, years)
    extra, fnote = war_freeze(base, raw_end)
    end = raw_end + dt.timedelta(days=extra)
    if fnote:
        notes.append(fnote)
    later = None
    if disc and disc > base:
        r2 = add_years(disc, years)
        e2, _ = war_freeze(disc, r2)
        later = (r2 + dt.timedelta(days=e2)).isoformat()
        notes.append(f"Counted from the discovery date ({disc.isoformat()}) the date would be {later} "
                     f"(Prescription Law s.8, and the standard home policy covers water damage first "
                     f"discovered in the period). Plan on the EARLIER date; a lawyer decides the later one.")
    if end.weekday() == 5:
        notes.append("The limitation date is a Saturday. Interpretation Law s.10(ג) may carry it to "
                     "the next working day; do not plan on that.")
    if case.get("limitation_paragraph_missing"):
        cite = LTD_PARAGRAPH if is_ltd(case) else "circular 2016-9-9 s.8(ז)(3)-(4)"
        notes.append(f"A required limitation paragraph was missing from an insurer letter. Under "
                     f"{cite} the insurer is treated as agreeing that the gap until a "
                     f"compliant letter is not counted. The script does NOT extend the date.")
    return {"regime": regime, "years": years, "runs_from": base_label,
            "runs_from_date": base.isoformat(), "limitation_date": end.isoformat(),
            "date_without_war_freeze": raw_end.isoformat(), "war_freeze_days": extra,
            "date_if_from_discovery": later,
            "warn_12_months": add_months(end, -12).isoformat(),
            "warn_3_months": add_months(end, -3).isoformat(), "notes": notes}


def decision_check(case, today):
    """Circular 8(ב): decision or continuing-investigation notice within 30 days."""
    docs = d(case.get("docs_complete_date"))
    if not docs:
        return None
    form = d(case.get("claim_form_date"))
    start = max(docs, form) if form else docs
    due = start + dt.timedelta(days=30)
    breach_due = due + dt.timedelta(days=1) if due.weekday() == 5 else due  # s.10(ג), lenient
    denial = d(case.get("denial_date"))
    first_prog = d(case.get("first_progress_notice_date"))
    out = {"deadline": "Decision letter or continuing-investigation notice", "date": due.isoformat(),
           "basis": "Circular 2016-9-9 s.8(ב) (30 days from having all requested documents, and "
                    "not before the insurer received its own claim form)",
           "finding": None, "late_days": None, "breach": False}
    notes = []
    if not form:
        notes.append("If the insurer required its own claim form and received it after the documents, "
                     "the 30 days start from that receipt: give claim_form_date.")
    if denial is None:
        out["finding"] = "no decision date given"
    elif denial <= breach_due:
        out["finding"] = "decision letter was on time"
    elif first_prog and first_prog <= breach_due:
        out["finding"] = (f"not a breach of 8(ב): a continuing-investigation notice went out on "
                          f"{first_prog.isoformat()}, within the 30 days")
    elif first_prog and first_prog < denial:
        out["late_days"] = (first_prog - due).days
        out["breach"] = True
        out["finding"] = (f"breach of 8(ב): the first continuing-investigation notice "
                          f"({first_prog.isoformat()}) itself came {out['late_days']} days LATE")
    elif case.get("no_progress_notice"):
        out["late_days"] = (denial - due).days
        out["breach"] = True
        out["finding"] = f"the decision letter came {out['late_days']} days LATE (no progress notice sent)"
    else:
        out["late_days"] = (denial - due).days
        out["finding"] = (f"the letter is dated {out['late_days']} days after this date. It is a breach "
                          f"ONLY if no continuing-investigation notice was sent by {due.isoformat()}. "
                          f"Ask the user; keep it out of the letter until confirmed.")
    out["notes"] = notes
    return out


def insurer_deadlines(case, today):
    out = []

    def row(label, date, basis, passed_note=True):
        out.append({"deadline": label, "date": date.isoformat(), "basis": basis,
                    "passed": passed_note and date < today})

    ptype = case["policy_type"]
    claim = d(case.get("claim_date"))
    docs = d(case.get("docs_complete_date"))
    event = d(case.get("event_date"))
    denial = d(case.get("denial_date"))
    last_prog = d(case.get("last_progress_notice_date"))
    obj_sent = d(case.get("objection_sent_date"))
    obj_recv = d(case.get("objection_received_date"))
    copy_req = d(case.get("copy_request_date"))
    ltd = is_ltd(case)
    committee = d(case.get("committee_decision_notice_date"))
    notes = []
    if event:
        row("Linkage differentials on the benefits run from", event,
            "Insurance Contract Law s.28(a) (from the event date; s.28(b): from a later valuation "
            "date if the benefits were valued as of that date)", passed_note=False)
    if claim:
        row("Pay amounts not in good-faith dispute", claim + dt.timedelta(days=30),
            "Insurance Contract Law s.27 (30 days from the written claim)")
        row("Linked interest starts running", claim + dt.timedelta(days=30),
            "Insurance Contract Law s.28(a) (from the end of 30 days after the claim)")
    if docs:
        row("Payment of the benefits", docs + dt.timedelta(days=30),
            "Insurance Contract Law s.27 (30 days from having the information and documents)")
    decision = None
    if ltd:
        notes.append("Loss-of-work-capacity claim first received after 2.5.2021: circular 2020-1-22 governs, "
                     "not the general circular. Lateness is not computed: its 20 business days run "
                     "from the insurer's notice confirming the documents arrived.")
        if docs:
            row("Approve, deny or call to a medical exam (approx.)", add_business_days(docs, 20),
                "Circular 2020-1-22 s.8(ח) (20 business days from the insurer's notice that the "
                "documents arrived; shown from docs_complete_date)")
        if denial and not committee:
            appeal = add_business_days(denial, 90)
            row("Appeal a medical denial to the medical committee", appeal,
                "Circular 2020-1-22 s.10(א) (90 business days from the insurer's decision; holidays not "
                "removed). You may appoint a doctor of your own to the committee; the insurer pays at "
                "least the lower of the committee-doctor fee ceiling and that doctor's actual cost "
                "(s.2, s.10(ג), s.10(ח))", passed_note=False)
            if appeal < today:
                notes.append(f"The first appeal window (medical committee, s.10) seems to have passed on "
                             f"{appeal.isoformat()}, counted from the denial date. If a medical committee has "
                             f"already decided, give committee_decision_notice_date: the appeal to the medical "
                             f"appeals committee (s.11) runs from that notice. {LAWYER}")
        if committee:
            appeal2 = add_business_days(committee, 90)
            row("Appeal the medical committee's decision to the medical appeals committee", appeal2,
                "Circular 2020-1-22 s.11(א) (90 business days from the insurer's notice of the committee's "
                "decision; holidays not removed)", passed_note=False)
            if appeal2 < today:
                notes.append(f"The medical appeals committee window (s.11) seems to have passed on "
                             f"{appeal2.isoformat()}. {LAWYER}")
        if denial or committee:
            notes.append("Committee appeals do not stop limitation: only filing in court does (circular "
                         "2020-1-22 s.23(א)). Court and the CMA stay open at any stage (s.24(ג)).")
        if copy_req:
            row("Copy of the policy", add_business_days(copy_req, 3),
                "Circular 2020-1-22 s.28 (3 business days)")
            row("Copies of documents you signed or gave", add_business_days(copy_req, 7),
                "Circular 2020-1-22 s.28 (7 business days)")
    else:
        decision = decision_check(case, today)
        if last_prog:
            row("Next 'continuing investigation' letter due", last_prog + dt.timedelta(days=90),
                "Circular 2016-9-9 s.8(ו)(3) (at least every 90 days)")
        if obj_sent or obj_recv:
            senior = bool(case.get("senior_citizen"))
            if senior and claim is None:
                senior = False
                notes.append("Senior citizen, but no claim date given: 30 days shown. The 21-day reply "
                             "(circular 2022-9-2) is applied only to claims filed from 2.7.2022; give claim_date.")
            elif senior and claim < SENIOR_RULE_FROM:
                senior = False
                notes.append("Claim filed before 2.7.2022: 30 days shown. Circular 2022-9-2 (21 days for a "
                             "senior citizen) took effect six months after 2.1.2022 with no transition rule "
                             "for inquiries; applying it only to claims filed from 2.7.2022 is this sheet's "
                             "cautious reading (rules in force at filing, s.13(ט) as amended).")
            days = 21 if senior else 30
            basis = ("Circular 2016-9-9 s.8(יד) as amended by 2022-9-2 (21 days for a senior citizen, "
                     "from the insurer's receipt)" if senior else
                     "Circular 2016-9-9 s.8(יד) (30 days from the insurer's receipt)")
            base = obj_recv or obj_sent
            row("Written answer to your objection", base + dt.timedelta(days=days), basis)
            if not obj_recv:
                notes.append("The objection reply is counted from the insurer's RECEIPT. Shown from the "
                             "send date: for a posted letter add the delivery days before calling it late.")
        if copy_req:
            row("Copy of the policy", add_business_days(copy_req, 14),
                "Circular 2016-9-9 s.8(טו)(1) (14 business days; holidays not removed)")
            row("Copies of documents you signed or gave", add_business_days(copy_req, 21),
                "Circular 2016-9-9 s.8(טו)(3) (21 business days; holidays not removed)")
    if ptype == "nursing":
        notes.append("Nursing insurance: special interest on late undisputed benefits is at least ten "
                     "times the linked interest unless the court records special reasons (s.28A).")
    return out, decision, notes


def nondisclosure_check(case, today):
    """Insurance Contract Law s.43 (via s.54(a) for fixed-benefit personal cover)."""
    if not case.get("nondisclosure"):
        return None
    ptype = case["policy_type"]
    notes = []
    made = d(case.get("contract_date"))
    if made is None and case.get("policy_start_date"):
        made = d(case["policy_start_date"])
        notes.append("contract_date not given: counted from policy_start_date. Section 43 counts from when "
                     "the contract was first MADE; if it was made earlier and renewed since, give "
                     "contract_date.")
    basis = case.get("benefit_basis") or ("fixed" if ptype in S43_FIXED_DEFAULT else None)
    if ptype == "home":
        applies, why = "no", "home is property insurance; s.43 sits in the life-insurance chapter"
    elif ptype == "life":
        applies, why = "yes", "life insurance: s.43 applies directly"
    elif basis == "fixed":
        applies, why = "yes", ("pays a pre-agreed amount: s.54(a) applies the life-insurance chapter, "
                               "including s.43")
    elif basis == "indemnity":
        applies, why = "no", "pays by the actual loss: s.54(b) does not apply s.43"
    else:
        applies, why = "unknown", ("ask whether the policy pays a fixed pre-agreed amount (s.54(a): s.43 "
                                   "applies) or reimburses actual costs (s.54(b): it does not)")
    out = {"applies": applies, "why": why, "contract_date": made.isoformat() if made else None,
           "three_years_end": None, "past_at_event": None, "past_at_denial": None,
           "may_bar_remedy": False, "notes": notes}
    if made is None:
        notes.append("No contract date: the three-year bar cannot be checked. Ask for it.")
        return out
    bar = add_years(made, 3)
    event = d(case["event_date"])
    ref = d(case.get("denial_date")) or today
    out["three_years_end"] = bar.isoformat()
    out["past_at_event"] = event > bar
    out["past_at_denial"] = ref > bar
    if applies == "no":
        return out
    if out["past_at_denial"]:
        out["may_bar_remedy"] = True
        when = ("before the event" if out["past_at_event"] else
                "before the denial but not before the event (which of the two counts is a lawyer question)")
        prefix = "IF the policy pays a fixed amount: " if applies == "unknown" else ""
        notes.append(f"{prefix}three years from the contract ended on {bar.isoformat()}, {when}. Unless the "
                     f"insurer shows fraud, s.43 may bar ANY non-disclosure remedy, so the letter uses the "
                     f"s.43 paragraph and does NOT concede a proportional s.7(ג) payment. {LAWYER}")
    else:
        notes.append(f"Under three years from the contract (bar date {bar.isoformat()}): s.43 does not help; "
                     f"use ss.6-8 and Appendix B s.3(ה).")
    return out


def compute(case, today):
    if case.get("policy_type") not in TYPES:
        raise ValueError("policy_type must be one of: " + ", ".join(sorted(TYPES)))
    if not case.get("event_date"):
        raise ValueError("event_date is required")
    lim = limitation(case)
    end = d(lim["limitation_date"])
    days_left = (end - today).days
    if days_left < 0:
        status = "MAY HAVE PASSED"
    elif today >= d(lim["warn_3_months"]):
        status = "URGENT (under 3 months)"
    elif today >= d(lim["warn_12_months"]):
        status = "CLOSE (under 12 months)"
    else:
        status = "OK"
    rows, decision, dnotes = insurer_deadlines(case, today)
    amount = case.get("disputed_amount")
    small = None
    if amount is not None:
        small = {"disputed_amount": amount, "ceiling": SMALL_CLAIMS_CEILING,
                 "ceiling_from": SMALL_CLAIMS_CEILING_FROM,
                 "fits": amount <= SMALL_CLAIMS_CEILING,
                 "near": SMALL_CLAIMS_CEILING * 0.9 <= amount <= SMALL_CLAIMS_CEILING,
                 "stale": today.year > SMALL_CLAIMS_CEILING_YEAR}
    triggers = []
    if status != "OK":
        triggers.append(f"Limitation status {status}.")
    if small and not small["fits"]:
        triggers.append("The disputed amount is above the small-claims ceiling.")
    if case.get("bodily_injury") or case["policy_type"] in ("disability", "personal_accident"):
        triggers.append("Bodily injury or disability is involved.")
    if case.get("fraud_alleged"):
        triggers.append("The letter alleges fraud or deliberate non-disclosure.")
    if case.get("investigation_report"):
        triggers.append("The denial rests on an investigation report.")
    nd = nondisclosure_check(case, today)
    if nd and nd["may_bar_remedy"]:
        triggers.append("Non-disclosure on a policy made more than three years earlier: s.43 may bar the "
                        "insurer's remedy altogether.")
    return {"nondisclosure": nd, "exceptions": exceptions(case), "today": today.isoformat(), "policy_type": case["policy_type"],
            "lawyer_triggers": triggers,
            "limitation": lim, "days_to_limitation": days_left, "limitation_status": status,
            "insurer_deadlines": rows, "decision_check": decision, "deadline_notes": dnotes,
            "small_claims": small}


def render(res):
    lim = res["limitation"]
    lines = ["# Deadline sheet", "",
             f"Reference date: {res['today']}   Policy type: {res['policy_type']}", ""]
    if res["lawyer_triggers"]:
        lines.append("## See a lawyer first")
        lines += [f"- {t}" for t in res["lawyer_triggers"]]
        lines += [f"- {LAWYER}", ""]
    lines += ["## Limitation (Insurance Contract Law s.31)",
              f"- Regime: {lim['regime']} -> {lim['years']} years from the {lim['runs_from']} ({lim['runs_from_date']})"]
    if res["limitation_status"] == "MAY HAVE PASSED":
        lines.append(f"- Limitation date: {lim['limitation_date']}  ({-res['days_to_limitation']} days ago)  "
                     f"STATUS: MAY HAVE PASSED. Do not give up on this alone: these exceptions can keep "
                     f"a claim alive. {LAWYER}")
        lines += [f"  - {e}" for e in res["exceptions"]]
    else:
        lines.append(f"- Limitation date: {lim['limitation_date']}  ({res['days_to_limitation']} days left)  "
                     f"STATUS: {res['limitation_status']}")
        if res["limitation_status"] != "OK":
            lines.append(f"- {LAWYER}")
    lines += [f"- 12-month warning point: {lim['warn_12_months']}; 3-month warning point: {lim['warn_3_months']}",
              "- As a rule, sending a claim, an objection or a complaint does NOT stop the clock; filing "
              "in court does. The Prescription Law exceptions are for a lawyer to apply."]
    lines += [f"- Note: {n}" for n in lim["notes"]]
    lines += ["", "## Insurer deadlines"]
    if not res["insurer_deadlines"] and not res["decision_check"]:
        lines.append("- (no claim/document dates given)")
    for r in res["insurer_deadlines"]:
        flag = "  (date has passed: check whether it was met)" if r["passed"] else ""
        lines.append(f"- {r['deadline']}: {r['date']}{flag}  [{r['basis']}]")
    dc = res["decision_check"]
    if dc:
        lines.append(f"- {dc['deadline']}: {dc['date']}  <- {dc['finding']}  [{dc['basis']}]")
        lines += [f"- Note: {n}" for n in dc["notes"]]
    lines += [f"- Note: {n}" for n in res["deadline_notes"]]
    nd = res["nondisclosure"]
    if nd:
        lines += ["", "## Non-disclosure: three-year bar (Insurance Contract Law s.43, s.54)",
                  f"- Applies: {nd['applies']} ({nd['why']})",
                  f"- Contract made: {nd['contract_date']}; three years end: {nd['three_years_end']}"]
        lines += [f"- Note: {n}" for n in nd["notes"]]
    s = res["small_claims"]
    if s:
        verdict = "fits" if s["fits"] else "is ABOVE"
        lines += ["", "## Small claims",
                  f"- Disputed amount {s['disputed_amount']:,} ILS {verdict} the ceiling of {s['ceiling']:,} ILS "
                  f"(as of {s['ceiling_from']}). The ceiling is index-linked: check the current figure on the filing date."]
        if s["stale"]:
            lines.append("- WARNING: the built-in ceiling is the 2026 figure and may have changed on 1 January.")
        if s["near"]:
            lines.append("- Close to the ceiling: linkage and interest are added to the claim. Ask a lawyer how "
                         "to frame the amount before filing.")
        if not s["fits"]:
            lines.append(f"- {LAWYER}")
    return "\n".join(lines)


def self_test():
    T = dt.date(2026, 12, 8)
    base = {"policy_type": "health", "event_date": "2026-10-15", "policy_start_date": "2025-09-01"}
    r = compute(base, T)
    assert r["limitation"]["years"] == 5 and r["limitation"]["limitation_date"] == "2031-10-15", r
    assert compute(dict(base, policy_start_date="2019-01-01"), T)["limitation"]["years"] == 3
    # Feb 29 event inside the war period after 25.1.2024: date not extended, note printed
    home = {"policy_type": "home", "event_date": "2024-02-29", "policy_start_date": "2023-06-01"}
    r = compute(home, T)
    assert r["limitation"]["limitation_date"] == "2027-02-28", r
    assert r["limitation_status"] == "URGENT (under 3 months)", r
    assert any("s.15A" in n for n in r["limitation"]["notes"])
    # War freeze: event 2023-09-01 -> 2026-09-01 + 183 days = 2027-03-03, not passed
    war = {"policy_type": "home", "event_date": "2023-09-01", "policy_start_date": "2023-01-01"}
    r = compute(war, T)
    assert r["limitation"]["war_freeze_days"] == 183, r
    assert r["limitation"]["limitation_date"] == "2027-03-03", r
    assert r["days_to_limitation"] == 85 and r["limitation_status"].startswith("URGENT"), r
    # Event inside the freeze before 25.1.2024: counting resumes 7.4.2024
    r = compute({"policy_type": "home", "event_date": "2023-12-01", "policy_start_date": "2023-01-01"}, T)
    assert r["limitation"]["limitation_date"] == "2027-04-07", r
    # Renewal trap: the term in force on 2022-03-01 began 2020-02-01 (old text, 3 years)
    ren = {"policy_type": "health", "event_date": "2022-03-01", "policy_start_date": "2020-02-01"}
    r = compute(ren, T)
    assert r["limitation"]["years"] == 3 and r["limitation"]["limitation_date"] == "2025-08-31", r
    assert r["limitation_status"] == "MAY HAVE PASSED", r
    assert "PASSED" in render(r) and "See a lawyer now" in render(r) and "s.9" in render(r)
    try:
        compute(dict(ren, policy_start_date="2024-02-01"), T)
        raise AssertionError("start after event must be rejected")
    except ValueError:
        pass
    # Nursing gets 5 years under the new text
    assert compute({"policy_type": "nursing", "event_date": "2026-01-10",
                    "policy_start_date": "2021-01-01"}, T)["limitation"]["years"] == 5
    assert add_business_days(dt.date(2026, 12, 3), 1) == dt.date(2026, 12, 6)  # Thu -> Sun
    dis = {"policy_type": "disability", "event_date": "2025-01-01",
           "right_to_claim_date": "2025-04-01", "policy_start_date": "2022-01-01"}
    assert compute(dis, T)["limitation"]["limitation_date"] == "2028-04-01"
    # Decision check: unknown progress notice -> conditional, not a breach
    late = {"policy_type": "home", "event_date": "2026-03-02", "docs_complete_date": "2026-04-20",
            "denial_date": "2026-06-01"}
    dc = compute(late, T)["decision_check"]
    assert dc["late_days"] == 12 and not dc["breach"] and "ONLY if" in dc["finding"], dc
    dc = compute(dict(late, no_progress_notice=True), T)["decision_check"]
    assert dc["breach"] and dc["late_days"] == 12, dc
    dc = compute(dict(late, first_progress_notice_date="2026-05-10"), T)["decision_check"]
    assert not dc["breach"] and dc["finding"].startswith("not a breach"), dc
    dc = compute({"policy_type": "home", "event_date": "2026-03-02", "docs_complete_date": "2026-04-20",
                  "claim_form_date": "2026-05-01", "denial_date": "2026-05-25",
                  "no_progress_notice": True}, T)["decision_check"]
    assert dc["date"] == "2026-05-31" and dc["finding"] == "decision letter was on time", dc
    # Senior 21 days only for claims filed from 2.7.2022; counted from receipt
    sen = {"policy_type": "travel", "event_date": "2025-08-10", "claim_date": "2025-09-01",
           "objection_received_date": "2026-12-01", "senior_citizen": True}
    rows = compute(sen, T)["insurer_deadlines"]
    assert [x["date"] for x in rows if x["deadline"].startswith("Written")] == ["2026-12-22"], rows
    rows = compute(dict(sen, claim_date="2022-01-10", event_date="2022-01-01"), T)["insurer_deadlines"]
    assert [x["date"] for x in rows if x["deadline"].startswith("Written")] == ["2026-12-31"], rows
    # Senior with no claim date: 30 days with a note (cautious reading)
    r = compute({"policy_type": "home", "event_date": "2026-08-01", "senior_citizen": True,
                 "objection_received_date": "2026-12-01"}, T)
    assert [x["date"] for x in r["insurer_deadlines"] if x["deadline"].startswith("Written")] == ["2026-12-31"], r
    assert any("no claim date" in n for n in r["deadline_notes"]), r
    # Claim on the cut-off day 2.7.2022 gets 21 days
    rows = compute(dict(sen, claim_date="2022-07-02", event_date="2022-06-20"), T)["insurer_deadlines"]
    assert [x["date"] for x in rows if x["deadline"].startswith("Written")] == ["2026-12-22"], rows
    # A first progress notice that itself came late is a breach
    dc = compute(dict(late, first_progress_notice_date="2026-05-25"), T)["decision_check"]
    assert dc["breach"] and dc["late_days"] == 5, dc
    # War-freeze note tells the user to file a day early
    assert any("one day before" in n for n in compute(war, T)["limitation"]["notes"])
    # disability = loss of work capacity only; lump-sum accident disability is personal_accident
    pa = compute({"policy_type": "personal_accident", "event_date": "2025-01-01", "claim_date": "2025-03-01",
                  "docs_complete_date": "2025-04-01", "denial_date": "2025-06-01",
                  "copy_request_date": "2026-12-03"}, T)
    assert pa["decision_check"] is not None and pa["lawyer_triggers"], pa
    assert [x["date"] for x in pa["insurer_deadlines"] if x["deadline"] == "Copy of the policy"] == ["2026-12-23"], pa
    # LTD on 2.5.2021 exactly is NOT "after" the start: general circular rows
    assert compute({"policy_type": "disability", "event_date": "2021-01-01", "claim_date": "2021-05-02",
                    "docs_complete_date": "2021-05-20"}, T)["decision_check"] is not None
    # Passed first appeal window: warns, and points to the s.11 route
    r = compute({"policy_type": "disability", "event_date": "2025-01-01", "claim_date": "2025-03-01",
                 "denial_date": "2025-06-01"}, T)
    assert any("seems to have passed on 2025-10-05" in n and "s.11" in n for n in r["deadline_notes"]), r
    # Committee already decided: s.11 row, no "first window passed" note
    r = compute({"policy_type": "disability", "event_date": "2024-01-01", "claim_date": "2024-03-01",
                 "denial_date": "2024-06-03", "committee_decision_notice_date": "2026-11-01"}, T)
    assert [x["date"] for x in r["insurer_deadlines"] if "appeals committee" in x["deadline"]] == ["2027-03-07"], r
    assert not any("first appeal window" in n for n in r["deadline_notes"]), r
    assert any("s.24(ג)" in n for n in r["deadline_notes"]), r
    # LTD: missing limitation paragraph cites circular 2020-1-22 s.23, not 2016-9-9
    r = compute({"policy_type": "disability", "event_date": "2022-01-01", "claim_date": "2022-03-01",
                 "limitation_paragraph_missing": True}, T)
    assert any("2020-1-22 s.23" in n for n in r["limitation"]["notes"]), r
    assert any("s.23(ג)" in e for e in r["exceptions"]) and not any("8(ז)" in e for e in r["exceptions"])
    # Nursing, questionnaire answered "no", fixed benefit, contract over 3 years old: s.43 flag
    r = compute({"policy_type": "nursing", "event_date": "2025-06-01", "policy_start_date": "2025-01-01",
                 "contract_date": "2021-01-01", "benefit_basis": "fixed", "nondisclosure": True,
                 "denial_date": "2025-08-01"}, T)
    nd = r["nondisclosure"]
    assert nd["applies"] == "yes" and nd["three_years_end"] == "2024-01-01" and nd["may_bar_remedy"], nd
    assert any("s.43" in t for t in r["lawyer_triggers"]) and "does NOT concede" in render(r), r
    # Same nursing case, basis unknown: conditional flag; indemnity health: s.54(b), no flag
    r = compute({"policy_type": "nursing", "event_date": "2025-06-01", "contract_date": "2021-01-01",
                 "nondisclosure": True, "denial_date": "2025-08-01"}, T)
    assert r["nondisclosure"]["applies"] == "unknown" and r["nondisclosure"]["may_bar_remedy"], r
    assert any(n.startswith("IF the policy pays a fixed amount") for n in r["nondisclosure"]["notes"]), r
    r = compute({"policy_type": "health", "event_date": "2026-09-10", "policy_start_date": "2025-02-01",
                 "contract_date": "2020-02-01", "benefit_basis": "indemnity", "nondisclosure": True}, T)
    assert r["nondisclosure"]["applies"] == "no" and not r["nondisclosure"]["may_bar_remedy"], r
    # Value-add health case: policy from 1.2.2025, under three years: no bar
    r = compute({"policy_type": "health", "event_date": "2026-09-10", "policy_start_date": "2025-02-01",
                 "benefit_basis": "fixed", "nondisclosure": True, "denial_date": "2026-10-28"}, T)
    assert not r["nondisclosure"]["may_bar_remedy"] and r["nondisclosure"]["three_years_end"] == "2028-02-01"
    # LTD claim after 2.5.2021: circular 2020-1-22 rows, no 8(ב) lateness
    r = compute({"policy_type": "disability", "event_date": "2025-01-01", "claim_date": "2025-03-01",
                 "docs_complete_date": "2025-04-01", "denial_date": "2025-06-01",
                 "copy_request_date": "2026-12-03"}, T)
    assert r["decision_check"] is None and any(x["basis"].startswith("Circular 2020-1-22 s.28")
                                               for x in r["insurer_deadlines"]), r
    # Discovery date later than the event: second date shown, status on the earlier one
    r = compute({"policy_type": "home", "event_date": "2025-01-10", "discovery_date": "2025-06-01",
                 "policy_start_date": "2024-07-01"}, T)
    assert r["limitation"]["date_if_from_discovery"] == "2028-06-01", r
    assert r["limitation"]["limitation_date"] == "2028-01-10", r
    # Hidden leak: term from 2025-11-01, leak began 2025-06-01, discovered 2026-05-10: covered, not an error
    r = compute({"policy_type": "home", "event_date": "2025-06-01", "discovery_date": "2026-05-10",
                 "policy_start_date": "2025-11-01"}, T)
    assert any("Reg. 3(a)" in n and "FIRST DISCOVERED" in n for n in r["limitation"]["notes"]), r
    assert r["limitation"]["limitation_date"] == "2028-06-01", r
    try:
        compute({"policy_type": "home", "event_date": "2025-06-01", "discovery_date": "2025-09-01",
                 "policy_start_date": "2025-11-01"}, T)
        raise AssertionError("discovery before the term must be rejected")
    except ValueError:
        pass
    # Above the ceiling: lawyer trigger at the top
    r = compute(dict(home, disputed_amount=52000), T)
    assert r["lawyer_triggers"] and render(r).index("See a lawyer first") < render(r).index("## Limitation")
    # Value-add case 1: event 2026-07-17 -> 2029-07-17
    r = compute({"policy_type": "home", "event_date": "2026-07-17", "policy_start_date": "2026-02-01"}, T)
    assert r["limitation"]["limitation_date"] == "2029-07-17"
    print("self-test OK")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--input")
    p.add_argument("--json")
    p.add_argument("--today")
    p.add_argument("--self-test", action="store_true")
    for k in ("policy-type", "event-date", "discovery-date", "policy-start-date", "right-to-claim-date",
              "notice-date", "claim-date", "claim-form-date", "docs-complete-date", "denial-date",
              "first-progress-notice-date", "last-progress-notice-date", "objection-sent-date",
              "objection-received-date", "copy-request-date", "contract-date",
              "committee-decision-notice-date"):
        p.add_argument("--" + k)
    p.add_argument("--disputed-amount", type=float)
    p.add_argument("--benefit-basis", choices=("fixed", "indemnity"))
    for flag in ("senior-citizen", "limitation-paragraph-missing", "no-progress-notice",
                 "bodily-injury", "fraud-alleged", "investigation-report", "nondisclosure"):
        p.add_argument("--" + flag, action="store_true")
    a = p.parse_args(argv)
    if a.self_test:
        return self_test()
    case = {}
    if a.input:
        with open(a.input, encoding="utf-8") as f:
            case = json.load(f)
    for k, v in vars(a).items():
        if k in ("input", "json", "today", "self_test") or v in (None, False):
            continue
        case[k] = v
    if isinstance(case.get("disputed_amount"), float) and case["disputed_amount"].is_integer():
        case["disputed_amount"] = int(case["disputed_amount"])
    today = d(a.today or case.get("today")) or dt.date.today()
    try:
        res = compute(case, today)
    except (ValueError, KeyError) as e:
        print(f"Input error: {e}", file=sys.stderr)
        return 2
    print(render(res))
    print()
    print(json.dumps(res, ensure_ascii=False, indent=2))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(res, f, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
