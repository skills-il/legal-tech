---
name: israeli-tender-proposal-builder
description: "Builds a complete Hebrew proposal package for Israeli government and public sector tenders (michrazim). Parses the tender document, extracts threshold conditions, produces a compliance checklist, and drafts every proposal section per Chok Chovat HaMichrazim 5752-1992 and Takanot 5753-1993 (past experience table, pricing worksheet, and the declarations assembled from the tender's own templates). Use when responding to an open tender (michraz pumbi), closed (sagur), framework (misgeret), or a local authority tender, and when researching historical procurement contracts via BudgetKey or IL Budget MCP to benchmark pricing. Helps spot technical defects before submission. Do NOT use for Israeli Land Authority (RMI) land allocation tenders (use israeli-land-tenders), for challenging a tender committee decision (disqualification or award) by administrative petition, or for private commercial RFPs not subject to the Mandatory Tenders Law."
license: MIT
compatibility: Works offline for drafting. MCP servers (BudgetKey / IL Budget) are optional and only needed for historical contract lookups.
---

# Israeli Tender Proposal Builder

## Legal notice

This is a free information tool operated by an AI model. It explains the law and the procedure and helps you organise your own documents. All of its outputs are produced automatically by an AI model, with no involvement, review, or approval by an advocate. The output is not legal advice and not a legal opinion, but a general explanation and a template only: it does not read the full file of your matter, does not check current case law, and does not examine your specific circumstances. An AI model may err, omit data, or present a wrong conclusion.

Any text this tool drafts is an automatic draft for your personal preparation only. It is not a document prepared by an advocate and must not be relied on as evidence. This tool is not a substitute for advice that takes account of the particular circumstances and needs of each person. Before starting proceedings, signing a document, or filing with an authority or a court, consult an advocate. All use of its output is the user's sole responsibility.


## Problem

Responding to an Israeli government tender is a high stakes, highly formal process. A single missing declaration, a bid guarantee with the wrong wording, or a threshold condition you failed to notice in the small print can get your offer disqualified on technical grounds (פסילה על פגמים טכניים) without the tender committee ever looking at the substance. Most businesses bid blind, without any view into what the state paid for similar work in past contracts, so they either price too high and lose, or price too low and bleed on execution.

## Instructions

### Step 1: Identify the Legal Framework

Before drafting anything, confirm which statute governs the tender and what kind of tender it is. The rules change based on the answer.

| Question | Why it matters |
|----------|----------------|
| Is the issuer a public body covered by the Mandatory Tenders Law? | The law applies to public bodies, government ministries, statutory corporations, government companies, religious councils, health funds, and higher-education institutions. Local authorities follow the parallel municipal tender regulations. Private companies are not bound by this law. |
| Is it an open tender (מכרז פומבי), closed (מכרז סגור), framework (מכרז מסגרת), or a case of exemption (פטור ממכרז)? | Reg 3 lists the cases where a ministry may contract without a tender, and reg 4 the cases for a closed one. Know which track you are on. |
| What year are the regulations? | The operative text is Takanot Chovat HaMichrazim, 5753-1993, as amended. Always read the tender document itself for any special conditions that override the defaults. |

**Local-authority tenders are a separate rulebook, identify them first.** A city tender is governed by
תקנות העיריות (מכרזים), התשמ"ח-1987 under the Municipalities Ordinance, and local and regional councils
by parallel orders. The state rules in Steps 2 and 7 (Takana 6, the mr.gov.il
electronic box) do not apply as written. Three municipal rules change what you draft:
key municipal amounts, including the exemption and zuta thresholds, are CPI-linked (reg 2)
and move every month, so compute the current figure instead of quoting a remembered one; a bid with a fundamental reservation or a basic
change is disqualified outright (reg 20(ג)); and after the final decision every participant may inspect
the decision and the winning bid (reg 22(ט)). Those regulation numbers are the city regulations; council
orders number the same rules differently. Use the authority's own tender pack and templates.

**Two more issuers have their own regulations.** Ministry of Defense and IDF tenders, and those of universities and colleges, follow separate regulations with different numbering. Tell the user, and work from that tender's documents instead of the regulation numbers below.

If the issuer is Rashut Mekarkei Yisrael (RMI) and the subject is a land allocation, stop and route to the `israeli-land-tenders` skill instead. This skill is for supply, services, works, and framework tenders.

### Step 2: Parse the Tender Document and Extract Threshold Conditions

The single most important section of any tender document is the threshold conditions (תנאי סף). If your offer does not prove compliance with every single one, it will be rejected before the price envelope is even opened. Takana 6 splits threshold conditions into two buckets.

**Bucket A: Statutory conditions (Takana 6(a)) - mandatory in tenders under the 1993 state regulations.**

| Condition (Hebrew) | What to attach |
|--------------------|----------------|
| רישום במרשמים הנדרשים על פי דין | Registration certificate from every registry required for the contract subject (corporate registry, professional license registry, etc.), plus proof that licenses are valid and current |
| עמידה בתקן ישראלי רשמי | Proof of compliance with any official Israeli standard that applies to the goods or service |
| אישורים ותצהירים לפי חוק עסקאות גופים ציבוריים | Proper bookkeeping certificate (אישור ניהול ספרים) from an authorised tax official, a CPA or a tax adviser, and a declaration under the Public Bodies Transactions Law regarding fair employment practices |
| תצהיר שמירת זכויות עובדים (למכרזי כוח אדם) | For labor intensive contracts, a written declaration by the bidder and related parties regarding the bidder's compliance with workers' rights obligations |

**Bucket B: Discretionary conditions (Takana 6(b)) - set by the issuing body.**

These vary by tender and typically include:
- Minimum past experience (one equivalent contract, or several partial contracts totaling a threshold volume)
- Minimum annual turnover or cash flow over a defined period
- Specific certifications (ISO, security clearance, niche licenses)
- Minimum headcount or team composition

For every discretionary condition, extract the exact wording from the tender document into your checklist. Do not paraphrase. Do not assume the condition means what similar tenders meant last year.

### Step 3: Build the Compliance Checklist

Produce a single table (`scripts/compliance_checklist.py` can format it, with `::Ready` or `::Blocker` after a condition; it does not judge compliance) with every threshold condition, the evidence document you will attach, where you will obtain it, and its status. Present it to the user for review before drafting anything else.

| # | Condition (verbatim from tender) | Statutory or Discretionary | Evidence to attach | Source | Status |
|---|----------------------------------|-----------------------------|---------------------|--------|--------|
| 1 | ... | 6(a) / 6(b) | ... | ... | Ready / Needs work / Blocker |

Rule of thumb: if any row is a Blocker, stop and flag it. Do not continue drafting a proposal for a tender you cannot qualify for.

### Step 4: Draft the Proposal Sections in Hebrew

Work section by section. Match the order and numbering required by the tender document. A typical Israeli tender response has these sections:

1. **מכתב נלווה (Cover letter)** - Bidder details, tender reference number, statement of intent to bid, list of enclosed documents.
2. **פרופיל החברה (Company profile)** - Legal name, HP/Teudat Zehut number, registered address, year established, ownership structure, core activities. Keep it tight and tender relevant.
3. **טבלת ניסיון קודם (Past experience table)** - One row per relevant past contract: client, subject matter, contract value in shekels, period, contact person for reference. Only include contracts that genuinely match the discretionary experience condition. Padding with irrelevant entries is a red flag for the committee.
4. **מענה מקצועי (Professional response)** - Your technical approach: methodology, team, work plan, milestones, risks and mitigations. Map each requirement in the tender's professional chapter to a specific paragraph in your response.
5. **הצעה כספית (Price offer)** - In a separate sealed envelope (מעטפה נפרדת) if the tender is two envelope. Price structure must exactly match the template the tender provides. Never add line items, never remove line items.
6. **הצהרות ותצהירים (Declarations and affidavits)** - The block of mandatory declarations (see Step 5).
7. **נספחים (Appendices)** - Licenses, certificates, proof of insurance, bank guarantee, and any other attachment required by the tender.

**Mark trade secrets now, not after the award.** Losing bidders may inspect the winning bid (state reg
21(ה)(1), within 30 days of notice; municipal reg 22(ט)). Parts whose disclosure may reveal a trade or
professional secret can be withheld in a state tender (the municipal text has no express exception), but the committee decides, and a bidder who marks nothing
weakens its own position. Mark specific passages with a one-line reason; marking the whole bid is not
credible.

Draft each section in natural, direct Israeli Hebrew. Avoid the over formal government register. The committee reads dozens of proposals and prefers clarity over pomp.

### Step 5: Assemble the Mandatory Declarations Block

Public tenders require a set of declarations, and a missing one can disqualify the bid. Prepare these as separate documents.

A תצהיר (sworn affidavit) is not just a signed statement. It must be **sworn before a lawyer** (or another authorized person), the lawyer must warn the declarant of the criminal liability for a false declaration and confirm the declarant understood it, and the lawyer's verification block must be completed and signed. The תצהיר must also be **dated on or before the submission deadline**, never after. A declaration that is merely signed by the bidder without the lawyer's sworn-before-me verification, or that is undated or dated after submission, is defective.

| Declaration | Hebrew | Legal basis | When required |
|-------------|--------|-------------|---------------|
| Proper bookkeeping and reporting to the tax authorities | אישור ניהול ספרים (withholding certificate, ניכוי מס במקור, if the tender asks) | חוק עסקאות גופים ציבוריים, סעיף 2. It certifies books and reporting, not the absence of tax debts | Every tender |
| Fair employment and minimum wage compliance | תצהיר לפי חוק עסקאות גופים ציבוריים (שכר מינימום והעסקת עובדים זרים כדין) | חוק עסקאות גופים ציבוריים, סעיף 2ב: the supplier and a related party were not convicted of more than two offences, or, if they were, at least one year has passed from the last conviction to the submission deadline. For security, cleaning, and catering for the buyer's employees it is three years, plus no financial sanctions for more than six violations in the three years before that deadline, and "offence" there also covers the wider labor-law list in the Third Schedule of the Labour Law Enforcement Law | Every tender |
| Adequate representation of people with disabilities | תצהיר לפי סעיף 2ב1 (ייצוג הולם לאנשים עם מוגבלות) | חוק עסקאות גופים ציבוריים, סעיף 2ב1 | Requested in every tender; what the bidder declares depends on its employee headcount, so fill in the Finance Ministry template accordingly (the duty applies above 25 employees; from 100 employees there is also an undertaking to contact the labor ministry's director general) |
| No bid coordination | תצהיר היעדר תיאום מכרז | Tender document; agreeing bid prices with a competitor is a restrictive arrangement under חוק התחרות הכלכלית (a restraint on the price to be offered), and being party to an unapproved one is a criminal offence | Usually required |
| Workers' rights compliance | תצהיר בדבר קיום חובות המציע בעניין שמירת זכויות עובדים | תקנה 6(א)(4) | Labor intensive contracts |
| No conflict of interest | תצהיר העדר ניגוד עניינים | Tender document | Usually required |
| Bribery and fraud disclosure | תצהיר היעדר הרשעות | Tender document | Usually required |
| Corporate authorization to sign | אישור עורך דין / רו"ח על זכויות חתימה | Tender document | Every corporate bidder |

**Labor-intensive state tenders: a second, stricter check (reg 6א).** Separately from section 2ב, the committee rejects a bid if the bidder or a related party (בעל זיקה) was convicted of breaching labor law in the three years before the submission deadline, even once, or was fined by a labor inspector more than twice in the preceding year, unless it records special reasons. Ask the bidder about both. If either applies, mark a Blocker and route to a lawyer before drafting. The committee also disqualifies a bid that shows workers' rights would be harmed (reg 20(ד)), so the price must cover the full statutory labor cost.

For each declaration, confirm:
- The text matches the template in the tender document exactly (do not redraft).
- Every signatory listed in the template has signed.
- The lawyer or accountant verification is attached if required.
- The declaration is dated within the validity window the tender specifies.

### Step 6: Handle the Bid Guarantee and the Preference Regimes

**Bid guarantee (ערבות מכרז).**

Most public tenders require the bidder to attach a bid guarantee with the offer, as proof of seriousness. Get every one of these right, because each is a known disqualification trap:

- **Amount**: the tender states an exact guarantee amount (a fixed NIS sum, or a percentage of the offer). Submit that exact amount. A guarantee for less than the required amount can disqualify the bid.
- **Type**: the tender almost always demands an **autonomous bank guarantee** (ערבות בנקאית אוטונומית), meaning the issuing body can call it on demand without the bank asking questions or the bidder being able to block payment. A personal or conditional guarantee does not satisfy that requirement. Use an insurance-company guarantee only if the tender documents expressly accept one.
- **Validity period**: the guarantee must be valid through at least the date the tender specifies (often the submission deadline plus 90 days, sometimes extendable on the committee's request). A guarantee that expires too early can disqualify the bid.
- **Exact wording**: the tender usually annexes a guarantee template. The bank must issue the guarantee in that wording. A deviation in the text, the wrong beneficiary, the wrong tender number, or a missing indexation clause can disqualify the bid even when it looks minor.

- **Forfeiture (חילוט)**: in a state tender the committee may, after a hearing, forfeit all or part of the guarantee if the bidder acted in bad faith, gave misleading or materially inaccurate information, withdrew the bid after the submission deadline, or won and did not complete the steps the tender sets as a precondition for the contract (reg 16ב(ב)). Warn the user before submission. In a municipal tender, check the tender documents.

Verify the bank issued exactly what the template requires before you submit. If a defect is found afterwards, whether it is fatal is a question for a lawyer, not for this skill.

**The three preference regimes.**

Three statutory preferences run side by side. The first works on price; the other two are identical-score tie-breakers.

| Regime | Hebrew | Legal basis | How it works |
|--------|--------|-------------|--------------|
| Israeli-product preference | העדפת תוצרת הארץ | תקנות חובת המכרזים (העדפת תוצרת הארץ), תשנ"ה-1995 | Price preference in some goods tenders. See below. |
| Women-controlled business | העדפת עסק בשליטת אישה | חוק חובת המכרזים, תשנ"ב-1992, סעיף 2ב (עידוד נשים בעסקים) | Identical-score tie-breaker: when two or more offers tie on the highest weighted score, an offer from a business controlled by a woman wins, provided the bidder attached the required affidavit and accountant's certificate at the time of submission. |
| Reserve-service business | העדפת עסק בשליטת משרת מילואים פעיל | חוק חובת המכרזים, תשנ"ב-1992, סעיף 2ד (עידוד משרתי מילואים בעסקים זעירים, קטנים או בינוניים) | Identical-score tie-breaker for a micro, small or medium business: when offers tie on the highest weighted score, an offer from a business 50% or more controlled by an active reserve servicemember wins, provided the required declaration was attached to the bid. |

**Israeli-product preference (העדפת תוצרת הארץ), 5755-1995.** The State and government corporations (government companies, their subsidiaries and statutory corporations; some are exempt) give a price preference to Israeli-made goods, only when a "foreign supplier" (which includes an Israeli importer, reg 1) would win without it. The committee then re-scores the Israeli offers with their price divided by 1.15. **The preference does not promise the bidder its own price:** an Israeli offer that ties or beats the foreign one after re-scoring is first offered the contract at the price that equalizes its score with the foreign offer's (reg 3(ו)). If the bidder refuses, up to two more Israeli bidders are asked; if all refuse, the contract goes to the best-scoring Israeli offer (regs 3(ז)-(ח)).

- Israeli-made means made in Israel or in the Area (Judea and Samaria) by an Israeli citizen, permanent resident or Israeli-registered corporation, with an Israeli component of at least 35% of the offer price (reg 1). Have the CPA check the component before anyone signs. If the offer qualifies, declare it in the bid: the declaration is a condition of the preference, and a CPA certificate of the Israeli component is required before the contract is signed (reg 3(ג)).
- Other buyers: only under their own rules or tender terms. A treaty can rule the preference out (law s.5א(ב), city reg 24): check the tender first.
- If you are bidding imported goods against a likely Israeli competitor, build the 15% preference into your expectations. Your nominal price has to beat the Israeli competitor's price divided by 1.15, not just their raw price.
- 15% is only one row of the table. The same regulations set 20% for goods from the Gaza envelope area (a temporary provision until 1.9.2028),
  and 10% where the buyer is a government company or unit that exports at least 30% of its output.
- Textiles for the security bodies follow reg 3א (tenders published until 15.7.2030, with listed exceptions). Israeli-made there also requires that the bidder itself made the goods in Israel or the Area, a component above 50%, and mostly Israeli-citizen or permanent-resident workers. The National Security Ministry, police and prison service give 50%, with no price-match request; in Ministry of Defense and IDF tenders, as a rule, only Israeli-made offers may take part.
- In a splittable goods tender above 30 million
  NIS (the 1995 figure, updated each January, so check the current one), the buyer may cut a winning foreign supplier to 50%,
  and the cheapest Israeli bidder is offered the other 50% at the foreign price.

**Women-controlled business (העדפת עסק בשליטת אישה), סעיף 2ב.** This is a tie-breaker, not a price discount. Only an Israeli-registered company that is not publicly traded, or a registered partnership, counts as a "business" here, so a sole proprietor cannot claim it. To claim it the bidder must attach, with the offer itself, an accountant's certificate confirming that a woman holds control and that the section's conditions about her relatives in the business are met, plus an affidavit by the controlling woman to the same effect. Control here means holding, alone or together with other women, directly or indirectly, more than 50% of every class of the means of control in the business. She must also be an officer of the business (CEO, deputy or equivalent) and able to direct it. No certificate, no preference.

**Reserve-service business (העדפת עסק בשליטת משרת מילואים פעיל), סעיף 2ד.** The same kind of tie-breaker, for micro, small and medium businesses.

- Eligibility: the business must be a micro, small or medium business in which an active reserve servicemember (משרת מילואים פעיל) who is an officer of the business holds, alone or together with other active reserve servicemembers, directly or indirectly, 50% or more of every class of the means of control. That person must have served at least 20 days of reserve duty in the 12 months before the final date for submitting offers, shown by a certificate. A personal declaration of the days is enough only if the certificate could not be obtained.
- The declaration must be attached at submission and must state all three of: the holder is serving active reserve duty at the time of the offer, the business is controlled by an active reserve servicemember, and the offer is not that of a subsidiary of a large business (a business employing more than 100 employees or with annual turnover above 100 million NIS).
- Check the documentation against the tender document, and have a lawyer confirm eligibility where the award turns on it.
- The law does not yet resolve what happens when tying offers include both a women-controlled business and a reserve-service business. Flag this to the user rather than guessing the order of priority.

**Municipal tenders** have their own preference rules: 15% for Israeli-made goods (municipal reg 22(א)) and the women-controlled tie-breaker (reg 22(ה1)). Section 2ד covers tenders published under the state law, so in a municipal tender rely on it only if the tender documents say so.

### Step 7: Calculate the Submission Timeline

Tenders have multiple overlapping deadlines. Build a timeline and share it with the user.

| Milestone | Typical window | What to do |
|-----------|----------------|------------|
| Publication date | Day 0 | Download all tender documents, register as a bidder if required |
| Site visit (סיור קבלנים) | If required, usually days 5 to 10 | Attend, record every statement made, preserve the minutes |
| Clarification questions (שאלות הבהרה) | Specified in the tender, often one week before submission | Submit written questions in the format the tender requires. Do not call and ask verbally. |
| Clarification answers published | A few days after the question deadline | Re-read the answers carefully. They are binding and amend the tender document. |
| Submission deadline (מועד הגשה) | The hard gate | Submit by the method the tender specifies, before the stated hour. Late is late. Confirm whether this tender uses the electronic tender box or physical submission (see the submission-path note below) and never assume. |
| Opening of offers | Usually within days after submission | Some tenders permit bidder attendance at the opening |
| Clarifications and presentations | Committee initiated | Respond within the window the committee sets |
| Award notice | Variable | Inspect the protocol and winning bid (state: within 30 days of notice). A challenge is an administrative petition to the district court sitting as administrative court, filed without delay and, absent another deadline, no later than 45 days from the day the decision was published, the bidder was notified, or the bidder learned of it, whichever is earliest. Treat 45 days as a ceiling: the court may dismiss a petition for delay even when it is filed within the deadline (reg 4), and the inspection window runs at the same time. Raise any objection to the tender's own terms before submitting; a bidder who bids without objecting may find a later challenge to those terms harder. Route to a lawyer at once. |

Always read the exact dates in the tender document. The generic windows above are orientation, not substitutes for the published schedule.

**Submission path: the electronic tender box.** Central-government tenders are increasingly submitted through the electronic tender box rather than a physical box. The Government Procurement Administration (מינהל הרכש הממשלתי) runs the government procurement portal (mr.gov.il), and its "Yahalom" (יהלום) system includes a digital tender box (תיבה דיגיטלית) for online submission. When the tender routes through the electronic tender box:
- Register on the portal early. Account setup, vendor verification, and any digital-certificate enrollment take time and cannot be rushed in the final hour.
- The תצהיר (sworn affidavit) workflow is affected. A physically signed and lawyer-verified affidavit usually has to be scanned and uploaded, and some electronic submissions require a digital certificate or qualified e-signature on the upload itself. Confirm in the tender document whether a scanned wet-ink affidavit is accepted or whether an electronic-signature certificate is mandatory, and leave time to obtain the certificate if it is.
- Upload well before the cutoff. The system timestamps submission, and a connection problem at the deadline is still a late submission.

Some tenders, especially local-authority ones, still require physical submission into a tender box at a stated address with an exact number of copies. Always confirm which path applies before finalizing.

A note on thresholds: "zuta" (מכרז זוטא) is a municipal track defined by amount (municipal reg 8). In the state regulations a ministry may contract without a tender up to 50,000 NIS per contract, capped at 100,000 NIS in total with the same supplier in 12 months (reg 3(1), text read in December 2026), while a closed tender depends on listed circumstances, not on an amount (reg 4). Do not classify a tender from a remembered number: check the current regulations first.

### Step 8: Price Intelligence via MCP Servers

If the user wants to benchmark their price offer, pair this skill with the BudgetKey MCP or IL Budget MCP to query historical procurement contracts.

Useful queries:
- Find past contracts in the same subject category (for example "שירותי ניקיון", "פיתוח תוכנה", "ייעוץ ארגוני")
- Surface the typical contract size range for the same issuing body
- Identify repeat winners to understand the competitive field

Frame findings as intelligence, not price advice. The user decides the final price.

## Recommended MCP Servers

Pairs with these MCP servers from the skills-il directory for live Israeli state budget and procurement data:

| MCP | What it gives you |
|-----|-------------------|
| [BudgetKey](https://agentskills.co.il/en/mcp/budgetkey) | Procurement contracts (very few before 2015), support payments, budget book line items (from 1997), government entities. Hebrew/English text search. |
| [IL Budget](https://agentskills.co.il/en/mcp/il-budget) | OpenBudget API access to the full governmental budget tree, procurement contracts, and support payments. Good for drilling into specific budget items. |

## Gotchas

Domain specific failure modes an AI agent is likely to hit if not explicitly warned:

1. **Do not paraphrase threshold conditions.** Agents tend to rewrite a clumsy Hebrew sentence to sound better. In a tender, the exact wording is the gate. Paraphrasing the threshold in the checklist creates a false positive where you tick a box you actually failed to meet.
2. **Do not invent declaration text.** Every mandatory declaration has a template in the tender document or in the annexes. The bidder must copy the template verbatim and sign. Do not draft original declaration language from scratch. If the template is missing from the tender pack, tell the user and stop.
3. **Local authority tenders are a different regime.** The structure is similar but the rules and their numbering differ. Call it out (see Step 1).
4. **Two envelope tenders mean two sealed envelopes.** If the tender specifies two envelopes (מעטפה א for qualifications, מעטפה ב for price), putting the price anywhere in the qualifications envelope can disqualify the bid. Check twice before finalizing.
5. **Clarification answers override the tender document.** Once the committee publishes written answers, those answers amend the tender. Any draft written from the original document alone is stale. Always re-read the published clarifications before submission.
6. **Never attach a reservation or a condition.** Agents like to "protect" the bidder with "subject to", "our
   price assumes", or a rewritten clause. In a municipal tender a fundamental reservation or basic change
   disqualifies the bid outright (reg 20(ג)). A defense tender has the same rule. In a state tender the committee must disqualify a bid that is incomplete, mistaken, or based on wrong assumptions or a misunderstanding of the tender, unless it records special reasons (reg 20(ד)), and the tender documents may say more about reservations. Put every doubt
   into a clarification question before the deadline instead.
7. **Exact arithmetic.** Agents are sloppy with pricing worksheets. Every line total, subtotal, VAT line, and grand total must reconcile to the agora. The committee chair may correct arithmetic errors (state reg 20(ג)), and in a municipal tender the unit price prevails over the total (municipal reg 18(ג)), so an error can lock the bidder into a price it did not intend.

## Reference Links

| Source | URL | What to check |
|--------|-----|---------------|
| תקנות חובת המכרזים, תשנ"ג-1993 (Nevo) | https://www.nevo.co.il/law_html/law01/242_002.htm | Current text of the regulations, including Takana 6 |
| חוק חובת המכרזים, תשנ"ב-1992 (Nevo) | https://www.nevo.co.il/law_html/law01/242_001.htm | Current text of the Mandatory Tenders Law: covered bodies and the public-tender duty, סעיף 2ב women-controlled preference, סעיף 2ד reserve-service preference |
| חוק חובת המכרזים (כל זכות) | https://www.kolzchut.org.il/he/חוק_חובת_המכרזים | One-line summary with legislation links |
| תקנות העדפת תוצרת הארץ, תשנ"ה-1995 (Nevo) | https://www.nevo.co.il/law_html/law00/72502.htm | Current text of the Israeli-product preference regulations and the 15% mechanism |
| תקנות העיריות (מכרזים) (Wikisource) | https://he.wikisource.org/wiki/%D7%AA%D7%A7%D7%A0%D7%95%D7%AA_%D7%94%D7%A2%D7%99%D7%A8%D7%99%D7%95%D7%AA_(%D7%9E%D7%9B%D7%A8%D7%96%D7%99%D7%9D) | Municipal regime: CPI linkage, reg 20(ג) reservations, reg 22(ט) inspection |
| מינהל הרכש הממשלתי | mr.gov.il | Government Procurement Administration portal, Yahalom electronic tender box |
| BudgetKey MCP on skills-il | https://agentskills.co.il/en/mcp/budgetkey | Reference for pairing MCP for procurement contract queries |
| IL Budget MCP on skills-il | https://agentskills.co.il/en/mcp/il-budget | Reference for pairing MCP for OpenBudget contract queries |

## Troubleshooting

| Problem | Likely cause | Fix |
|---------|--------------|-----|
| The threshold conditions in the tender are vague | Some tenders phrase discretionary conditions loosely on purpose | Submit a clarification question in writing. Rely only on written answers. If none comes, get advice before submitting. |
| The price template is a PDF, not a spreadsheet | Common in old tenders | Rebuild the template in a spreadsheet with identical line labels, calculate, then transcribe back to the PDF form |
| The bidder cannot meet one statutory condition | Blocker | Stop. You cannot cure a Takana 6(a) deficiency by writing better prose. |
| The tender was amended after you started drafting | Clarification answers published | Redo Step 3, compare the new version to your checklist, and update any affected sections before submission |
| The user wants to challenge the award | Out of scope, but time-critical | This skill builds offers, not petitions. Tell the user the route is an administrative petition to the district court, that the deadline is without delay and at most 45 days absent another deadline, counted from the earliest of publication, notice or knowledge (reg 3(ב) of the administrative-courts procedure regulations), and route them to an administrative law attorney the same day. |
