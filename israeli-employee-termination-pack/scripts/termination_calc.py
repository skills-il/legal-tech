#!/usr/bin/env python3
"""Final-pay calculator for an Israeli employer letting one employee go.

Pure Python 3 standard library, no network, deterministic.

Usage:
    python3 termination_calc.py case.json            # readable report + JSON
    python3 termination_calc.py case.json --json out.json
    python3 termination_calc.py --example            # built-in worked example
    python3 termination_calc.py --self-test

Exit codes: 0 computed, 3 STOP (protected status or a prohibited ground in the
reason, and no permit), 4 out of scope (not a dismissal), 2 usage error.

Input fields (JSON object). Dates are ISO (YYYY-MM-DD); every "to" is the LAST
day of the period, inclusive.
  start_date, notice_date            first work day; day the decision letter is handed over
  notice_mode                        "work" (employee works the notice, or stays home
                                     on full salary while employment continues) or
                                     "pay_in_lieu" (employment ends on notice_date)
  end_date                           optional override of the last day of employment
  termination_type                   "dismissal" (default). Anything else exits 4.
  pay_basis                          "monthly" or "hourly"
  monthly_wage                       ordinary monthly wage (the severance base, see SKILL.md)
  hourly_rate, avg_monthly_hours     hourly: last rate and average hours over the whole job
  position_scope                     fraction of full time, for havraa
  havraa_scope_periods               optional [{from, to, scope}] when the scope changed
  section14_periods                  [{from, to|"end", rate_pct, deposit_share}]
                                     rate_pct = the severance rate COVERED BY SECTION 14
                                     (not a top-up deposited without Section 14);
                                     deposit_share = share of the ordinary wage it was
                                     deposited on. Split a period wherever either changed.
  non_section14_severance_balance    severance-component balance accumulated WITHOUT
                                     Section 14 (for example a 2.33% top-up with no written
                                     notice); credited against the whole severance liability
  unpaid_leave_periods               [{from, to}] unpaid leave
  unpaid_leave_days                  legacy total day count, accepted only up to 14 days
                                     (no effect on the severance amount); more needs periods
  reserve_duty_during_notice         [{from, to}] reserve duty that started after notice
  other_notice_pauses                [{from, to}] other periods the law excludes from the
                                     notice count (confirmed with a labor lawyer)
  vacation_balance_days, vacation_accrual ("net5", "net6", "calendar")
  vacation_balance_date              date the payslip balance is stated as of; accrual for
                                     the months worked after it, through end_date, is added
  vacation_annual_days               yearly entitlement in the accrual unit; defaults to the
                                     statutory 12 (net5) or 16 (calendar) in seniority years 1 to 5
  hourly_best3_months_total          hourly: total pay in the 3 CONSECUTIVE fullest months
                                     of the last 12
  havraa_paid_through                last day already covered by havraa payments
  havraa_paid_periods                [{from, to, rate_paid}] the day rate actually paid,
                                     to compute top-ups after a retroactive rate update
  last_salary_owed                   salary for days worked and not yet paid
  protected                          {flag: true} see PROTECTED_KEYS; permit_obtained lifts only
                                     flags with a permit route (not NO_PERMIT_ROUTE)

Every rule below is written out in SKILL.md with its source. Check the figures
against the sources before relying on the output.
"""

import argparse
import calendar
import json
import sys
from datetime import date, timedelta

# --- Tables (see SKILL.md and references/domain-checklist.md for sources) ---

# Convalescence (havraa) days per seniority year, private sector.
HAVRAA_DAYS = [(1, 5), (3, 6), (10, 7), (15, 8), (19, 9), (10**6, 10)]

# Private-sector havraa rate per day, by havraa year (1 July to 30 June).
# Key = first day of the havraa year: 378 for the years starting July 2015 to
# July 2022, 418 from 1.7.2023 (2023 extension order), 451.5 for havraa year
# 2026 = 1.7.2025 to 30.6.2026 (order published 18.8.2026, retroactive).
# The rate for the year starting 2026-07-01 had not been published when this
# table was checked; the last published rate is used and flagged.
HAVRAA_RATE = [
    (date(2015, 7, 1), 378.0),
    (date(2023, 7, 1), 418.0),
    (date(2025, 7, 1), 451.5),
]
HAVRAA_LAST_CONFIRMED_END = date(2026, 6, 30)
HAVRAA_2026_YEAR = (date(2025, 7, 1), date(2026, 6, 30))

# Annual Leave Law, seniority years 1 to 5 (from 1.1.2017): 16 days gross, 12 net on a 5-day week.
STATUTORY_ANNUAL_LEAVE_Y1_5 = {"net5": 12, "calendar": 16}

# Monthly divisor for one vacation day, by how the workplace accrues leave.
VACATION_DIVISOR = {"net5": 21.67, "net6": 25.0, "calendar": 30.0}

FULL_SEVERANCE_RATE = 8.33       # percent of monthly wage per month
UNPAID_FREE_DAYS_PER_YEAR = 14   # severance calculation regulations, reg. 10(3)
DAYS_PER_MONTH = 365 / 12        # converts excluded unpaid-leave days to months

ONE_DAY = timedelta(days=1)

NOTICE_FOOTER = ("Estimate for the employer's own preparation, produced automatically. "
                 "It is not legal advice; have a labor lawyer check it before paying or handing anything over.")


def parse_date(s):
    return date.fromisoformat(s)


def add_months(d, n):
    m = d.month - 1 + n
    y = d.year + m // 12
    m = m % 12 + 1
    day = min(d.day, calendar.monthrange(y, m)[1])
    return date(y, m, day)


def anniversary(a, n):
    """First day of month n counted from a. When the day does not exist in the
    target month (a start on 29 February or the 31st), the period runs to the
    end of that month and the next one starts on the 1st of the following month,
    so 29.2.2024 through 28.2.2025 is exactly 12 months."""
    m = a.month - 1 + n
    y = a.year + m // 12
    m = m % 12 + 1
    if a.day > calendar.monthrange(y, m)[1]:
        return date(y, m, calendar.monthrange(y, m)[1]) + ONE_DAY
    return date(y, m, a.day)


def full_months(a, b):
    """Complete months from a up to b (b exclusive)."""
    if b < a:
        return 0
    m = max((b.year - a.year) * 12 + (b.month - a.month) - 1, 0)
    while anniversary(a, m + 1) <= b:
        m += 1
    while m > 0 and anniversary(a, m) > b:
        m -= 1
    return m


def months_fraction(a, b):
    """Months from a to b (b exclusive), fractional last month by days."""
    if b <= a:
        return 0.0
    m = full_months(a, b)
    anchor = anniversary(a, m)
    nxt = anniversary(a, m + 1)
    span = (nxt - anchor).days
    return m + ((b - anchor).days / span if span else 0.0)


def months_inclusive(a, last_day):
    """Months from a through last_day, the last day counted."""
    return months_fraction(a, last_day + ONE_DAY)


def r2(x):
    return round(x + 0.0, 2)


def date_range(a, b):
    d = a
    while d <= b:
        yield d
        d += ONE_DAY


# --- Rules ---

def notice_days(pay_basis, months):
    """Statutory notice. Returns (days, label). days=None means 'one month'."""
    if pay_basis == "monthly":
        if months < 12:
            if months <= 6:
                return float(months), f"{months} x 1 day"
            return 6 + 2.5 * (months - 6), f"6 + 2.5 x {months - 6} days"
        return None, "one month (after the first year)"
    # hourly / daily
    if months < 12:
        return float(months), f"{months} x 1 day (first year)"
    if months < 24:
        extra = (months - 12) // 2
        return 14.0 + extra, f"14 + {extra} days (second year)"
    if months < 36:
        extra = (months - 24) // 2
        return 21.0 + extra, f"21 + {extra} days (third year)"
    return None, "one month (after the third year)"


def notice_pauses(case):
    """(start, length_days, label) of each stretch that stops the notice count."""
    out = []
    for p in case.get("reserve_duty_during_notice", []) or []:
        a, b = parse_date(p["from"]), parse_date(p["to"])
        service_days = (b - a).days + 1
        resume = b + timedelta(days=31) if service_days > 2 else b + ONE_DAY
        out.append((a, (resume - a).days, f"reserve duty {a}..{b}"
                    + (" + 30 days" if service_days > 2 else "")))
    for p in case.get("other_notice_pauses", []) or []:
        a, b = parse_date(p["from"]), parse_date(p["to"])
        out.append((a, (b - a).days + 1, f"excluded period {a}..{b}"))
    return sorted(out)


def unpaid_dates(case, start, end):
    """Set of unpaid-leave dates within [start, end], from unpaid_leave_periods."""
    s = set()
    for p in case.get("unpaid_leave_periods", []) or []:
        a = max(parse_date(p["from"]), start)
        b = min(parse_date(p["to"]), end)
        s.update(date_range(a, b))
    return s


def excluded_unpaid_dates(start, unpaid):
    """Unpaid-leave days beyond the first 14 in each work year (reg. 10(3))."""
    per_year = {}
    excluded = set()
    for d in sorted(unpaid):
        y = full_months(start, d) // 12
        per_year[y] = per_year.get(y, 0) + 1
        if per_year[y] > UNPAID_FREE_DAYS_PER_YEAR:
            excluded.add(d)
    return excluded


def havraa_days_for_year(year_index):
    for upto, days in HAVRAA_DAYS:
        if year_index <= upto:
            return days
    return 10


def havraa_rate_for(d):
    rate = None
    for start, r in HAVRAA_RATE:
        if d >= start:
            rate = r
    return rate


def scope_for(case, d):
    for p in case.get("havraa_scope_periods", []) or []:
        if parse_date(p["from"]) <= d <= parse_date(p["to"]):
            return float(p["scope"])
    return float(case.get("position_scope", 1.0))


def havraa_segments(case, start, a, b, unpaid):
    """Month-by-month havraa days earned from a through b (inclusive).

    Unpaid leave earns no havraa and no havraa seniority."""
    lines = []
    cur = max(a, start)
    unpaid_sorted = sorted(unpaid)
    while cur <= b:
        dim = calendar.monthrange(cur.year, cur.month)[1]
        month_end = date(cur.year, cur.month, dim)
        seg_end = min(month_end, b)
        seg_days = (seg_end - cur).days + 1
        seg_unpaid = sum(1 for d in unpaid_sorted if cur <= d <= seg_end)
        frac = (seg_days - seg_unpaid) / dim
        unpaid_before = sum(1 for d in unpaid_sorted if d < cur)
        seniority_year = full_months(start, cur - timedelta(days=unpaid_before)) // 12 + 1
        days_year = havraa_days_for_year(seniority_year)
        scope = scope_for(case, cur)
        days = days_year / 12 * frac * scope
        lines.append({"month": cur.strftime("%Y-%m"), "from": cur, "seniority_year": seniority_year,
                      "days": days, "scope": scope, "rate": havraa_rate_for(cur)})
        cur = seg_end + ONE_DAY
    return lines


def havraa_owed(case, start, paid_through, end, unpaid):
    """Havraa for the unpaid stretch (paid_through, end], plus top-ups on paid periods."""
    out_lines = []
    total = 0.0
    flagged = False
    for seg in havraa_segments(case, start, paid_through + ONE_DAY, end, unpaid):
        if seg["rate"] is None:
            raise ValueError(f"No havraa rate in the table for {seg['month']}; compute that period by hand.")
        if seg["from"] > HAVRAA_LAST_CONFIRMED_END:
            flagged = True
        amount = seg["days"] * seg["rate"]
        total += amount
        out_lines.append({"month": seg["month"], "seniority_year": seg["seniority_year"],
                          "days": round(seg["days"], 4), "scope": seg["scope"], "rate": seg["rate"],
                          "amount": r2(amount)})

    topup = 0.0
    topup_lines = []
    clipped = []
    for p in case.get("havraa_paid_periods", []) or []:
        a, b = parse_date(p["from"]), min(parse_date(p["to"]), end, paid_through)
        if parse_date(p["to"]) > paid_through:
            clipped.append(f"havraa_paid_periods {p['from']}..{p['to']} runs past havraa_paid_through "
                           f"{paid_through}; top-up computed only up to {paid_through}. Check which is right.")
        paid_rate = float(p["rate_paid"])
        for seg in havraa_segments(case, start, a, b, unpaid):
            if seg["rate"] is None or seg["rate"] <= paid_rate:
                continue
            amount = seg["days"] * (seg["rate"] - paid_rate)
            topup += amount
            topup_lines.append({"month": seg["month"], "days": round(seg["days"], 4),
                                "rate": seg["rate"], "rate_paid": paid_rate, "amount": r2(amount)})

    # Warn when part of havraa year 2026 was already paid but the rate paid is unknown.
    warn = None
    y0, y1 = HAVRAA_2026_YEAR
    covered = [p for p in case.get("havraa_paid_periods", []) or []
               if parse_date(p["from"]) <= y1 and parse_date(p["to"]) >= y0]
    if paid_through >= y0 and not covered:
        days_paid = sum(s["days"] for s in havraa_segments(case, start, max(y0, start),
                                                            min(paid_through, y1, end), unpaid))
        if days_paid > 0:
            warn = {"havraa_days_in_year_2026_already_paid": round(days_paid, 4),
                    "topup_if_paid_at_418": r2(days_paid * (451.5 - 418.0)),
                    "note": ("Havraa for 1.7.2025-30.6.2026 was already paid. If it was paid at 418, "
                             "a top-up of 33.50 per day is owed: add havraa_paid_periods with rate_paid.")}
    if clipped:
        warn = dict(warn or {}, paid_period_conflict=clipped)
    return total, out_lines, flagged, topup, topup_lines, warn


def severance(case, start, end, wage, excluded):
    """Statutory severance and the employer's direct payment, period by period."""
    def excl_months(a, b):
        return sum(1 for d in excluded if a <= d <= b) / DAYS_PER_MONTH

    total_months = months_inclusive(start, end) - excl_months(start, end)
    legacy_excl = 0.0
    periods = []
    covered = 0.0
    gap = 0.0
    for p in case.get("section14_periods", []):
        p_from = max(parse_date(p["from"]), start)
        p_to = min(parse_date(p["to"]) if p.get("to") not in (None, "", "end") else end, end)
        months = max(months_inclusive(p_from, p_to) - excl_months(p_from, p_to), 0.0)
        rate = float(p["rate_pct"])
        share = float(p.get("deposit_share", 1.0))
        rate_gap = wage * share * months * max(FULL_SEVERANCE_RATE - rate, 0) / 100
        share_gap = wage * months / 12 * (1 - share)
        periods.append({"from": p_from.isoformat(), "to": p_to.isoformat(),
                        "months": round(months, 4), "rate_pct": rate, "deposit_share": share,
                        "rate_gap": r2(rate_gap), "salary_share_gap": r2(share_gap)})
        covered += months
        gap += rate_gap + share_gap
    uncovered_months = max(total_months - covered, 0.0)
    uncovered = wage * uncovered_months / 12
    liability = gap + uncovered
    credit = float(case.get("non_section14_severance_balance", 0.0))
    direct = max(liability - credit, 0.0)
    return {
        "seniority_months": round(total_months, 4),
        "unpaid_leave_months_excluded": round(excl_months(start, end) + legacy_excl, 4),
        "unpaid_leave_approximated": legacy_excl > 0,
        "full_statutory": r2(wage * total_months / 12),
        "section14_periods": periods,
        "section14_gap": r2(gap),
        "months_without_section14": round(uncovered_months, 4),
        "without_section14_owed": r2(uncovered),
        "liability_beyond_section14": r2(liability),
        "non_section14_balance_credited": r2(min(credit, liability)),
        "non_section14_balance_excess": r2(max(credit - liability, 0.0)),
        "employer_pays_directly": r2(direct),
    }


PROTECTED_KEYS = {
    "pregnant": "Pregnancy (Employment of Women Law s.9(a)): with 6 months tenure, permit from the Labor Ministry (Employment of Women Law commissioner); never if the reason is the pregnancy. Applies even if the employer did not know.",
    "adoption_surrogacy_foster_pending": "Notice of intent to adopt, a surrogate's pregnancy or a coming foster placement (ss.9C-9F): the pregnancy rules apply until the child arrives. Permit required.",
    "maternity_leave": "On birth and parenting leave, or a post-birth absence under s.7(c)(2)/(c2): dismissal and notice are barred outright, no permit exists.",
    "within_60_days_after_maternity": "Within 60 days after birth leave (s.9(c)(1a)): a permit exists ONLY if the business has stopped operating or the employer is bankrupt or in liquidation, and the dismissal is unrelated to the birth. A running business waits until the 60 days end. Unpaid leave inside the window may not count toward the 60 days (temporary order to 31.3.2027).",
    "post_birth_absence_or_unpaid_leave": "Absent under s.7(c)(1c), (d)(1) or (d1) (for example unpaid leave right after birth leave) or within 60 days after it (s.9(c)(2)): permit required, never if related to the birth.",
    "fertility_treatment": "Fertility or IVF treatment (s.9(e)): absent for treatment or within 150 days after, or, if not absent, during treatment or 150 days from its start when she or he told the employer within 3 work days of the notice. Permit required.",
    "battered_women_shelter": "Staying in a shelter for battered women (s.9(d)): during the absence and 150 days after it. Permit required.",
    "miscarriage_absence": "Absent after a miscarriage (s.9(f), s.7(a)): no dismissal and no notice for a date in that absence.",
    "on_reserve_duty": "On reserve duty: permit from the employment committee at the Defence Ministry.",
    "within_30_days_after_reserve_duty": "Within 30 days after reserve duty longer than two consecutive days: permit from the Defence Ministry employment committee.",
    "within_60_days_after_long_reserve_duty": "Served 60+ reserve days in a calendar year, at least 7 consecutive: protected 60 days after service. Days 1-30 Defence Ministry employment committee, days 31-60 the supervision committee at the Labor Ministry.",
    "spouse_on_reserve_duty": "Spouse or co-parent on reserve duty (temporary order from 29.4.2026 until 30 days after the home-front special situation ends; child under 14): permit from the employment committee during the service and 14 days after.",
    "on_paid_sick_leave": "Absent sick within the accrued sick-pay entitlement (Sick Pay Law s.4A): dismissal barred unless notice was given before the absence.",
    "prohibited_ground_in_reason": "The stated reason touches a prohibited ground (Equal Employment Opportunities Law s.2, a complaint, reserve duty, an emergency absence). Do not write it into any letter; consult a labor lawyer.",
}


# No permit exists for these: wait out the period, or stop and see a labor lawyer.
NO_PERMIT_ROUTE = {"maternity_leave", "miscarriage_absence", "on_paid_sick_leave", "prohibited_ground_in_reason"}


def compute(case):
    flags = [k for k in PROTECTED_KEYS if case.get("protected", {}).get(k)]
    # A permit can lift only statuses that have a permit route. Absolute bans,
    # the sick-leave ban and a prohibited reason stay stopped whatever is set.
    blocking = [k for k in flags if k in NO_PERMIT_ROUTE or not case.get("permit_obtained")]
    if blocking:
        return {"status": "STOP_PROTECTED", "protected": [PROTECTED_KEYS[k] for k in blocking]}
    if case.get("termination_type", "dismissal") != "dismissal":
        return {"status": "OUT_OF_SCOPE",
                "note": "Only an employer-initiated dismissal is modelled. Resignation, death or retirement: ask a labor lawyer."}

    if (not case.get("unpaid_leave_periods")
            and int(case.get("unpaid_leave_days", 0)) > UNPAID_FREE_DAYS_PER_YEAR):
        raise ValueError("unpaid_leave_days over 14 needs dated unpaid_leave_periods: only the days beyond 14 "
                         "in each work year leave the severance amount, and the Section 14 period they fall in "
                         "must be known. Enter unpaid_leave_periods [{from, to}].")
    start = parse_date(case["start_date"])
    notice_date = parse_date(case["notice_date"])
    basis = case["pay_basis"]
    if basis not in ("monthly", "hourly"):
        raise ValueError("pay_basis must be 'monthly' or 'hourly'")

    if basis == "monthly":
        wage = float(case["monthly_wage"])
        wage_note = "ordinary monthly wage"
    else:
        wage = float(case["hourly_rate"]) * float(case["avg_monthly_hours"])
        wage_note = (f"{case['hourly_rate']} per hour x {case['avg_monthly_hours']} average monthly hours "
                     "over the whole employment")

    # Unpaid leave before notice is excluded from notice seniority.
    unpaid_all = unpaid_dates(case, start, date(9999, 12, 31))
    if unpaid_all:
        unpaid_before_notice = sum(1 for d in unpaid_all if d < notice_date)
    else:
        unpaid_before_notice = int(case.get("unpaid_leave_days", 0))
    n_months = full_months(start, notice_date - timedelta(days=unpaid_before_notice))
    n_days, n_label = notice_days(basis, n_months)

    mode = case.get("notice_mode", "work")
    pauses = []
    if mode == "work":
        end = add_months(notice_date, 1) if n_days is None else notice_date + timedelta(days=int(round(n_days)))
        for p_start, p_len, p_label in notice_pauses(case):
            if notice_date <= p_start <= end:
                end += timedelta(days=p_len)
                pauses.append(f"{p_label}: notice count stopped {p_len} days")
        in_lieu_days = 0.0
    else:
        end = notice_date
        in_lieu_days = 30.0 if n_days is None else n_days
    if case.get("end_date"):
        end = parse_date(case["end_date"])
    in_lieu = wage if (mode != "work" and n_days is None) else wage / 30 * in_lieu_days

    out = {"status": "OK", "wage_basis": {"monthly_wage_used": r2(wage), "how": wage_note},
           "notice": {"seniority_months_at_notice": n_months, "statutory_days": n_days,
                      "rule": n_label, "mode": mode, "employment_end_date": end.isoformat(),
                      "pauses": pauses, "pay_in_lieu": r2(in_lieu)}}

    unpaid = {d for d in unpaid_all if start <= d <= end}
    excluded = excluded_unpaid_dates(start, unpaid)

    # Severance eligibility counts unpaid leave (Severance Pay Law s.2(5)); the last day counts.
    if full_months(start, end + ONE_DAY) < 12:
        out["severance"] = {"eligible": False, "employer_pays_directly": 0.0,
                            "note": "Less than one year: no statutory severance. Fund balances follow the fund rules."}
        sev_due = 0.0
    else:
        sev = severance(case, start, end, wage, excluded)
        sev["eligible"] = True
        out["severance"] = sev
        sev_due = sev["employer_pays_directly"]

    vac_days = float(case.get("vacation_balance_days", 0))
    accrual = case.get("vacation_accrual", "net5")
    if basis == "monthly":
        day_value = wage / VACATION_DIVISOR[accrual]
        vac_how = f"{r2(wage)} / {VACATION_DIVISOR[accrual]}"
    else:
        best3 = float(case.get("hourly_best3_months_total", 0))
        if accrual == "calendar":
            day_value = best3 / 90
            vac_how = f"{best3} / 90 (3 consecutive fullest months)"
        else:
            day_value = best3 / 3 / VACATION_DIVISOR[accrual]
            vac_how = f"{best3} / 3 / {VACATION_DIVISOR[accrual]} (3 consecutive fullest months)"
    vac_note = "balance taken as of the end date (no vacation_balance_date given)"
    accrued = 0.0
    if case.get("vacation_balance_date"):
        bal_date = parse_date(case["vacation_balance_date"])
        if bal_date < end:
            annual = case.get("vacation_annual_days")
            seniority_year = end.year - start.year + 1  # the law counts calendar years
            if annual is None:
                if seniority_year > 5 or accrual not in STATUTORY_ANNUAL_LEAVE_Y1_5:
                    raise ValueError("vacation_annual_days is required for this accrual unit or seniority")
                annual = STATUTORY_ANNUAL_LEAVE_Y1_5[accrual]
            months = months_inclusive(bal_date + ONE_DAY, end)
            accrued = round(float(annual) / 12 * months, 2)
            vac_note = (f"payslip balance as of {bal_date.isoformat()} + {accrued} day(s) accrued for "
                        f"{round(months, 2)} month(s) worked after it ({annual} days a year / 12). Assumes the "
                        "payslip balance already includes that month's accrual, and that the final calendar year "
                        "earns the full entitlement (whole year with 200+ days worked, or 240+ days); "
                        "otherwise it is prorated by days worked and rounded down")
    vac_total_days = vac_days + accrued
    vacation = vac_total_days * day_value
    out["vacation"] = {"days": r2(vac_total_days), "balance_days": vac_days, "accrued_days": accrued,
                       "note": vac_note, "accrual": accrual, "day_value": r2(day_value),
                       "how": vac_how, "amount": r2(vacation)}

    # Havraa: 12 months of seniority, unpaid leave not counted; the last day counts.
    legacy_unpaid = 0 if unpaid_all else int(case.get("unpaid_leave_days", 0))
    havraa_seniority_end = end + ONE_DAY - timedelta(days=len(unpaid) + legacy_unpaid)
    h_total = 0.0
    h_topup = 0.0
    if full_months(start, havraa_seniority_end) >= 12:
        paid_through = parse_date(case["havraa_paid_through"]) if case.get("havraa_paid_through") else start - ONE_DAY
        h_total, h_lines, flagged, h_topup, topup_lines, warn = havraa_owed(case, start, paid_through, end, unpaid)
        out["havraa"] = {"eligible": True, "scope": float(case.get("position_scope", 1.0)), "amount": r2(h_total),
                         "unconfirmed_rate_after_2026_06_30": flagged, "months": h_lines,
                         "topup_on_paid_periods": r2(h_topup), "topup_months": topup_lines,
                         "year_2026_rate_check": warn,
                         "unpaid_leave_not_placed": legacy_unpaid > 0}
    else:
        out["havraa"] = {"eligible": False, "amount": 0.0, "topup_on_paid_periods": 0.0,
                         "note": "Under 12 months of seniority (unpaid leave not counted): havraa not yet earned."}

    last_salary = float(case.get("last_salary_owed", 0))
    out["last_salary_owed"] = r2(last_salary)
    out["totals"] = {
        "pay_in_lieu_of_notice": r2(in_lieu),
        "severance_employer_pays": r2(sev_due),
        "vacation_redemption": r2(vacation),
        "havraa": r2(h_total),
        "havraa_topup_paid_periods": r2(h_topup),
        "last_salary": r2(last_salary),
        "gross_total_employer_pays": r2(in_lieu + sev_due + vacation + h_total + h_topup + last_salary),
    }
    deadlines = {
        "severance_due": end.isoformat(),
        "severance_late_from": (end + timedelta(days=16)).isoformat(),
        "severance_20pct_monthly_from": (end + timedelta(days=31)).isoformat(),
        "fund_release_letter_by": (end + timedelta(days=15)).isoformat(),
        "employment_certificate_by": (end + timedelta(days=14)).isoformat(),
    }
    if basis == "monthly":
        month_end = date(end.year, end.month, calendar.monthrange(end.year, end.month)[1])
        deadlines["last_salary_due_monthly"] = month_end.isoformat()
        deadlines["last_salary_late_from"] = (month_end + timedelta(days=10)).isoformat()
    out["deadlines"] = deadlines
    out["notice_footer"] = NOTICE_FOOTER
    return out


def report(res):
    if res["status"] == "STOP_PROTECTED":
        lines = ["STOP: protected status or prohibited ground. No hearing invitation, no dismissal letter and "
                 "no final-pay run until a labor lawyer has checked it and any permit is in hand.",
                 *[f"  - {p}" for p in res["protected"]], NOTICE_FOOTER]
        return "\n".join(lines)
    if res["status"] == "OUT_OF_SCOPE":
        return "OUT OF SCOPE: " + res["note"] + "\n" + NOTICE_FOOTER
    n = res["notice"]
    s = res["severance"]
    t = res["totals"]
    L = []
    L.append(f"Wage basis: {res['wage_basis']['monthly_wage_used']:,.2f} ({res['wage_basis']['how']})")
    nd = "one month" if n["statutory_days"] is None else f"{n['statutory_days']} days"
    L.append(f"Notice: seniority {n['seniority_months_at_notice']} full months at notice -> {nd} [{n['rule']}]")
    for p in n["pauses"]:
        L.append(f"  {p}")
    L.append(f"  mode={n['mode']}, last day of employment {n['employment_end_date']}, pay in lieu {n['pay_in_lieu']:,.2f}")
    if s.get("eligible"):
        excl = s["unpaid_leave_months_excluded"]
        L.append(f"Severance: {s['seniority_months']} months (last day counted"
                 + (f", {excl} months of unpaid leave excluded" if excl else "")
                 + f"); full statutory {s['full_statutory']:,.2f}")
        if s["unpaid_leave_approximated"]:
            L.append("  [unpaid leave given as a day count only: excluded as if in one work year; enter unpaid_leave_periods]")
        for p in s["section14_periods"]:
            L.append(f"  Section 14 {p['from']}..{p['to']}: {p['months']} months at {p['rate_pct']}% on share {p['deposit_share']}"
                     f" -> rate gap {p['rate_gap']:,.2f} + salary-share gap {p['salary_share_gap']:,.2f}")
        L.append(f"  Months with no Section 14: {s['months_without_section14']} -> {s['without_section14_owed']:,.2f}")
        L.append(f"  Liability beyond Section 14: {s['liability_beyond_section14']:,.2f}"
                 f" minus non-Section-14 fund balance {s['non_section14_balance_credited']:,.2f}")
        if s["non_section14_balance_excess"]:
            L.append(f"  [non-Section-14 balance exceeds the liability by {s['non_section14_balance_excess']:,.2f}: "
                     "ask a labor lawyer who it belongs to]")
        L.append(f"  Employer pays directly: {s['employer_pays_directly']:,.2f} (plus releasing the fund balances)")
    else:
        L.append(f"Severance: {s['note']}")
    v = res["vacation"]
    L.append(f"Vacation: {v['days']} days x {v['day_value']:,.2f} ({v['how']}) = {v['amount']:,.2f}")
    L.append(f"  Vacation days: {v['note']}")
    h = res["havraa"]
    if h.get("eligible"):
        L.append(f"Havraa: {h['amount']:,.2f} over {len(h['months'])} month(s)"
                 + (" [rate after 30.06.2026 not yet published: last published rate used]"
                    if h["unconfirmed_rate_after_2026_06_30"] else ""))
        if h["topup_on_paid_periods"]:
            L.append(f"  Top-up on periods paid at an older rate: {h['topup_on_paid_periods']:,.2f}")
        if h["year_2026_rate_check"]:
            w = h["year_2026_rate_check"]
            if "havraa_days_in_year_2026_already_paid" in w:
                L.append(f"  CHECK: {w['havraa_days_in_year_2026_already_paid']} days of 1.7.2025-30.6.2026 already paid;"
                         f" if paid at 418 the top-up is {w['topup_if_paid_at_418']:,.2f} (not in the total)")
            for msg in w.get("paid_period_conflict", []):
                L.append(f"  CHECK: {msg}")
        if h["unpaid_leave_not_placed"]:
            L.append("  [unpaid leave given as a day count only: havraa not reduced; enter unpaid_leave_periods]")
    else:
        L.append(f"Havraa: {h['note']}")
    L.append("Totals (gross, before tax and deductions):")
    for k, val in t.items():
        L.append(f"  {k}: {val:,.2f}")
    L.append("Deadlines:")
    for k, val in res["deadlines"].items():
        L.append(f"  {k}: {val}")
    L.append(NOTICE_FOOTER)
    return "\n".join(L)


EXAMPLE = {
    "start_date": "2019-03-01",
    "notice_date": "2026-12-15",
    "notice_mode": "pay_in_lieu",
    "pay_basis": "monthly",
    "monthly_wage": 12000,
    "position_scope": 1.0,
    "section14_periods": [
        {"from": "2019-09-01", "to": "end", "rate_pct": 6.0, "deposit_share": 1.0}
    ],
    "non_section14_severance_balance": 0,
    "vacation_balance_days": 9,
    "vacation_accrual": "net5",
    "havraa_paid_through": "2026-06-30",
    "havraa_paid_periods": [
        {"from": "2025-07-01", "to": "2026-06-30", "rate_paid": 418}
    ],
    "last_salary_owed": 5806.45,
    "protected": {},
}


def self_test():
    assert notice_days("monthly", 4)[0] == 4
    assert notice_days("monthly", 9)[0] == 13.5
    assert notice_days("monthly", 12)[0] is None
    assert notice_days("hourly", 11)[0] == 11
    assert notice_days("hourly", 17)[0] == 16
    assert notice_days("hourly", 30)[0] == 24
    assert notice_days("hourly", 36)[0] is None
    assert havraa_days_for_year(1) == 5 and havraa_days_for_year(3) == 6
    assert havraa_days_for_year(10) == 7 and havraa_days_for_year(20) == 10
    assert havraa_rate_for(date(2023, 6, 30)) == 378 and havraa_rate_for(date(2023, 7, 1)) == 418
    assert havraa_rate_for(date(2025, 7, 1)) == 451.5
    # Kolzchut Section 14 example: 6% for 60 months on 10,000 -> 13,980 gap (last day counted).
    case = {"section14_periods": [{"from": "2020-01-01", "to": "2024-12-31", "rate_pct": 6.0}]}
    sev = severance(case, date(2020, 1, 1), date(2024, 12, 31), 10000, set())
    assert abs(sev["section14_gap"] - 13980) < 0.01, sev
    assert abs(sev["seniority_months"] - 60) < 1e-9, sev
    # Deposits on 0.8 of the wage: the other 0.2 earns full severance.
    case2 = {"section14_periods": [{"from": "2020-01-01", "to": "2024-12-31", "rate_pct": 6.0, "deposit_share": 0.8}]}
    sev2 = severance(case2, date(2020, 1, 1), date(2024, 12, 31), 10000, set())
    assert abs(sev2["section14_gap"] - (0.8 * 13980 + 0.2 * 50000)) < 0.01, sev2
    # W1: 1.1 to 31.12 is exactly one year: one month's severance and 5 havraa days
    # (Jan-Jun 2025 in the 418 havraa year, Jul-Dec 2025 in the 451.5 year).
    c1 = {"start_date": "2025-01-01", "notice_date": "2025-12-01", "end_date": "2025-12-31",
          "notice_mode": "work", "pay_basis": "monthly", "monthly_wage": 10000,
          "section14_periods": [], "protected": {}}
    r = compute(c1)
    assert r["severance"]["eligible"] and abs(r["severance"]["employer_pays_directly"] - 10000) < 0.01, r["severance"]
    assert abs(r["havraa"]["amount"] - (2.5 * 418 + 2.5 * 451.5)) < 0.01, r["havraa"]
    # W2: 182 unpaid days in one work year -> 168 excluded from the severance amount.
    c3 = {"start_date": "2020-01-01", "notice_date": "2026-12-01", "notice_mode": "pay_in_lieu",
          "pay_basis": "monthly", "monthly_wage": 10000,
          "unpaid_leave_periods": [{"from": "2024-01-01", "to": "2024-06-30"}],
          "section14_periods": [], "havraa_paid_through": "2025-12-31", "protected": {}}
    r3 = compute(c3)
    exp_months = months_inclusive(date(2020, 1, 1), date(2026, 12, 1)) - 168 / DAYS_PER_MONTH
    assert abs(r3["severance"]["seniority_months"] - round(exp_months, 4)) < 1e-6, r3["severance"]
    # Unpaid leave in a havraa period earns no havraa.
    segs = havraa_segments({"position_scope": 1.0}, date(2020, 1, 1), date(2024, 1, 1), date(2024, 1, 31),
                           set(date_range(date(2024, 1, 1), date(2024, 1, 31))))
    assert segs[0]["days"] == 0
    # W3: havraa year 2026 paid at 418 -> 33.50 top-up per day; worked example 7 days = 234.50.
    total, lines, flagged, topup, tl, warn = havraa_owed(EXAMPLE, date(2019, 3, 1), date(2026, 6, 30),
                                                         date(2026, 12, 15), set())
    assert abs(topup - 234.5) < 0.01, topup
    assert abs(total - 7 / 12 * (5 + 15 / 31) * 451.5) < 0.01, total
    no_rate = {**EXAMPLE, "havraa_paid_periods": []}
    _, _, _, t0, _, w0 = havraa_owed(no_rate, date(2019, 3, 1), date(2026, 6, 30), date(2026, 12, 15), set())
    assert t0 == 0 and w0 and abs(w0["topup_if_paid_at_418"] - 234.5) < 0.01, w0
    # W4: 6% under Section 14 plus a 12,000 non-Section-14 balance: credit against the whole liability.
    c4 = {"start_date": "2020-01-01", "notice_date": "2024-12-31", "notice_mode": "pay_in_lieu",
          "pay_basis": "monthly", "monthly_wage": 10000,
          "section14_periods": [{"from": "2020-01-01", "to": "end", "rate_pct": 6.0}],
          "non_section14_severance_balance": 12000, "protected": {}}
    r4 = compute(c4)
    assert abs(r4["severance"]["employer_pays_directly"] - 1980) < 0.01, r4["severance"]
    # Reserve duty after notice stops the count (Kolzchut example: employment ends 1.7.2025).
    c5 = {"start_date": "2020-01-01", "notice_date": "2025-04-01", "notice_mode": "work",
          "pay_basis": "monthly", "monthly_wage": 10000, "section14_periods": [], "protected": {},
          "reserve_duty_during_notice": [{"from": "2025-04-15", "to": "2025-05-15"}]}
    assert compute(c5)["notice"]["employment_end_date"] == "2025-07-01"
    # N1: a bare day count over 14 is refused; dated periods are required.
    try:
        compute({**c3, "unpaid_leave_periods": [], "unpaid_leave_days": 182})
        raise AssertionError("legacy unpaid_leave_days > 14 must be refused")
    except ValueError:
        pass
    # N2: a paid period running past havraa_paid_through is clipped there and flagged.
    c6 = {"start_date": "2019-03-01", "notice_date": "2026-12-15", "notice_mode": "pay_in_lieu",
          "pay_basis": "monthly", "monthly_wage": 12000, "section14_periods": [], "protected": {},
          "havraa_paid_through": "2025-12-31",
          "havraa_paid_periods": [{"from": "2025-07-01", "to": "2026-06-30", "rate_paid": 418}]}
    h6 = compute(c6)["havraa"]
    assert abs(h6["topup_on_paid_periods"] - 7 / 2 * 33.5) < 0.01, h6["topup_on_paid_periods"]
    assert h6["year_2026_rate_check"]["paid_period_conflict"], h6
    # N3: 29.2.2024 through 28.2.2025 is exactly 12 months; 27.2.2025 is short of a year.
    assert months_inclusive(date(2024, 2, 29), date(2025, 2, 28)) == 12.0
    assert full_months(date(2024, 2, 29), date(2025, 2, 28)) == 11
    assert months_inclusive(date(2024, 1, 31), date(2025, 1, 30)) == 12.0
    # Vacation accrual after the payslip balance date (office-admin case: 11.5 + 1 day).
    oa = {"start_date": "2023-06-01", "notice_date": "2026-12-01", "notice_mode": "work",
          "end_date": "2026-12-31", "pay_basis": "monthly", "monthly_wage": 8800, "position_scope": 0.8,
          "section14_periods": [{"from": "2023-06-01", "to": "end", "rate_pct": 8.33, "deposit_share": 1.0}],
          "vacation_balance_days": 11.5, "vacation_accrual": "net5", "havraa_paid_through": "2026-06-30",
          "last_salary_owed": 8800, "protected": {}}
    assert compute(oa)["vacation"]["amount"] == 4670.05
    acc = compute({**oa, "vacation_balance_date": "2026-11-30"})["vacation"]
    assert acc["accrued_days"] == 1.0 and acc["days"] == 12.5 and acc["amount"] == 5076.14, acc
    assert compute({**oa, "vacation_balance_date": "2026-12-31"})["vacation"]["accrued_days"] == 0.0
    try:
        compute({**oa, "start_date": "2019-06-01", "vacation_balance_date": "2026-11-30"})
        raise AssertionError("seniority 8 without vacation_annual_days must raise")
    except ValueError:
        pass
    # A permit lifts permit-route statuses only; absolute bans and a prohibited reason stay stopped.
    assert compute({**EXAMPLE, "protected": {"pregnant": True}, "permit_obtained": True})["status"] == "OK"
    for k in ("maternity_leave", "miscarriage_absence", "on_paid_sick_leave", "prohibited_ground_in_reason"):
        r = compute({**EXAMPLE, "protected": {k: True}, "permit_obtained": True})
        assert r["status"] == "STOP_PROTECTED", k
    mixed = compute({**EXAMPLE, "protected": {"pregnant": True, "maternity_leave": True}, "permit_obtained": True})
    assert mixed["status"] == "STOP_PROTECTED" and len(mixed["protected"]) == 1
    # Protected and out-of-scope guards.
    assert compute({**EXAMPLE, "protected": {"pregnant": True}})["status"] == "STOP_PROTECTED"
    assert compute({**EXAMPLE, "protected": {"within_60_days_after_long_reserve_duty": True}})["status"] == "STOP_PROTECTED"
    assert compute({**EXAMPLE, "termination_type": "resignation"})["status"] == "OUT_OF_SCOPE"
    print("self-test OK")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("case", nargs="?")
    ap.add_argument("--json", dest="json_out")
    ap.add_argument("--example", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        self_test()
        return 0
    if a.example:
        case = EXAMPLE
    elif a.case:
        with open(a.case, encoding="utf-8") as f:
            case = json.load(f)
    else:
        ap.print_help()
        return 2
    try:
        res = compute(case)
    except ValueError as e:
        print(f"INPUT ERROR: {e}", file=sys.stderr)
        return 2
    print(report(res))
    print("\nJSON:")
    print(json.dumps(res, ensure_ascii=False, indent=2, default=str))
    if a.json_out:
        with open(a.json_out, "w", encoding="utf-8") as f:
            json.dump(res, f, ensure_ascii=False, indent=2, default=str)
    if res["status"] == "STOP_PROTECTED":
        return 3
    if res["status"] == "OUT_OF_SCOPE":
        return 4
    return 0


if __name__ == "__main__":
    sys.exit(main())
