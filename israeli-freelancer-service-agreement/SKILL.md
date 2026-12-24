---
name: israeli-freelancer-service-agreement
description: "Draft a tailored Israeli freelancer service agreement (heskem matan sherutim) between an independent service provider (osek patur or osek murshe) and their client. Covers scope of services, payment terms under the 2017 Prompt Payment to Suppliers Law, an independent-contractor declaration (evidence only, not decisive; courts look at the facts), IP ownership, confidentiality, termination, and indemnity. Use when a freelancer, consultant, designer, or developer needs a written contract before a project, or asks to draft a heskem hitkashrut or contractor agreement. Do NOT use for employment contracts (use israeli-employment-contracts), auditing a contract before signing (use israeli-employment-contract-reviewer), day-to-day invoicing (use israeli-freelancer-ops), or leases (use israeli-rental-agreements)."
license: MIT
compatibility: "Knowledge-only skill, no external tools or network required. Works with Claude Code, Claude.ai, Claude Desktop, Cursor, and other agents. Produces a Hebrew RTL contract draft; legal review by a lawyer is recommended before signing."
---

# Israeli Freelancer Service Agreement

## Legal notice

This is a free information tool operated by an AI model. It explains the law and the procedure and helps you organise your own documents. All of its outputs are produced automatically by an AI model, with no involvement, review, or approval by an advocate. The output is not legal advice and not a legal opinion, but a general explanation and a template only: it does not read the full file of your matter, does not check current case law, and does not examine your specific circumstances. An AI model may err, omit data, or present a wrong conclusion.

Any text this tool drafts is an automatic draft for your personal preparation only. It is not a document prepared by an advocate and must not be relied on as evidence. This tool is not a substitute for advice that takes account of the particular circumstances and needs of each person. Before starting proceedings, signing a document, or filing with an authority or a court, consult an advocate. All use of its output is the user's sole responsibility.


## Problem

Israeli freelancers (עצמאים) routinely start projects on a handshake or a one-line email, then get
burned two ways: a client pays 90 days late and the contract sets no consequence, or, worse, a long engagement ends with
a dispute over whether the "contractor" was really an employee, with severance, pension, and back-benefits
at stake. That claim is the freelancer's and the client is the one who may have to pay. A generic downloaded contract does not
account for Israeli law: the reclassification tests, the default copyright rule that leaves IP with the
freelancer, the statutory payment timing, or the VAT framing. This skill drafts a service agreement
built around exactly those Israeli rules.

## Instructions

This skill drafts a bilateral **service / contractor agreement (הסכם למתן שירותים)** from the
**freelancer's side**. Work through the steps; produce the contract in Hebrew (RTL) because it is
governed by Israeli law and will be read by Israeli parties.

> Always tell the user, once, that this is a drafting aid and not legal advice, and that a lawyer
> should review the agreement before signing. This is especially important when money or IP is
> significant.

### Step 1: Gather the deal facts

Collect the minimum needed to draft:

| Field | Why it matters |
|---|---|
| Provider name + ת.ז./ע.מ., status (עוסק פטור / עוסק מורשה) | Drives the VAT and invoicing clause |
| Client name + ח.פ./ע.מ., business or private | Drives payment-law applicability (the 2017 law applies to business clients) |
| **Is the contracting entity Israeli-registered?** | Decides whether the payment law and the VAT clause apply at all (see below) |
| Services / deliverables | The scope clause and IP clause |
| Fee + structure (fixed, hourly, monthly, milestones) | The consideration clause |
| Payment term wanted (e.g. שוטף+30) | Overrides the statutory default |
| Who keeps the IP | Decides whether to assign or license deliverables |
| Term and notice | Termination clause |

If the user does not know a field, use a sensible default and flag it in a "review these" list at
the end. Never invent the parties' identifying numbers.

**Ask the foreign-entity question before drafting anything else.** Israeli startups routinely
contract through a foreign (often Delaware) parent. If the counterparty is not an Israeli-registered
business, two whole sections of this skill stop applying:

- **The payment law does not apply.** חוק מוסר תשלומים keys its business tier off "עסק", defined in
  סעיף 2 as a מוסד כספי, עוסק מורשה, or עוסק פטור under the VAT Law. A corporation at least half held (capital or votes) by a local
  authority and a water and sewage company are not "עסק": they are paid on the local-authority terms. A foreign entity that is not registered as an עוסק in Israel is none of
  those, so שוטף+45, the interest regime, and the non-derogation rule are all unavailable. Every
  payment protection must then be written into the contract from scratch.
- **The 18% VAT line may be a pricing error.** Under סעיף 30 of חוק מס ערך מוסף, a service supplied
  to a foreign resident can be zero-rated. It is **not automatic**: the benefit is denied where the
  service is in fact also supplied to an Israeli resident in Israel, where the client itself has business or activity in Israel,
  or where it is a company treated as Israeli-resident for income tax. Flag it and route the user to their רואה חשבון rather than picking a rate for them.
- **Collecting abroad may be harder.** An Israeli judgment may need separate proceedings in the client's country. Suggest an
  advance or deposit, and a lawyer's view on jurisdiction.

### Step 2: Decide the independent-contractor framing (the most important step)

Israeli labor courts do not treat the contract's label as decisive and apply the **מבחן מעורב (mixed test)**, dominated
by the **מבחן ההשתלבות (integration test)**: is the freelancer a separate business, or an integrated
part of the client's organization? If it looks like employment, the freelancer can later sue for
**retroactive recognition (הכרה בדיעבד)** and claim severance, pension, vacation, sick days,
holidays, and הבראה. How much is actually paid depends on the fee already received (item 3 below).

Reclassification is mainly the **client's** exposure: it can give the freelancer rights. If the user has
already worked in a relationship that looks like employment, say first that rights may already have accrued,
that claims are subject to limitation periods (התיישנות), and that they should get labour-law advice before
signing any declaration. For a user who wants an independent business relationship, the **real facts** decide, not the
contract wording. So:

1. Include an **independent-contractor declaration** stating the provider runs its own business,
   bears its own tax, Bituach Leumi, and pension, and that the parties intend a commercial, not an
   employment, relationship. Courts give this **evidential weight only** (per ע"ע 300256/98 אורי
   אייזיק) and will apply the integration test to the real facts, so never present the label as
   decisive. Where the tests are evenly balanced, a genuine choice of contractor status may carry some
   weight, and a worker's extreme bad faith can matter in rare cases (legal-reference 1). Genuine choice and good faith also
   count when non-monetary compensation is set. A freelancer who
   turned down an offer of employment should get legal advice before signing.
2. Build in **operational separation** that the contract reflects: own tools, own hours, freedom to
   serve other clients, no company email, no exclusivity, invoicing per deliverable, and an express
   right to use **subcontractors** (no personal-performance requirement, which itself helps the
   contractor case). State only what is true of this engagement.
3. Explain **set-off after reclassification** honestly. Under the National Labour Court ruling in
   ע"ע 15868-04-18 כותה נ' עיריית רעננה (April 2021), if the client proves what it would have paid the
   freelancer as an employee (the שכר חלופי), the full cost of employing them at that wage (social rights
   and employer National Insurance included) is compared with the fee. If the cost is higher, the
   freelancer receives the monetary rights found due, up to that gap, including any shortfall in the wage itself. If it is not, no monetary rights
   remain to be paid. This can happen without any set-off clause. If the client does
   not prove that wage, the rights are calculated on the fee itself, with no credit. Separately, the
   court may award non-monetary compensation, against which the surplus is not credited. A **set-off
   clause protects the client, not the freelancer**: it records the client's position, does not bind
   the court, and cannot waive non-waivable (cogent) labor rights. Leave it out of the
   freelancer's own draft by default (the script adds it only with `--setoff`), and include it only when the client asks for it.

### Step 3: Draft the consideration, payment, VAT, and withholding clause

State the fee and structure, then set an **explicit payment term**. Under חוק מוסר תשלומים לספקים,
התשע"ז-2017, if the contract is silent and the client is a business, the default is **שוטף+45** (no
later than 45 days from the end of the month the payment demand, חשבון, was delivered). A freelancer is better off
naming a shorter term (e.g. שוטף+30 or שוטף+0), and reserve the right to suspend work on non-payment.

Four things about this law that most drafts get wrong. Full tier table and statutory text are in
`references/legal-reference.md`:

1. **Public bodies do not share one term.** Ministries and state authorities pay 45 days from
   invoice delivery, or שוטף+30 when counted from month end (85 days or שוטף+70 for building works), and they have **no** contract-out
   clause. Local authorities, including a corporation at least half held by one and a water and sewage company, are שוטף+45, rising to שוטף+80 for building works. Only the business
   tier and the budgeted-body tier can agree to a later date, each on its own conditions. For a
   budgeted body, first check whether the ministry terms already apply: סעיף 10(א) extends them to these
   bodies one year after the law took effect, unless set otherwise. Look up the payer's tier, and the bodies the law does not cover (legal-reference 2a); do not assume.
2. **The statutory interest is not automatic in B2B.** Under סעיף 4, the interest and דמי פיגורים
   remedy reaches a private-business or budgeted-body client only where that client had **עדיפות בעיצוב תנאי החוזה**
   (superior power in shaping the terms). A freelancer who supplies their own draft may have argued
   themselves out of it. So write interest in as an **express contractual term**, and reference the
   statute only as an additional, non-exclusive remedy.
3. **The law is a floor, with a built-in exception for later payment.** סעיף 7 provides אין להתנות
   על הוראות חוק זה אלא לטובת הספק. But סעיף 3 itself lets a business client agree expressly on another
   date, even a later one, where the engagement's special character requires it or the date is not
   exceptionally unfair. So a term beyond שוטף+45 is not automatically void, and a freelancer who does not want it should propose a shorter one.
4. **A bounced invoice restarts the clock.** Under סעיף 3, if the invoice is missing a material
   detail or the contractual conditions for payment were not met, the client returns it and the
   invoice is treated as never delivered, provided the client itemised the deficiencies. An invoice
   returned after the check period (23 business days for a business client) does not restart the clock;
   legal-reference 2d has the rule. With a business or budgeted-body client, the parties may agree on
   other check-period rules, but only where the engagement's special character requires it or the terms are not exceptionally unfair, so a
   freelancer's own draft should fix the period expressly.

State VAT correctly and unambiguously, because a wrong VAT framing is a direct error in the price:
- **עוסק מורשה**: "the fee is exclusive of VAT; VAT at 18% (as of 2026) will be added against a
  חשבונית מס." Say "exclusive of VAT" explicitly, since a bare number with no "+VAT" wording can be
  read as VAT-inclusive.
- **עוסק פטור**: first check that the profession allows it. Some must register as עוסק מורשה whatever
  the turnover, among them engineers, architects, technicians, translators, bookkeepers, and management,
  organisational, or scientific consultants (תקנה 13 לתקנות מע"מ (רישום)). The regulation also names writing, editing,
  translation, lecturing, teaching and training, for those services only. Whether it applies depends on the provider's main income
  and the type of client (legal-reference 4); confirm with a CPA or the VAT office. If the profession allows it, write: "the
  provider is an עוסק פטור and does not charge VAT; a receipt will be issued." Add
  that if the provider crosses the turnover cap (122,833 ₪ for 2026) and converts to עוסק מורשה, VAT
  is added to every payment on which VAT is due, even if the liability began before the registration.

**What starts the payment clock.** The contract counts from a written payment demand (חשבון), such as a
חשבון עסקה, not from a tax invoice or a receipt. An עוסק פטור issues a receipt after being paid. A tax invoice issued before payment can
bring the VAT forward, so tell an עוסק מורשה to ask their CPA when to issue it.

**Allocation number (מספר הקצאה).** Under the חשבוניות ישראל model, from 1 June 2026 a tax invoice
above 5,000 ₪ before VAT between dealers must carry an allocation number from the Tax Authority, or the
client cannot deduct the input VAT. An עוסק מורשה billing a business client above that amount should
state in the invoicing clause that the invoice will carry one, so a client does not hold payment over it.

Add a **withholding-tax clause (ניכוי מס במקור)**: in Israeli B2B, the client may be legally required
to withhold tax from the payment unless the freelancer hands over a valid **אישור ניהול ספרים** and an
**אישור פטור / שיעור מופחת מניכוי מס במקור**. An exemption certificate removes the withholding; a reduced-rate
certificate only lowers it. State that the provider will furnish these certificates, failing which the client withholds at the statutory rate. Without this clause the freelancer is
blindsided when the first payment arrives net of withholding.

### Step 4: Draft the IP clause

This is the clause clients get wrong. Under חוק זכות יוצרים, התשס"ח-2007 (סעיף 35), the default owner
of a **commissioned work** is the **CREATOR (the freelancer)**, not the client. (Contrast: סעיף 34
gives an employer the copyright in an employee's work; a commissioned portrait, or a photo of a family or other
private event, defaults to the commissioner.) Under סעיף 13 of the Designs Law, 2017, a commissioned **design** (the look of a
product, packaging, graphic symbol or screen display) also defaults to the client, unless agreed otherwise. **State clients are the opposite case:** under סעיף 36 the State is the
first owner of a work it commissions, unless agreed otherwise, so a freelancer working for a ministry
keeps rights only if the contract says so.

**Do not tell the freelancer that silence protects them.** סעיף 35 displaces the creator default
where the parties agreed otherwise **במפורש או במשתמע**, expressly *or by implication*. A client can
and does argue an implied transfer from the commercial context: bespoke work, full payment, source
files handed over, deliverables deployed to customers. So the freelancer who wants to retain anything
must say so in writing. Under סעיף 37 a contract that transfers copyright requires a written document,
but סעיף 35 states no writing requirement for an agreement on who is first owner, so a call when the
work is ordered may still matter.

So decide and draft explicitly:
- If the client should own the deliverables, **expressly assign** the economic rights, typically on
  full payment, or month by month in a retainer.
- If the freelancer is retaining anything, say so expressly. Silence is not retention.
- **Moral rights (הזכות המוסרית)**, attribution and integrity, are personal and non-assignable under
  סעיף 45. Two things follow that most drafts miss. First, **סעיף 45 excludes computer software
  outright**, so for a pure software deliverable there is no moral right to assign, waive, or worry
  about (typefaces are also partly carved out). Second, the Copyright Law provides no general waiver
  mechanism: under סעיף 50 an act touching the integrity right is simply not an infringement where it
  was reasonable in the circumstances, and the court expressly weighs the fact that the work was
  commissioned. So draft **consent to specified modifications plus an attribution arrangement**, not
  a blanket "waiver of moral rights" that the statute does not recognise.
- **Inventions and source code.** The Copyright Law does not cover inventions. Under
  חוק הפטנטים, התשכ"ז-1967, סעיף 132 vests a service invention in the employer only where the
  inventor is an **employee**, so an invention a contractor makes stays with the contractor unless the
  contract assigns it. A startup client will insist on this (investor due diligence checks it), so address inventions expressly, together with delivery of source files and a list of open-source
  components and their licences on full payment (in a retainer, each month's). Decide who owns inventions (`--inventions provider`
  or `client`) instead of leaving it to the general IP assignment. The `provider` default
  keeps the invention with the freelancer and grants the client a non-exclusive, irrevocable,
  perpetual, royalty-free licence covering derivative versions or, with `--ip license`,
  only use of the deliverables within the copyright licence. Where the invention is the startup's
  core technology, expect the client to demand exclusivity or `client`, and negotiate that price.
- The freelancer keeps rights in pre-existing tools, know-how, and general methods, and **third-party
  / open-source components are licensed, not assigned** (the freelancer often cannot transfer them).

### Step 5: Add the scope-protection and standard clauses

- **Displace the חוק חוזה קבלנות defaults deliberately.** This is the statute that actually governs
  the contract being drafted: סעיף 1 defines a חוזה קבלנות as a contract for work or services for
  payment where the contractor is not the client's employee, and סעיף 8 makes its rules apply only
  where the agreement does not provide otherwise. Two of its defaults matter enormously. Under
  סעיף 4, if the freelancer does not cure a defect in reasonable time the client may fix it at the
  freelancer's expense **or unilaterally deduct** the drop in value from the fee. For a defect too
  urgent to wait, the client may repair at the freelancer's expense without prior notice. Bound that: cap any set-off, require written substantiation and a real cure
  window, and route disputes to the acceptance procedure rather than to self-help. Working in the
  freelancer's favour, סעיף 5 grants the contractor a **lien (זכות עכבון)** over client property held
  for the work until sums due are paid, and סעיף 3 bars the client from relying on a defect it failed
  to notify in reasonable time, unless the freelancer knew of it. Preserve both expressly; do not let a broad acceptance clause be read
  as giving them up.
- **Acceptance and revisions**: define how the client signs off on a deliverable, a deemed-acceptance
  window (e.g. silence for 7 business days = accepted), and how many revision rounds are included.
  "What counts as done" is where payment disputes live, so do not push it into an empty annex.
- **Termination and accrued fees**: state the notice period AND that on termination the freelancer is
  paid pro-rata for work done and approved expenses; for a cancelled fixed-price project, add a
  **kill / cancellation fee** based on progress. Without this, a designer terminated mid-project gets
  nothing.
- **Confidentiality (סודיות)**, surviving termination, with exceptions for public or previously known information,
  professional advisers, and disclosure required by law.
- **Portfolio**: say whether the freelancer may show the published work. The script allows it, subject to confidentiality.
- **Force majeure**: reserve duty, emergency orders, illness and similar events postpone deadlines, but not
  payment for work already delivered. The script prints this clause.
- **Annex A**: the script prints it with blanks. Fill in every line before signing, including
  the non-solicitation months and the court district.
- **Restraint of trade**: default to a narrow trade-secret + non-solicitation clause, limited to clients met
  through the services and to a stated number of months, NOT a broad non-compete. A bare non-compete is generally unenforceable in Israel; courts enforce a restraint
  only to protect a legitimate interest like a real trade secret and only if reasonable in scope,
  time, and geography (ע"ע 164/99 צ'ק פוינט נ' רדגארד, about an employment contract; a court may treat a
  contract between businesses differently).
- **Liability cap + indemnity**, with carve-outs for willful misconduct, IP infringement, and
  confidentiality breach. The client should indemnify the freelancer for
  client-supplied materials and for client misuse of the deliverables. If the client
  asks for one in return, state exactly what triggers it. Optionally require
  **professional liability insurance (ביטוח אחריות מקצועית)** if the client is a company or public
  body.
- **Data protection**: if the freelancer processes the client's personal data (a developer touching a
  user database, a marketer handling a CRM or mailing list), add a clause defining the freelancer as a
  processor with security obligations and breach notification (legal-reference 3a).
- **Term, termination, and notice**; **governing law (Israeli) and jurisdiction**, noting that
  classification disputes go to the labor courts regardless of a forum clause.

### Step 6: Generate and hand off the draft

Assemble the Hebrew agreement. You can produce it directly, or use the helper script for a
consistent skeleton. If you write it directly, put the script's draft line under the title, word for
word: **טיוטה אוטומטית שהופקה בכלי עזר, ללא מעורבות או בדיקה של עורך דין. אין לחתום עליה לפני בדיקה של עורך דין.**

```bash
python3 scripts/build_agreement.py --provider "ישראל ישראלי" --provider-id 000000000 \
  --client "חברת לקוח בעמ" --client-id 510000000 \
  --services "עיצוב גרפי וניהול מותג" --fee 8000 --vat murshe --payment-net 30 \
  --out agreement.md
```

Switches: `--ip license` (the freelancer keeps the copyright and the client gets a written licence; the default,
`--ip assign`, transfers the copyright on payment, so ask before using it), `--foreign-client` (drops the payment-law framing and the withholding clause, and leaves the VAT rate to a CPA),
`--personal-data` (processor clause), `--recurring` (monthly fee, open-ended term, and rights that pass month by month as each month is paid), and `--setoff` (the client-protective
reclassification set-off clause, off by default). The script warns when a `--vat patur` fee alone
exceeds the osek patur ceiling. Late interest is drafted by reference to the shekel interest and late-payment fees under חוק פסיקת
ריבית והצמדה, התשכ"א-1961, so the clause is not left without a rate.

End with a short "review these before signing" list (any defaulted fields, the IP choice, and the
recommendation to have a lawyer review).

## Examples

### Example 1: Designer with a new client

User says: "I'm a freelance graphic designer (עוסק מורשה). New client wants a 6,000 ₪/month brand
retainer. Draft me a contract."

Actions:
1. Gather facts; set fee 6,000 ₪/month +VAT, payment שוטף+30, designer keeps IP until paid, then
   each month's deliverables pass as that month is paid. Ask first whether to assign or license (`--ip`).
2. Add the independent-contractor declaration. Leave out the set-off clause (it protects the client)
   unless the client asks for it, and then explain what it does.
3. Generate the Hebrew agreement and list "review these": notice period, insurance requirement.

Result: A draft Hebrew הסכם למתן שירותים for the designer to adapt and have reviewed before sending,
with VAT and IP handled correctly.

### Example 2: Developer worried about reclassification

User says: "I've been a 'contractor' for one company full-time for 2 years. They want a new contract.
What should it say so I'm not treated like an employee?"

Actions:
1. Before drafting, say that two years of full-time work may already have given them employee rights, that such
   claims are subject to limitation periods, and that a declaration may be used as evidence against them. Tell them to get
   labour-law advice before signing anything.
2. Explain in general terms which facts courts weigh (exclusivity, hours, tools, integration in the
   client's organisation), and that this tool cannot say how a court would classify this engagement.
3. Draft the declaration (no set-off clause unless the client demands it), AND advise concrete operational changes (own tools, serve
   other clients, no company email), explaining the clause alone is not decisive.

Result: The user knows what is at stake and whom to ask, and has a draft and a checklist to bring to a lawyer.

## Bundled Resources

### Scripts
- `scripts/build_agreement.py` -- Assembles a Hebrew service-agreement skeleton from parameters.
  Run: `python3 scripts/build_agreement.py --example`

### References
- `references/legal-reference.md` -- Clause-by-clause grounding in Israeli statute and case law
  (reclassification, payment law, IP default, VAT, non-compete, insurance).
- `references/domain-checklist.md` -- Coverage checklist the agreement is drafted against.

## Gotchas

- **Do not promise the contract label protects against reclassification.** Agents tend to write "the
  parties agree there is no employment relationship" as if it settles the matter. It does not: Israeli
  courts treat the label as evidence only and apply the integration test to the real facts. Always add
  the honest caveat.
- **Do not assume the client owns the deliverables by default.** The intuition from many jurisdictions
  is wrong here: under סעיף 35 of the 2007 Copyright Law, a commissioned work defaults to the
  freelancer, unless a Step 4 exception applies (State client, design, portrait, private-event photo).
- **But do not tell the freelancer that silence protects them either.** The same סעיף 35 displaces
  the creator default on agreement "במפורש או במשתמע", express *or implied*. A client can argue an
  implied transfer from the commercial circumstances. Retention must be written down, not assumed.
- **Do not draft a moral-rights waiver for software.** סעיף 45 excludes computer software from moral
  rights entirely, so the clause is inert in a developer's contract. Even for design and copy, the
  law provides no general waiver: use consent to specified modifications plus an attribution
  arrangement, and rely on the סעיף 50 reasonableness standard.
- **Do not leave payment timing silent and "rely on the law."** The statutory default (שוטף+45) is
  longer than the term a freelancer can ask for. Always set an explicit, shorter term.
- **Do not promise statutory late-payment interest in a B2B contract.** Under סעיף 4 that remedy
  reaches a business client only where the client had עדיפות בעיצוב תנאי החוזה, which is exactly what
  a freelancer-supplied draft undercuts. Make interest an express contractual term instead.
- **Do not ignore חוק חוזה קבלנות.** It governs this contract type by default and hands the client a
  unilateral fee-deduction right under סעיף 4. A draft that never mentions it leaves that weapon
  live and leaves the freelancer's סעיף 5 lien unclaimed.
- **Do not draft a broad non-compete.** A sweeping "shall not compete for 2 years" clause is usually
  unenforceable in Israel and signals an employment-like relationship. Use a narrow trade-secret /
  non-solicitation clause.
- **Do not state VAT generically.** Whether VAT is added depends on the provider's status (עוסק פטור
  charges none). Getting this wrong is a direct error in the price the client pays. The rate is 18%
  (from 1 January 2025), not the old 17%. State the fee as "exclusive of VAT" so a bare number is not
  read as VAT-inclusive.
- **Do not forget withholding tax (ניכוי מס במקור).** Israeli business clients often must withhold tax
  unless the freelancer provides a valid אישור ניהול ספרים and ניכוי-מס certificate. If the contract
  is silent, the freelancer is surprised by a payment that arrives net of withholding. Always include
  the certificate clause.
- **Do not sell the set-off clause as the freelancer's protection.** It is the client's tool to credit
  the contractor premium against the rights claimed if the relationship is reclassified, and it cannot waive non-waivable
  labor rights. Do not tell the freelancer that set-off is rare or needs a clause (Step 2, item 3). What decides classification is the facts, not
  contract wording. Never recite in the freelancer's own draft that the fee is "higher than a
  comparable employee wage": in a later reclassification claim that sentence is the client's evidence.
- **Do not assign moral rights.** Moral rights (הזכות המוסרית) are personal and non-assignable under
  the 2007 Copyright Law. Assigning "all rights including moral rights" is partly void; use consent to
  specified modifications plus an attribution arrangement instead, and carve out third-party /
  open-source components the freelancer can only license.

## Reference Links

| Source | URL | What to Check |
|---|---|---|
| חוק זכות יוצרים 2007 | https://www.nevo.co.il/law_html/law00/3953.htm | סעיף 34 / סעיף 35 ownership defaults, סעיף 45 moral rights |
| חוק חוזה קבלנות 1974 | https://www.nevo.co.il/law_html/law00/71886.htm | סעיף 4 client set-off, סעיף 5 contractor lien |
| חוק מוסר תשלומים לספקים 2017 | https://www.nevo.co.il/law_html/law00/144599.htm | payment tiers, סעיף 7 non-derogation |
| מע"מ בשיעור אפס לתושב חוץ | https://www.klf.co.il/tax-updates/zero-rate-vat-understanding-section-30-a-5-of-the-value-added-tax-law | when a foreign-client fee is zero-rated |
| כל-זכות: עוסק מורשה | https://www.kolzchut.org.il/he/%D7%A2%D7%95%D7%A1%D7%A7_%D7%9E%D7%95%D7%A8%D7%A9%D7%94 | VAT added at 18% |
| ע"ע 164/99 צ'ק פוינט נ' רדגארד | https://he.afiklaw.com/caselaw/2573 | non-compete enforceability standard |
| ביטוח אחריות מקצועית | https://www.bizreviews.co.il/article/professional-liability-insurance-guide | professional liability cover |

## Troubleshooting

### Error: "The client says they own everything I make for them"
Cause: The client assumes a work-for-hire default that does not exist for contractors in Israel.
Solution: Point to סעיף 35 of the 2007 Copyright Law (commissioned work defaults to the creator,
except for a State client, a design, a portrait, or a private-event photo; see Step 4).
Caveat the freelancer needs to hear: that default is displaced by agreement "במפורש או במשתמע", so a
client can argue an implied transfer from the commercial context. Do not rest on silence. Put the
allocation in writing either way, and negotiate assignment on full payment, or month by month in a retainer.

### Error: "Is the no-employment clause enough to protect me?"
Cause: Over-reliance on the contract label.
Solution: No. It is evidential only. Combine the clause with real operational separation (own tools,
own hours, multiple clients, no company email) and, for high exposure, advise a lawyer.

### Error: "The client wants to pay 'when they pay their client', is that allowed?"
Cause: Pay-when-paid terms that push beyond the statutory default.
Solution: If the client is an Israeli business, a later date than שוטף+45 must be agreed expressly, and
only where the engagement's special character requires it or the date is not exceptionally unfair. A
date that depends on a third party's behaviour is open to challenge on that test, but the outcome is
for a court. Do not sign it on the assumption that it is void: set an explicit term instead.
If the client is a foreign entity, none of this applies and the term must be negotiated on its own.
