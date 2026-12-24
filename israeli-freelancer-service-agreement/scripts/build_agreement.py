#!/usr/bin/env python3
"""Assemble a Hebrew Israeli freelancer service agreement (הסכם למתן שירותים) skeleton.

This builds a structured, RTL-ready draft from a small set of parameters. It does NOT
provide legal advice and is NOT a substitute for a lawyer: it produces a starting draft
that the freelancer (and ideally a lawyer) should review and adapt.

The clause order follows standard Israeli service-agreement practice:
  preamble, definitions, scope & acceptance, term & termination, consideration & payment,
  taxes/VAT/withholding & invoicing, independent-contractor framing (intended relationship),
  IP ownership + moral rights, confidentiality, data protection (optional),
  defects/set-off limits/lien, liability & indemnity, insurance, general, signatures, Annex A.

Flags:
  --provider / --provider-id / --client / --client-id   parties
  --services                                            scope summary
  --fee                                                 amount in NIS (0 is allowed)
  --vat murshe|patur                                    drives the VAT wording
  --payment-net N                                       שוטף+N; 0 is allowed and means שוטף+0
  --recurring                                           renders the fee as a monthly amount; term open-ended,
                                                        rights pass month by month as each month is paid
  --ip assign|license                                   copyright: assign to the client on payment (default) or
                                                        keep it and grant the client a written licence
  --personal-data                                       adds the data-protection clause
  --foreign-client                                      client is not an Israeli-registered business:
                                                        drops the payment-law framing and the withholding clause,
                                                        VAT rate left to a CPA
  --inventions provider|client                          who owns inventions made in the services (default: provider,
                                                        the Patents Law default for a non-employee)
  --setoff                                              adds the reclassification set-off clause (CLIENT-protective,
                                                        off by default; include only if the client insists)
  --example                                             fill every field with sample values
  --out FILE                                            write to FILE (works with --example)

Usage:
  python3 build_agreement.py --example
  python3 build_agreement.py --provider "ישראל ישראלי" --provider-id 000000000 \
      --client "חברת לקוח בעמ" --client-id 510000000 \
      --services "עיצוב גרפי וניהול מותג" --fee 8000 --vat murshe \
      --payment-net 30 --recurring --personal-data --out agreement.md
"""

import argparse
import math
import sys
from datetime import date

PAYMENT_DEFAULT_NET = 30  # days; the contract should state an explicit term. See references/legal-reference.md
OSEK_PATUR_CEILING_2026 = 122833  # NIS annual turnover; see references/legal-reference.md section 4
ALLOCATION_THRESHOLD = 5000  # NIS before VAT, tax invoices from 1.6.2026 (חשבוניות ישראל)


def build(p):
    today = date.today().strftime("%d/%m/%Y")
    foreign = getattr(p, "foreign_client", False)
    if foreign and p.vat == "murshe":
        vat_line = ("התמורה נקובה ללא מע\"מ. שיעור המע\"מ שיחול (לרבות האפשרות לשיעור אפס לפי סעיף 30(א)(5) לחוק מס ערך מוסף "
                    "בשירות לתושב חוץ) ייקבע לאחר בדיקה של רואה החשבון של נותן השירות, וכל מע\"מ שיחול יתווסף לתמורה.")
    elif p.vat == "murshe":
        vat_line = ("התמורה נקובה ללא מע\"מ. לתמורה יתווסף מע\"מ כדין (18% נכון ל-2026) כנגד חשבונית מס, שתוצא במועד הקבוע בדין. "
                    "מוסכם במפורש כי המחיר אינו כולל מע\"מ. "
                    f"ככל שנדרש לפי דין (חשבונית מס לעוסק בסכום העולה על {ALLOCATION_THRESHOLD:,} ש\"ח לפני מע\"מ), תישא החשבונית מספר הקצאה מרשות המסים.")
    else:
        vat_line = ("נותן השירות הוא עוסק פטור ואינו גובה מע\"מ, וימסור קבלה כדין לאחר קבלת התשלום. "
                    "אם נותן השירות יירשם כעוסק מורשה מכל סיבה, לרבות חציית תקרת העוסק הפטור, יתווסף מע\"מ כדין לכל תשלום שחלה עליו חובת מע\"מ, גם אם החובה נוצרה לפני הרישום.")

    # Must be an explicit None check: --payment-net 0 is a documented, recommended
    # option (שוטף+0) and a falsy test would silently rewrite it to the default.
    net = PAYMENT_DEFAULT_NET if p.payment_net is None else p.payment_net
    # Whole amounts print as 8,000; anything else keeps the agorot instead of being rounded.
    fee_text = f"{p.fee:,.0f}" if p.fee == int(p.fee) else f"{p.fee:,.2f}"
    recurring_suffix = " לחודש" if p.recurring else ""
    # A retainer has no single "full payment", so rights pass month by month.
    paid = "מלוא התמורה בעד החודש שבו נמסרו" if p.recurring else "מלוא התמורה"
    licence = getattr(p, "ip", "assign") == "license"
    term = ("ויימשך עד שיסתיים בהודעה לפי סעיף זה" if p.recurring else "ויימשך עד השלמת השירותים, אלא אם הסתיים קודם לכן")
    sections = []
    due = "עד תום החודש" if net == 0 else f"לא יאוחר מ-{net} ימים מתום החודש"
    # Israeli withholding does not fit a client with no Israeli registration.
    withholding = "" if foreign else ("\nניכוי מס במקור: ככל שהלקוח חייב בניכוי מס במקור, ינוכה המס כדין, לפי הפטור או השיעור המופחת שבאישור התקף שימסור נותן השירות יחד עם אישור ניהול ספרים, ובהיעדר אישורים כאמור לפי השיעור הקבוע בדין. נותן השירות אחראי למסור אישורים אלה.")
    delivery = "שיסכימו עליה הצדדים בכתב" if foreign else "מהדרכים הקבועות בחוק"
    if foreign:
        payment_line = (f"התשלום יבוצע בתנאי שוטף + {net}, כלומר {due} שבו הומצא החשבון ללקוח. "
                        "הלקוח אינו עסק רשום בישראל, ולכן חוק מוסר תשלומים לספקים אינו חל, ומועד זה מחייב כתנאי חוזי בלבד.")
        law_remedy = ""
    else:
        payment_line = (f"התשלום יבוצע בתנאי שוטף + {net}, כלומר {due} שבו הומצא החשבון ללקוח, "
                        "וזאת כתנאי מפורש. ככל שחוק מוסר תשלומים לספקים, התשע\"ז-2017 חל על ההתקשרות וקובע מועד מוקדם יותר שאין להתנות עליו, יחול המועד שבחוק.")
        law_remedy = ", ומבלי לגרוע מכל סעד לפי חוק מוסר תשלומים לספקים, ככל שהוא חל"

    sections.append(f"""# הסכם למתן שירותים

**טיוטה אוטומטית שהופקה בכלי עזר, ללא מעורבות או בדיקה של עורך דין. אין לחתום עליה לפני בדיקה של עורך דין.**

נחתם ביום {today}

**בין:**
{p.provider}{f', ת.ז./ע.מ. {p.provider_id}' if p.provider_id else ''} (להלן: "**נותן השירות**")

**לבין:**
{p.client}{f', ח.פ./ע.מ. {p.client_id}' if p.client_id else ''} (להלן: "**הלקוח**")

**הואיל** ונותן השירות הוא עוסק עצמאי המנהל עסק עצמאי ומספק שירותי {p.services};
**והואיל** והלקוח מעוניין לקבל מנותן השירות את השירותים, ונותן השירות מסכים לספקם כעוסק עצמאי הרשאי לתת שירות גם ללקוחות נוספים, ולא במסגרת יחסי עובד-מעביד;

**לפיכך הוסכם והותנה בין הצדדים כדלקמן:**""")

    sections.append("""## מבוא והגדרות
המבוא להסכם זה והנספחים לו מהווים חלק בלתי נפרד ממנו. כותרות הסעיפים נועדו לנוחות בלבד.
"השירותים" הם השירותים המפורטים בסעיף השירותים ובנספח א'. "התוצרים" הם תוצרי העבודה שנמסרים ללקוח.
"חשבון" הוא דרישת תשלום בכתב של נותן השירות, לרבות חשבון עסקה. אין צורך בחשבונית מס או בקבלה כדי שמועד התשלום יתחיל להימנות.""")

    sections.append(f"""## השירותים, היקף ומסירה
נותן השירות יספק ללקוח את השירותים הבאים: {p.services}.
היקף השירותים, אבני הדרך, התוצרים, מספר סבבי התיקונים ולוח הזמנים יפורטו בנספח א' (תיאור עבודה / SOW).
מסירה ואישור קבלה: הלקוח יבדוק כל תוצר ויעביר הערות בכתב בתוך 7 ימי עסקים. אם לא נמסרו הערות במועד, יראו את התוצר כמאושר.
נותן השירות יספק את השירותים במקצועיות ובהתאם לכל דין.""")

    sections.append(f"""## תקופת ההתקשרות וסיומה
ההסכם ייכנס לתוקף במועד חתימתו {term}.
כל צד רשאי לסיים את ההתקשרות בהודעה מוקדמת בכתב של 30 יום מראש; כל צד רשאי לסיים מיידית בשל הפרה יסודית שלא תוקנה בתוך 14 יום.
תשלום עבור עבודה שבוצעה: עם סיום ההתקשרות מכל סיבה, ישלם הלקוח לנותן השירות את התמורה עבור כל השירותים והתוצרים שסופקו או שהושלמו עד מועד הסיום, באופן יחסי, וכן הוצאות שאושרו מראש.
בפרויקט במחיר קבוע שבוטל לאחר תחילת העבודה, ישולם לנותן השירות לפי שיעור ההתקדמות בפועל, ולא פחות מדמי ביטול שייקבעו בנספח א'.""")

    sections.append(f"""## התמורה, מע\"מ{' וחשבונית' if foreign else ', חשבונית וניכוי מס'}
בתמורה לשירותים ישלם הלקוח לנותן השירות סך של {fee_text} ש\"ח{recurring_suffix}.
{vat_line}
{payment_line}
המצאת החשבון תיעשה בדואר אלקטרוני לכתובת שתימסר בנספח א', עם אישור מסירה, או בכל דרך אחרת {delivery}.
בדיקת החשבון: הלקוח רשאי להחזיר חשבון שחסר בו פרט מהותי, ובלבד שיפרט בכתב את הליקויים ויעשה זאת בתוך 23 ימי עסקים ממועד ההמצאה. סכום שאינו שנוי במחלוקת ישולם במועדו, ואין בתקופת הבדיקה כדי לדחות את מועד התשלום של חשבון שלא הוחזר. לא הוחזר החשבון במועד ובאופן זה, יראו אותו כשלם ומאושר לתשלום.
איחור בתשלום יישא ריבית שקלית, ובחלוף 30 ימים מהמועד שנקבע לתשלום גם דמי פיגורים, בשיעורים שנקבעו לפי חוק פסיקת ריבית והצמדה, התשכ\"א-1961, עד התשלום בפועל, וזאת כתנאי חוזי מוסכם בין הצדדים{law_remedy}. נותן השירות רשאי להשהות את מתן השירות כל עוד התמורה לא שולמה במועד.{withholding}""")

    status = """## מעמד עצמאי וכוונת הצדדים
כוונת הצדדים היא להתקשרות מסחרית בין עסקים, ולא יחסי עובד-מעביד.
נותן השירות נושא באופן בלעדי בכל תשלומי המס, ביטוח לאומי, מס בריאות וההפרשות הפנסיוניות החלים עליו.
נותן השירות אינו מחויב לעבוד במקום או בשעות שקובע הלקוח, רשאי לתת שירות ללקוחות נוספים, ורשאי להשתמש בכליו שלו. אין בלעדיות.
נותן השירות רשאי להיעזר בקבלני משנה לביצוע השירותים, בכפוף לאחריותו לתוצאה ולשמירת הסודיות (היעדר דרישת ביצוע אישי תומך במעמד העצמאי)."""
    if getattr(p, "setoff", False):
        status += """
קיזוז במקרה של סיווג מחדש: אם על אף כוונת הצדדים תקבע ערכאה מוסמכת כי התקיימו יחסי עובד-מעביד, תושווה התמורה ששולמה לעלות המעסיק לפי השכר החלופי שיוכיח הלקוח, לרבות זכויות סוציאליות ודמי ביטוח לאומי. הזכויות הכספיות שייפסקו ישולמו עד גובה הסכום שבו עלות זו עולה על התמורה, ואם אינה עולה עליה לא ייוותרו זכויות כספיות לתשלום, והכול בגבולות שנקבעו בפסיקה. מובהר כי סעיף זה הוא לטובת הלקוח, שבית הדין אינו מחויב לכבדו, וכי אין בו כדי לוותר על זכויות קוגנטיות מכוח דין."""
    sections.append(status)

    if getattr(p, "inventions", "provider") == "client":
        inventions_line = ("אמצאות: אמצאות שנוצרו במסגרת השירותים יועברו ללקוח עם קבלת " + paid + " (חוק הפטנטים, התשכ\"ז-1967 "
                           "מקנה למעביד אמצאת שירות של עובד בלבד, ולכן ההעברה נעשית כאן בהסכמה מפורשת). נותן השירות יחתום על "
                           "מסמכים סבירים הנדרשים לרישומן, על חשבון הלקוח.")
    else:
        # With --ip license the invention licence must not be wider than the copyright licence.
        scope = ("באמצאות אלה, ככל שהן גלומות בתוצרים ורק לשימוש בתוצרים בגבולות הרישיון בזכויות היוצרים שבסעיף זה. "
                 "אין בכך כדי להרחיב את הרישיון בזכויות היוצרים."
                 if licence else
                 "לשימוש, לפיתוח ולמסחור של התוצרים ושל גרסאות נגזרות מהם.")
        inventions_line = ("אמצאות: אמצאות שנוצרו במסגרת השירותים נותרות בבעלות נותן השירות (חוק הפטנטים, התשכ\"ז-1967 מקנה למעביד "
                           "אמצאת שירות של עובד בלבד). בכפוף לתשלום " + paid + ", מעניק נותן השירות ללקוח רישיון לא בלעדי, בלתי חוזר, לצמיתות "
                           "וללא תמלוגים, הניתן להעברה יחד עם עסקי הלקוח, " + scope + " "
                           "כל העברה של אמצאה או מתן בלעדיות תיעשה במסמך נפרד בכתב.")
    if licence:
        copyright_line = ("זכויות היוצרים וכל זכות קניין רוחני אחרת בתוצרים, למעט אמצאות, נותרות בבעלות נותן השירות. עם קבלת " + paid + " "
                          "מעניק נותן השירות ללקוח רישיון לא בלעדי, לצמיתות וללא תמלוגים להשתמש בתוצרים בעסקו, לרבות התאמתם לצרכיו. "
                          "העברת הרישיון לאחר, למעט יחד עם עסקי הלקוח, ומתן רישיון בלעדי יחייבו הסכמה בכתב. דין האמצאות נקבע בסעיף האמצאות להלן.")
        handover = "של התוצרים, לשימוש במסגרת הרישיון"
    else:
        copyright_line = ("זכויות היוצרים (הזכויות הכלכליות) וכל זכות קניין רוחני אחרת בתוצרים שנוצרו עבור הלקוח, למעט אמצאות, יועברו ללקוח עם קבלת " + paid + ". "
                          "דין האמצאות נקבע בסעיף האמצאות להלן, ואין בכך כדי לגרוע מהעברת זכויות היוצרים בקוד ובתוצרים המגלמים אמצאה. "
                          "עד לתשלום מלא, הזכויות נותרות בידי נותן השירות. העברה זו נעשית במסמך בכתב כנדרש בדין.")
        handover = "של התוצרים שהועברו"
    sections.append(f"""## קניין רוחני וזכות מוסרית
{copyright_line}
ברירת המחדל בחוק זכות יוצרים, התשס\"ח-2007 ליצירה מוזמנת היא שהבעלות נותרת ביוצר, אלא אם הוסכם אחרת במפורש או במשתמע; בדיוקן או בצילום של אירוע משפחתי או אירוע פרטי אחר הבעלים הראשון הוא המזמין, וביצירה שהזמינה המדינה הבעלים הראשון הוא המדינה, אלא אם הוסכם אחרת. לפי חוק העיצובים, התשע\"ז-2017, הבעלים הראשון של עיצוב שהוזמן הוא המזמין, אלא אם הוסכם אחרת. הצדדים מסכימים כי הסדר הבעלות הקבוע בהסכם זה הוא ההסדר המלא והבלעדי ביניהם, וכי לא תישמע טענה להעברה או לשמירה של זכויות מכללא מעבר לאמור בו.
זכות מוסרית: הזכות המוסרית של היוצר (ייחוס ושלמות היצירה) היא אישית ואינה ניתנת להעברה. מובהר כי לפי הדין אין זכות מוסרית בתוכנת מחשב. ככל שהתוצרים כוללים יצירה שחלה עליה זכות מוסרית, נותן השירות מסכים מראש לביצוע התאמות, עריכה, שינויי פורמט ושילוב התוצרים במוצרי הלקוח, ואלה ייחשבו סבירים בנסיבות העניין; הסדר קרדיט וייחוס ייקבע בנספח א'.
{inventions_line}
מסירת קוד מקור וחומרי עבודה: עם קבלת {paid} ימסור נותן השירות ללקוח את קבצי המקור ואת חומרי העבודה {handover}, בפורמט שיוגדר בנספח א', ויפרט את רכיבי הצד השלישי והקוד הפתוח ואת הרישיונות החלים עליהם.
נותן השירות שומר לעצמו זכויות בכלים, בידע ובשיטות הכלליים שהיו לו מראש. רכיבי צד שלישי וקוד פתוח יימסרו ברישיון בלבד, ולא יועברו בבעלות, ויפורטו בנספח.
תיק עבודות: נותן השירות רשאי להציג את התוצרים בתיק עבודותיו לאחר שהלקוח פרסם אותם, בכפוף לחובת הסודיות.""")

    sections.append("""## סודיות
כל צד ישמור בסודיות כל מידע סודי של הצד האחר, ולא יעשה בו שימוש אלא לצורך ההסכם. מידע סודי אינו כולל מידע שהוא נחלת הכלל או מידע שהיה בידי המקבל לפני שנמסר לו. מותר לגלות מידע סודי ליועצים מקצועיים החייבים בסודיות, וככל שהדין מחייב. חובת הסודיות תעמוד בתוקפה גם לאחר סיום ההתקשרות.
הגבלת עיסוק תוגבל להגנה על סוד מסחרי ולאי-פנייה יזומה ללקוחות של הלקוח שנותן השירות הכיר במסגרת השירותים, בתקופת ההסכם ובמשך מספר החודשים שנקבע בנספח א' לאחריה, ולא תהווה איסור תחרות גורף.""")

    if getattr(p, "personal_data", False):
        sections.append("""## הגנת הפרטיות ואבטחת מידע
ככל שנותן השירות מעבד מידע אישי מטעם הלקוח, הוא יפעל כמחזיק/מעבד מטעמו בלבד, ינקוט אמצעי אבטחת מידע סבירים, לא יעשה במידע שימוש החורג מההסכם, יודיע ללקוח על אירוע אבטחה ללא דיחוי, וימחק או יחזיר את המידע בתום ההתקשרות, בהתאם לחוק הגנת הפרטיות ותיקון 13 לו.""")

    sections.append("""## ליקויים, תיקונם והגבלת קיזוז
על הסכם זה חלות הוראות חוק חוזה קבלנות, התשל\"ד-1974, ככל שלא נקבע בו אחרת.
הודעה על ליקוי: הלקוח יודיע לנותן השירות בכתב על כל ליקוי בתוך זמן סביר מרגע שגילה אותו או שהיה עליו לגלותו, ויעניק לו הזדמנות נאותה לתקנו.
תיקון: נותן השירות יתקן ליקוי בר-תיקון בתוך 14 ימי עסקים ממועד ההודעה, או בתוך פרק זמן אחר שיוסכם בכתב.
הגבלת קיזוז: לא יקזז הלקוח סכום כלשהו מהתמורה ולא יבצע תיקון על חשבון נותן השירות, אלא לאחר שמסר הודעה כאמור, חלף מועד התיקון, ופירט בכתב את הליקוי ואת אופן חישוב ירידת הערך הנטענת. סכום הקיזוז המצטבר לא יעלה על התמורה ששולמה בפועל בעד התוצר שבו נמצא הליקוי. מחלוקת בעניין ליקוי תתברר תחילה בהודעה בכתב ובפגישה בין הצדדים בתוך 7 ימי עסקים, ואם לא הוסדרה, לפי סעיף סמכות השיפוט בהסכם זה, ולא בדרך של עשיית דין עצמית. החלק מהתמורה שאינו שנוי במחלוקת ישולם במועדו.
זכות עיכבון: לנותן השירות תעמוד זכות עיכבון על נכסים וחומרים שמסר לו הלקוח לצורך ביצוע השירותים, להבטחת סכומים המגיעים לו לפי הסכם זה. אין באמור בסעיפי המסירה או השבת החומרים כדי לוותר על זכות זו.

## אחריות, שיפוי וביטוח
נותן השירות יתקן על חשבונו ליקויים שנבעו מרשלנותו, תוך זמן סביר.
אחריותו הכוללת של נותן השירות לא תעלה על התמורה ששולמה בפועל ב-12 החודשים שקדמו לאירוע, למעט במקרים של זדון, הפרת סודיות או הפרת קניין רוחני.
הלקוח ישפה את נותן השירות בגין תביעות הנובעות מחומרים שהלקוח סיפק או משימוש של הלקוח בתוצרים בניגוד להסכם. השיפוי כפוף להודעה ולשיתוף פעולה.
אם נדרש בנספח א', יחזיק נותן השירות בביטוח אחריות מקצועית בהיקף שיוסכם.""")

    sections.append("""## שונות
הסכם זה משקף את מלוא ההסכמות בין הצדדים. כל שינוי ייעשה בכתב ובחתימת שני הצדדים.
כוח עליון: שירות מילואים, צווי חירום, מחלה ואירועים דומים שאינם בשליטת צד ידחו את המועדים שלו למשך האירוע ולא ייחשבו הפרה, ובלבד שיודיע עליהם בהקדם. אין בכך לדחות תשלום על עבודה שכבר נמסרה.
על ההסכם יחולו דיני מדינת ישראל. סמכות השיפוט תהיה לבתי המשפט המוסמכים במחוז שנקבע בנספח א'; מחלוקות בדבר סיווג ההעסקה נתונות לבית הדין לעבודה על פי דין.""")

    sections.append("""## חתימות

| נותן השירות | הלקוח |
|---|---|
| שם: ____________ | שם: ____________ |
| חתימה: ____________ | חתימה: ____________ |
| תאריך: ____________ | תאריך: ____________ |

## נספח א': פרטי העבודה (יש למלא לפני החתימה)

- התוצרים ואבני הדרך: ____________
- לוח הזמנים: ____________
- מספר סבבי התיקונים: ____________
- דמי ביטול מינימליים: ____________
- כתובת דואר אלקטרוני לחשבונות: ____________
- פורמט קבצי המקור: ____________
- קרדיט וייחוס: ____________
- רכיבי צד שלישי וקוד פתוח: ____________
- ביטוח אחריות מקצועית, אם נדרש: ____________
- מספר חודשי אי-הפנייה ללקוחות לאחר סיום ההסכם: ____________
- מחוז השיפוט: ____________

---
*טיוטה זו נוצרה ככלי עזר ואינה מהווה ייעוץ משפטי.*""")

    return "\n\n".join(sections)


EXAMPLE = argparse.Namespace(
    provider="ישראל ישראלי", provider_id="000000000",
    client='חברת לקוח בעמ', client_id="510000000",
    services="עיצוב גרפי וניהול מותג", fee=8000, vat="murshe",
    payment_net=30, recurring=False, personal_data=False, foreign_client=False, setoff=False,
    inventions="provider", ip="assign", out=None,
)


def main():
    ap = argparse.ArgumentParser(description="Build an Israeli freelancer service agreement skeleton")
    ap.add_argument("--provider"); ap.add_argument("--provider-id", dest="provider_id")
    ap.add_argument("--client"); ap.add_argument("--client-id", dest="client_id")
    ap.add_argument("--services")
    ap.add_argument("--fee", type=float)
    ap.add_argument("--vat", choices=["murshe", "patur"], default="murshe")
    ap.add_argument("--payment-net", dest="payment_net", type=int, default=PAYMENT_DEFAULT_NET,
                    help="שוטף+N payment term counted from month end; 0 is valid (שוטף+0)")
    ap.add_argument("--recurring", action="store_true",
                    help="Render the fee as a monthly amount (retainer) rather than a one-off")
    ap.add_argument("--personal-data", dest="personal_data", action="store_true",
                    help="Include a data-protection clause (use when the freelancer processes the client's personal data)")
    ap.add_argument("--foreign-client", dest="foreign_client", action="store_true",
                    help="Client is not an Israeli-registered business: no payment-law framing or withholding clause, VAT rate left to a CPA")
    ap.add_argument("--ip", choices=["assign", "license"], default="assign",
                    help="Copyright: assign to the client on payment (default) or keep it and grant a written licence")
    ap.add_argument("--inventions", choices=["provider", "client"], default="provider",
                    help="Who owns inventions made in the services (default provider: Patents Law s.132 covers employees only)")
    ap.add_argument("--setoff", action="store_true",
                    help="Add the reclassification set-off clause (protects the CLIENT; off by default)")
    ap.add_argument("--out")
    ap.add_argument("--example", action="store_true")
    a = ap.parse_args()

    if a.example:
        # Sample values fill the parties/fee, but explicit flags passed alongside
        # --example (--out, --vat, the boolean clause switches) are kept.
        given = a
        a = argparse.Namespace(**vars(EXAMPLE))
        a.out = given.out
        a.vat = given.vat
        a.payment_net = given.payment_net
        a.inventions = given.inventions
        a.ip = given.ip
        for flag in ("recurring", "personal_data", "foreign_client", "setoff"):
            if getattr(given, flag):
                setattr(a, flag, True)
    # Explicit None checks: --fee 0 is legitimate (pro bono / placeholder draft)
    # and a truthiness test would reject it as "missing".
    missing = [n for n in ("provider", "client", "services", "fee")
               if getattr(a, n, None) is None]
    if missing:
        print("Missing required fields: " + ", ".join("--" + m for m in missing),
              file=sys.stderr)
        print("Try --example, or pass --provider --client --services --fee.", file=sys.stderr)
        sys.exit(1)

    blank = [n for n in ("provider", "client", "services") if not getattr(a, n).strip()]
    if blank:
        ap.error("empty value for: " + ", ".join("--" + n for n in blank))
    if not math.isfinite(a.fee) or a.fee < 0:
        ap.error("--fee must be a number that is zero or more")
    if round(a.fee, 2) != a.fee:
        ap.error("--fee can have at most two decimal places")
    if a.payment_net < 0:
        ap.error("--payment-net must be zero or more")
    if a.payment_net > 45 and not a.foreign_client:
        print(f"WARNING: שוטף+{a.payment_net} is later than the שוטף+45 statutory date for a business client. It holds only by "
              "express agreement and on the conditions in references/legal-reference.md section 2a. A ministry or "
              "local authority cannot agree to a later date.", file=sys.stderr)

    if a.vat == "patur":
        print("NOTE: some occupations cannot be osek patur whatever the turnover; see references/legal-reference.md "
              "section 4.", file=sys.stderr)
        annual = a.fee * 12 if a.recurring else a.fee
        if annual > OSEK_PATUR_CEILING_2026:
            print(f"WARNING: fee implies at least {annual:,.0f} NIS a year from this client alone, above the "
                  f"{OSEK_PATUR_CEILING_2026:,} NIS osek patur ceiling (2026). The provider will likely have to register "
                  "as osek murshe and add VAT; confirm with a CPA before using --vat patur.", file=sys.stderr)

    if a.ip == "assign":
        print("NOTE: this draft transfers the copyright to the client on payment. To keep it and grant a licence, use --ip license.",
              file=sys.stderr)

    if a.foreign_client:
        print("NOTE: an Israeli judgment may need separate proceedings in the client's country. Consider an advance or deposit, and ask a "
              "lawyer about jurisdiction.", file=sys.stderr)

    doc = build(a)
    if getattr(a, "out", None):
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(doc)
        print(f"Wrote {a.out}")
    else:
        print(doc)


if __name__ == "__main__":
    main()
