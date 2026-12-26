#!/usr/bin/env python3
"""
Israeli Fine Appeal Deadline Calculator

Calculates remaining days in the appeal window based on fine receipt date.
Parking and traffic (criminal track): 30-day cancellation request, 90-day request to be tried.
Administrative track: 30-day hasagah (90 days if the ground is that you did not commit the violation), 90-day arar.
All windows are counted from the day the notice was served, not from the offence.

Usage:
    python deadline-calculator.py --date 2026-03-15 --type parking
    python deadline-calculator.py --date 2026-03-15 --type traffic
    python deadline-calculator.py --date 2026-03-15 --type administrative
    python deadline-calculator.py --help
"""

import argparse
from datetime import datetime, timedelta
import sys

# Cancellation window: 30 days, applies to BOTH parking and traffic fines.
# Court-hearing window: 90 days from receipt, also for both.
#
# SURCHARGE: this script deliberately reports only the DATE from which a
# late-payment addition can start accruing, never a balance. Which track applies
# is decided by the OFFENCE date, not by today's date; a municipal parking ticket
# is always on the criminal track. Direct the user to the payment notice, the
# municipality or the Fines Collection Center for the actual balance.
PARKING_CANCEL_DAYS = 30
TRAFFIC_CANCEL_DAYS = 30
COURT_HEARING_DAYS = 90
SURCHARGE_STARTS_DAYS = 90  # a late-payment addition can accrue after this day


def last_day(date, days):
    """Last day of a window (Interpretation Law s.10(c)).

    Statutory rest days at the end of a period are not counted. Only Saturday is
    handled here, by moving to Sunday. Holidays are not checked; main() says so.
    """
    end = date + timedelta(days=days)
    return end + timedelta(days=1) if end.weekday() == 5 else end


# Administrative Traffic Violations Law: in force from this date, so no
# administrative-track notice can have been served earlier.
ADMIN_TRACK_START = datetime(2026, 2, 8)


def in_recess(day):
    """Summer recess of the traffic tribunal, 21 July to 5 September (tribunal reg. 30)."""
    return (7, 21) <= (day.month, day.day) <= (9, 5)


def arar_last_day_with_recess(date, days):
    """Last day of the arar window when recess days are not counted (tribunal reg. 32).

    Only for the arar to the tribunal. The hasagah and payment dates are deliberately not extended.
    """
    end = date
    counted = 0
    while counted < days:
        end += timedelta(days=1)
        if not in_recess(end):
            counted += 1
    # A last day on Saturday moves on; the day it moves to may itself be a recess day.
    while end.weekday() == 5 or in_recess(end):
        end += timedelta(days=1)
    return end


def days_text(days):
    """Readable number of days left; 0 means the window ends today."""
    if days == 0:
        return "today is the last day"
    return "1 day" if days == 1 else f"{days} days"


def calculate_deadline(receipt_date: str, fine_type: str) -> dict:
    """Calculate appeal and surcharge milestones for an Israeli fine."""
    try:
        date = datetime.strptime(receipt_date, "%Y-%m-%d")
    except ValueError:
        print(f"Error: Invalid date format '{receipt_date}'. Use YYYY-MM-DD.")
        sys.exit(1)

    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)

    if date > today:
        print(f"Error: '{receipt_date}' is in the future. Use the date the notice was received.")
        sys.exit(1)

    if fine_type == "administrative" and date < ADMIN_TRACK_START:
        print("Error: the administrative track started on 2026-02-08, so a notice received before that is not on it.")
        print("       Use --type traffic, and check the track printed on the notice.")
        sys.exit(1)

    cancel_window = PARKING_CANCEL_DAYS if fine_type == "parking" else TRAFFIC_CANCEL_DAYS
    # All three tracks share 30/90; the labels and the available remedies differ.
    appeal_deadline = last_day(date, cancel_window)
    court_deadline = last_day(date, COURT_HEARING_DAYS)
    surcharge_deadline = last_day(date, SURCHARGE_STARTS_DAYS)

    arar_recess = arar_last_day_with_recess(date, COURT_HEARING_DAYS)

    days_to_appeal = (appeal_deadline - today).days
    days_to_court = (court_deadline - today).days
    days_to_surcharge = (surcharge_deadline - today).days

    return {
        "receipt_date": date.strftime("%Y-%m-%d"),
        "fine_type": fine_type,
        "appeal_deadline": appeal_deadline.strftime("%Y-%m-%d"),
        "days_remaining_appeal": max(days_to_appeal, 0),
        "can_appeal": days_to_appeal >= 0,
        # Kept for backwards compatibility with earlier CLI consumers.
        "late_payment_deadline": court_deadline.strftime("%Y-%m-%d"),
        "days_remaining_late": max(days_to_court, 0),
        "court_hearing_deadline": court_deadline.strftime("%Y-%m-%d"),
        "days_remaining_court": max(days_to_court, 0),
        "surcharge_deadline": surcharge_deadline.strftime("%Y-%m-%d"),
        "days_until_surcharge": max(days_to_surcharge, 0),
        "surcharge_started": days_to_surcharge < 0,
        # Administrative track only: the arar date when recess days are not counted.
        "arar_deadline_with_recess": arar_recess.strftime("%Y-%m-%d"),
        "arar_open_with_recess": arar_recess >= today,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Calculate Israeli fine appeal deadlines"
    )
    parser.add_argument(
        "--date",
        required=True,
        help=(
            "Date the notice was served (YYYY-MM-DD). Registered mail counts as served 15 days "
            "after mailing, or on arrival if earlier. For a ticket left on the vehicle and not "
            "paid, use the date of the new notice to the owner"
        ),
    )
    parser.add_argument(
        "--type",
        required=True,
        choices=["parking", "traffic", "administrative"],
        help=(
            "parking (municipal) or traffic (police/camera) = criminal track: 30-day "
            "bakasha le-bitul, 90-day bakasha le-hishafet. administrative = Administrative "
            "Traffic Violations Law track: 30-day hasagah (90 if the ground is that you did not commit the violation), "
            "90-day arar to the traffic tribunal, and NO request to be tried. Which track "
            "applies is decided by the OFFENCE date, not today's date. A municipal parking "
            "ticket is always on the criminal track."
        ),
    )

    args = parser.parse_args()
    result = calculate_deadline(args.date, args.type)

    fine_label = {
        "parking": "Parking fine",
        "traffic": "Traffic fine",
        "administrative": "Administrative traffic violation",
    }[result["fine_type"]]
    admin = result["fine_type"] == "administrative"

    court = result["court_hearing_deadline"]
    recess = result["arar_deadline_with_recess"]
    recess_matters = admin and recess != court
    pad = " " * 26
    transfer = (
        "transferring a municipal ticket to the driver: check the last payment date on it, "
        "the city may close earlier"
    )

    print(f"\n{'='*50}")
    print(f"  {fine_label} Appeal Deadline Calculator")
    print(f"{'='*50}")
    print("  General information, not a decision about your case. Check the dates on the notice.")
    print(f"  Receipt date:           {result['receipt_date']} (the date of service)")
    print(f"{pad}registered mail: 15 days after mailing, or on arrival if earlier")
    print(f"{pad}ticket left on the vehicle and not paid: the days run from the new notice to the owner")
    if admin:
        print(f"  Hasagah deadline:       {result['appeal_deadline']} (30 days, s.8(a))")
        print(f"{pad}{court} (90 days) if the ground is that you did not commit the violation (s.27B)")
        print(f"{pad}car taken without your knowledge and consent: file within 30 days to be safe")
        print(f"{pad}{transfer}")
        print(f"  Arar deadline:          {court} (to the traffic tribunal, 90 days, s.19(b))")
        if recess_matters:
            print(f"{pad}{recess} if the tribunal's summer recess, 21 July to 5 September, is not")
            print(f"{pad}counted (tribunal regulations 30, 32). Aim for the earlier date.")
            print(f"{pad}Do not extend the hasagah or payment dates this way")
        print(f"{pad}if you filed a hasagah: 30 days from service of the decision, NOT the date above")
        print("  Note:                   there is NO bakasha le-hishafet on this track")
    else:
        print(f"  Cancellation deadline:  {result['appeal_deadline']} (bakasha le-bitul, 30 days)")
        print(f"{pad}{court} (90 days) only if someone else drove or parked and you prove who")
        print(f"{pad}{transfer}")
        print(f"  Court-hearing deadline: {court} (bakasha le-hishafet, 90 days)")
        print(f"{pad}if you filed a cancellation request in time: only 30 days from service of the refusal, NOT the date above")
        if result["fine_type"] == "parking":
            print("  Track:                  these dates are for a ticket from a municipal inspector. If a police officer")
            print(f"{pad}issued it and the notice says hasagah / arar, run again with --type administrative")
        if result["fine_type"] == "traffic":
            print("  Track:                  these dates are for the criminal track. If the notice says")
            print(f"{pad}hasagah / arar, run again with --type administrative")
    print(f"  Late-payment addition:  can start after {result['surcharge_deadline']} (check the notice for the amount)")
    if admin:
        print(f"{pad}30% of the unpaid part, plus interest. Hasagah refused: after 30 days from the day the decision was given, even before day 90 (s.8(c))")
        print(f"{pad}arar filed: after 30 days from the day of the final decision instead,")
        print(f"{pad}unless the tribunal or court orders another period or conditions, which may include")
        print(f"{pad}the late-payment addition on a deferred sum (s.19(d))")
    else:
        print(f"{pad}not if you asked to be tried in time (s.229(b))")
        print(f"{pad}30% of the unpaid part, plus interest; a refused cancellation request does not prevent it (s.229(d))")
    print("  Rest days:              a last day on Saturday is moved to Sunday. Holidays are NOT checked:")
    print(f"{pad}if a date above is a statutory rest day, the window runs to the next day that is not")

    first = "HASAGAH" if admin else "CANCELLATION"
    if result["can_appeal"]:
        print(f"  Status:                 WITHIN 30-DAY {first} WINDOW")
        print(f"  Time left:              {days_text(result['days_remaining_appeal'])}")
    elif not result["surcharge_started"]:
        second = "arar" if admin else "request to be tried"
        filed = "hasagah" if admin else "cancellation request"
        print(f"  Status:                 {first} WINDOW EXPIRED, {second} window still open")
        print(f"  Time left:              {days_text(result['days_remaining_court'])} (only if no {filed} was filed)")
        ground = "the ground is that you did not commit the violation (s.27B)" if admin else "someone else drove or parked and you prove who"
        print(f"  Exception:              {first} still open to {court} if {ground}")
        print(f"{pad}{transfer}")
    else:
        print("  Status:                 LATE-PAYMENT ADDITION MAY HAVE STARTED")
        if result["fine_type"] == "parking":
            print("  Action:                 Check the real balance on the notice or with the municipality,")
        else:
            print("  Action:                 Check the real balance on the notice, with the issuing municipality")
            print(f"{pad}(municipal ticket) or the Fines Collection Center (police fine),")
        print(f"{pad}(may not apply if you filed in time, see above).")
        if admin:
            if result["arar_open_with_recess"]:
                print(f"  Arar may still be open: to {recess}, because recess days are not counted. File now")
            print(f"  Hasagah refused:        (if filed in time) arar still open for 30 days from service of the decision, even after {court}")
            print("  Late remedies:          late hasagah, to the same authority, if reasons beyond your control prevented filing and it is")
            print(f"{pad}filed as soon as they ended (s.8(b)), or a written request to the tribunal with an")
            print(f"{pad}affidavit to extend the arar deadline (s.19(c))")
        else:
            print(f"  Cancellation refused:   (if filed in time) request to be tried still open for 30 days from service of the refusal, even after {court}")
            print("  Late remedies:          if reasons beyond your control prevented filing and you file as soon as they ended:")
            print(f"{pad}late cancellation request, to the authority on the ticket (s.229(e))")
            print(f"{pad}late request to be tried, to the COURT, not the authority; the court may also")
            print(f"{pad}accept other special reasons (s.230)")

    print(f"{'='*50}\n")


if __name__ == "__main__":
    main()
