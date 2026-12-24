# Domain Coverage Checklist - Israeli Freelancer Service Agreement

Generated: 2026-06-18. Scope: an agent skill that DRAFTS a service/contractor agreement
(הסכם למתן שירותים / הסכם קבלן עצמאי) from the independent service provider's (עצמאי) side
under Israeli law. This is NOT an employment contract. Source URLs with Hebrew slugs are kept
as plain source names here and as full links in `evidence.json` (to avoid breaking automated
checks); ASCII statute/case URLs are linked directly.

## Must cover (core)

- [ ] Employee-vs-contractor distinction + retroactive reclassification risk. Israeli labor
  courts do not treat the contract label as decisive and apply the מבחן מעורב (mixed test), dominated by the
  מבחן ההשתלבות (integration test). A "contractor" can be recognized retroactively as an
  employee (הכרה בדיעבד) and claim severance, pension, vacation, sick days, holidays, הבראה.
  Source: כל-זכות, "קביעת קיומם של יחסי עובד-מעסיק" + "הכרה בדיעבד בזכויות עובד שהועסק כעצמאי".
  Why core: mainly the client's exposure, and possibly rights the freelancer already has. Say so before any declaration is signed.
- [ ] Independent-contractor declaration + "no employer-employee relationship" + restitution/
  set-off clause (הצהרת קבלן עצמאי). The provider declares it bears its own tax/Bituach
  Leumi/pension. Courts give such clauses evidential weight only. If a court later finds employment,
  the credit for the contractor premium follows ע"ע 15868-04-18 כותה נ' עיריית רעננה (2021), with or
  without a set-off clause: see legal-reference section 1. Why core: expected clause, evidence only, and must be presented honestly.
- [ ] Scope of services + consideration & payment terms under חוק מוסר תשלומים לספקים 2017.
  Statutory default when silent: שוטף+45 (no later than 45 days from the end of the month in which the payment demand, חשבון, was delivered);
  late payment carries interest + דמי פיגורים, for a business client only where it had superior power
  in shaping the terms. Source:
  [nevo statute](https://www.nevo.co.il/law_html/law00/144599.htm). Why core: late payment is
  the #1 freelancer pain point; the contract should set an explicit (shorter) term.
- [ ] IP ownership of work product (יצירה מוזמנת). Under חוק זכות יוצרים 2007 the default first
  owner of a commissioned work is the CREATOR (the freelancer), not the client. Critically, that
  default is displaced by agreement "במפורש או במשתמע", express OR IMPLIED, so silence does not
  protect the freelancer and a client can argue implied transfer from the commercial context. The
  allocation must be written down whichever way it goes (`--ip assign` or `--ip license`; month by month in a retainer); an assignment needs a written document.
  Source: [nevo statute](https://www.nevo.co.il/law_html/law00/3953.htm). Why core: clients routinely
  assume they own deliverables by default, and freelancers wrongly assume silence protects them.
  Exceptions: the State is first owner of a work it commissions (סעיף 36), and the client is first owner of a commissioned
  design (סעיף 13 of the Designs Law, 2017), unless agreed otherwise.
- [ ] Tax & invoicing context (עוסק פטור / עוסק מורשה, מע"מ, חשבונית). עוסק פטור turnover cap
  is 122,833 ₪ (2026); VAT rate is 18% (from 1 Jan 2025). The price clause must state whether
  it is +VAT, add VAT from when VAT is due rather than from registration, and count payment from a written payment demand. Source: כל-זכות "עוסק פטור" +
  [כל-זכות, עוסק מורשה](https://www.kolzchut.org.il/he/%D7%A2%D7%95%D7%A1%D7%A7_%D7%9E%D7%95%D7%A8%D7%A9%D7%94). Why core: a wrong VAT
  assumption is a direct financial error in the price clause.
- [ ] Term, termination & notice. Fixed vs at-will, termination for convenience vs breach,
  notice period, effect on accrued fees/work-in-progress. Why core: a complete agreement, and
  an over-long employee-like notice regime is itself a reclassification red flag.
- [ ] Confidentiality (סודיות). Mutual or one-way NDA, survives termination; also anchors the
  legitimate-interest basis for any restraint clause. Why core: standard, expected clause.
- [ ] Withholding tax (ניכוי מס במקור) + certificates. The client may be legally required to withhold
  tax unless the freelancer furnishes a valid אישור ניהול ספרים and ניכוי-מס certificate (a reduced-rate certificate lowers the withholding, it does not remove it). Why core:
  a silent contract means the first payment arrives net of withholding and the freelancer is
  surprised. Source: Income Tax withholding regime (background, not a rate).
- [ ] Moral rights (הזכות המוסרית) handled separately from the IP assignment. They are non-assignable
  under the 2007 Copyright Law; assigning "all rights including moral rights" is partly void. TWO
  carve-outs the draft must respect: COMPUTER SOFTWARE is excluded from moral rights outright, so the
  clause is inert in a developer's contract; and the law provides no general waiver mechanism, only a
  reasonableness defence for the integrity right which expressly weighs that the work was
  commissioned. Draft consent-to-modifications plus attribution, not a blanket waiver. Why core:
  a complete IP transfer is otherwise legally incomplete, and the flagship use case is a developer.
- [ ] The governing statute חוק חוזה קבלנות, תשל"ד-1974. It defines this exact contract type and its
  rules apply by default unless the agreement provides otherwise. The client gets a unilateral
  fee-deduction and self-help remedy for uncured defects; the freelancer gets a lien over client
  property and protection against a defect the client failed to notify in time. Source:
  [nevo statute](https://www.nevo.co.il/law_html/law00/71886.htm). Why core: it is the background law
  of the contract being drafted, and its default client remedy is adverse to the freelancer.
- [ ] Payment-law mechanics beyond the headline default: the per-payer tier table, the interest
  remedy's bargaining-power gate, the non-derogation floor, and the bounced-invoice check period.
  Source: [nevo statute](https://www.nevo.co.il/law_html/law00/144599.htm). Why core: the headline
  שוטף+45 alone produces a contract that overstates the freelancer's statutory protection.
- [ ] Counterparty nationality triage. The payment law's business tier keys off an Israeli-registered
  "עסק", so a foreign (for example Delaware) client not registered as an עוסק in Israel takes the engagement outside the law entirely,
  and the fee clause's 18% VAT line may be wrong because a service to a foreign resident can be
  zero-rated. Why core: Israeli startups routinely contract through a foreign parent, and the skill's
  flagship example is a developer working for a startup.
- [ ] Acceptance / sign-off + effect of termination on accrued fees + kill fee. Deemed-acceptance
  window, revision rounds, pro-rata payment on termination, and a cancellation fee for a fixed-price
  project. Why core: "what is done" and "what am I owed if cancelled" are the top freelancer disputes.

## Should cover (advanced / edge cases)

- [ ] Non-compete / restraint of trade (אי-תחרות). A bare non-compete is generally NOT
  enforceable in Israel; enforced only for a legitimate interest (chiefly a trade secret) and
  reasonable scope/time/geography (case צ'ק פוינט נ' רדגארד, ע"ע 164/99, an employment-contract ruling). Default to a narrow
  trade-secret / non-solicitation clause, limited to clients met through the services and in time. Source:
  [afiklaw case summary](https://he.afiklaw.com/caselaw/2573).
- [ ] Liability cap & indemnity. Cap (e.g. fees paid), carve-outs (willful misconduct, IP
  infringement, confidentiality breach), and a client-side indemnity (client-supplied materials,
  client misuse of deliverables), not a one-way cap that only protects the client.
- [ ] Data protection under Amendment 13 (תיקון 13, in force Aug 2025). When the freelancer processes
  the client's personal data, a processor clause with security obligations and breach notification.
- [ ] Public-body payment default. Government / public-body clients carry their own payment-timing
  tiers under חוק מוסר תשלומים. Ministries and local authorities cannot agree to a later date, a budgeted
  body can on conditions, unless the ministry terms already apply to it (legal-reference 2a). The ministry tier is in fact SHORTER
  (שוטף+30 counted from month end; שוטף+70 for building works) and local authorities run to שוטף+80 for building works. Do not
  assume one term for all public bodies. A corporation at least half held by a local authority and a water and
  sewage company are on the local-authority terms, not the business tier.
- [ ] Professional liability insurance (ביטוח אחריות מקצועית). Often a precondition when serving
  companies/public bodies. Source:
  [bizreviews guide](https://www.bizreviews.co.il/article/professional-liability-insurance-guide).
- [ ] Force majeure (כוח עליון); governing law & jurisdiction (note: classification disputes go
  to the labor courts regardless of a forum clause).
- [ ] Anti-reclassification operational hygiene (guidance, not a clause): own tools, own hours,
  no company email, may serve other clients, no exclusivity, invoice per deliverable.

## Out of scope (explicit, with rationale)

- Employment contracts / employee-benefit drafting - opposite legal regime. Related skill:
  `israeli-employment-contracts` handles it.
- Reviewing a contract the user is about to sign - related skill:
  `israeli-employment-contract-reviewer`.
- Personalized tax filing / computing exact VAT or income-tax liability - requires a licensed
  רואה חשבון; the skill states rates as context only.
- Litigating an existing reclassification claim or computing restitution amounts - labor-court
  work for a lawyer.
- Company formation, shareholder agreements, drafting under non-Israeli governing law, and B2C
  consumer contracts - separate regimes. NOTE the narrowed boundary: identifying that the client is
  a foreign entity, and warning that the payment law and the VAT rate then change, IS in scope and
  is a required Step 1 triage question. Only drafting the foreign-law contract itself is excluded.

## Authoritative sources

- [חוק זכות יוצרים 2007 (nevo)](https://www.nevo.co.il/law_html/law00/3953.htm) - IP default for commissioned works, moral rights.
- [חוק חוזה קבלנות 1974 (nevo)](https://www.nevo.co.il/law_html/law00/71886.htm) - governing statute for the contract type.
- [חוק מוסר תשלומים לספקים 2017 (nevo)](https://www.nevo.co.il/law_html/law00/144599.htm) - payment tiers, interest gate, non-derogation.
- [מע"מ בשיעור אפס לתושב חוץ (KLF)](https://www.klf.co.il/tax-updates/zero-rate-vat-understanding-section-30-a-5-of-the-value-added-tax-law) - zero rate and its Israeli-beneficiary exception.
- [כל-זכות - עוסק מורשה, מע"מ 18%](https://www.kolzchut.org.il/he/%D7%A2%D7%95%D7%A1%D7%A7_%D7%9E%D7%95%D7%A8%D7%A9%D7%94) - current VAT rate.
- [ע"ע 164/99 צ'ק פוינט נ' רדגארד (afiklaw)](https://he.afiklaw.com/caselaw/2573) - non-compete standard.
- כל-זכות - "עוסק פטור", "קביעת קיומם של יחסי עובד-מעסיק", "הכרה בדיעבד" (full links in evidence.json).
