# Dividend tax of Norway, claimed back by an individual living in the United States

Checked against official pages on 2026-12-22. Not yet read by a second person: compare the steps with the tax office's own instructions before filing.

## In short

- Normal withholding rate: 25%
- Norway may keep: 15% of the gross dividend
- Last day to file: 31 December of year 5 after the year of payment. Five years from the end of the year in which the dividend was received (dividend 2026 → file by 31-12-2031).
- Usual route: Refund claim at the tax office
- What is usually reclaimable: 10 percentage points (25% withheld vs 15% treaty cap, Art. 8(2) of the NO-US treaty) — the form itself labels the column 'Refund claim 10%'. Norway's shielding deduction is for personal shareholders who are tax resident in the EEA only; it is not open to a resident of the United States.
- Minimum amount: Skatteetaten does not pay out a refund under NOK 50, interest included. Against a small claim stands the IRS's fee for the certificate of residence (USD 105 per application).
- Several dividends on one claim: yes. The table of the form takes up to 30 dividend lines, across years.

Norway withholds 25%; the treaty with the United States caps it at 15% (Art. 8(2) of the NO-US treaty), so an individual reclaims 10 points with Skatteetaten's refund application: form RF-1552 posted to Oslo, or the online application, for which the claimant creates a user of the portal's own. The claim must be made within five years from the end of the dividend year, and Skatteetaten says it currently takes up to three years to decide. The IRS signs no foreign form, so section 4 of the form stays empty and the IRS's own certificate (Form 6166) for the year of the dividend is enclosed; Skatteetaten says it accepts the IRS's certificates although they do not refer to the treaty. Evidence standard is strict: each credit advice must explicitly show WITHHOLDING tax, joint owners must all sign, and chains of transactions need an overview. For the refund the form offers a Norwegian account or an IBAN with SWIFT/BIC and nothing else: a US account has no IBAN, and whether Skatteetaten pays to a US account number is an open question. Norway also offers official relief at source for FUTURE dividends through documentation lodged with the custodian. The application is a fillable PDF.

## Depositary receipts (ADRs)

Skatteetaten's pages on refunds and on future dividends say nothing about depositary receipts (ADRs), and a search of skatteetaten.no found nothing. A refund asks for a bank-issued credit advice that names the final recipient, the share's ISIN, the gross dividend and the withholding tax in NOK, and for holdings through several links the full chain of transactions; how a holder of ADRs documents that chain is not said. Whether a depositary's or a US broker's statement is accepted in its place was not found. For other countries the depositaries' 2026 notices take claims on ADRs only from the broker as DTC participant, at a minimum fee of USD 125 per beneficial owner for a long-form claim; no such notice was read for a Norwegian company.

## Routes

### Reduced withholding on future dividends (documentation regime)

Lower rate at the moment of payment; available. Officially available for FUTURE dividends: the shareholder lodges documentation with the custodian or account operator in advance, not with Skatteetaten, and the chain then withholds at the treaty rate. Skatteetaten asks for a certificate of residence no older than three years at the time of the deduction (it accepts the IRS's certificate, Form 6166, here too) and a signed and dated self-declaration of beneficial ownership; no certificate is needed where ordinary dividends from one company are expected to stay under NOK 10,000 a year. Whether a US broker's chain does this — Requires custodian confirmation. Clearstream runs it for individuals on a one-time certificate from the account holder, an original certificate of residence no older than three years at payment and a beneficial-owner certificate signed once by the owner.
- How: Documentation registered with the custodian before the dividend
- Practical deadline: Documentation must be in place before the relevant dividend. Clearstream: four business days before the record date of the first dividend.

### Quick refund

Quick refund through the bank; not available. Skatteetaten offers no quick-refund procedure; corrections go through the standard refund. Clearstream offers none either.

### Refund assembled by a custodian / service provider

Refund through the bank or custodian; requires custodian confirmation. Service providers file the same person refund application on behalf of clients — reflective of the underlying direct procedure. Clearstream offers it to its client banks for individuals: the refund application pre-filled for payment to its depository, residence certified on the form or by separate certificate, the owner's power of attorney listing the dividends, and credit advices for every link in the chain that name the deduction as withholding tax.
- Practical deadline: Clearstream needs the documents four months before the five-year statutory deadline.
- How long it takes: Skatteetaten's refunds page: 'currently up to 3 years'. Clearstream estimated about twelve months, up to 18.

### Direct refund application to Skatteetaten

Refund claim at the tax office; available. The beneficial owner (or a representative with an enclosed PoA) files the three-page application RF-1552 by post to Skatteetaten in Oslo, or applies online: Skatteetaten's page says a new user is created at the first sign-in and names no Norwegian electronic ID. With it go credit advices per dividend (explicitly showing WITHHOLDING TAX, not just tax), the IRS certification of US tax residency (Form 6166) for the year of each dividend in place of a signed section 4, and the claimant's TIN (Social Security number (SSN) or ITIN). An online applicant gets a receipt and the decision digitally; a paper application gets no confirmation of receipt.
- How: Postal filing of the signed original application + enclosures, or Skatteetaten's online application
- How long it takes: Skatteetaten's refunds page: 'currently up to 3 years', longer for a paper application.

## Steps

1. **Identify the dividend and the Norwegian security** (claimant). Check that the ISIN begins with NO; capture the VPS (CSD) account number where available — the dividend table asks for it; verify US residence and beneficial ownership.
2. **Compute the reclaimable excess** (claimant). Reclaimable = withheld − (gross × 15%). Example: NOK 10,000 gross, NOK 2,500 withheld → 2,500 − 1,500 = NOK 1,000 reclaimable (the form's own column heading: refund claim 10%); residual → US foreign tax credit, Form 1116 (creditable: 15%).
3. **Choose the route** (claimant). For the dividend at hand: the standard refund. In parallel, recommend registering residence documentation with the custodian so FUTURE dividends are withheld at 15% at source (official regime).
4. **Prepare the refund application** (claimant). Fill in the application (form RF-1552): claimant + TIN (Social Security number (SSN) or ITIN), treaty = the United States with the standard treaty rate ticked as legal basis, dividend table (VPS account, year, ISIN, company, gross, withholding, refund claim) and a payment reference (max 20 chars). Section 4 is left empty. For the payment the form asks for the bank's name and address, IBAN, SWIFT/BIC, the account holder and a payment currency; it has no field for a US account number with a routing number (see the open questions). Section 6 on share lending is the claimant's to answer.
5. **Collect credit advices meeting the withholding-tax standard** (bank or broker). Each credit advice must explicitly show that the payment was subject to WITHHOLDING TAX — not just 'tax'. Where the dividend passed through a chain of transactions, an overview of the chain must be enclosed.
6. **Enclose the IRS's certificate of residence (Form 6166)** (tax office of the home country). The US Internal Revenue Service (IRS) signs no foreign form, so section 4 of the application stays empty and the IRS certification of US tax residency (Form 6166) is enclosed instead, as the form's own footnote allows. Skatteetaten's general rule is that a certificate of residence refers to the tax treaty with Norway; it says it knows that the IRS's certificates do not, and that it accepts them all the same as proof of residence under the treaty with the United States. The certificate must state residence at the time the dividend was paid, be valid for the year of the dividend and be in the claimant's name alone: one Form 6166 per dividend year, and for joint owners one for each of them.
7. **Claimant signs (all joint owners where applicable)** (claimant). The claimant signs the beneficial-owner declaration. Joint holdings (e.g. spouses): ALL owners must sign the application/PoA and residence certificates are required for all shareholders. A representative signs only with the PoA enclosed.
8. **Post the application to Skatteetaten in Oslo** (claimant). Mail to: Skatteetaten, Postboks 9200 Grønland, 0134 Oslo, Norway (address printed on the form), or use Skatteetaten's online application instead. Documentation is not returned — archive digitally first. Deadline: Five years from the end of the dividend year.
9. **Receive and check the refund** (claimant). Check before filing that the account named can be paid: the form offers a Norwegian account or an IBAN with SWIFT/BIC, and a payment currency the account can receive. Match the refund via the payment reference; contact Skatteetaten if payment details change.
10. **The tax that stays abroad: the US return** (claimant). The United States credits foreign income tax on a dividend against the US tax on that income (IRC § 901, within the limit of § 904), but only tax that is owed under the treaty: the part of the withholding above what the source country may keep is not creditable, whether or not a refund is claimed (Treas. Reg. § 1.901-2(e); the Form 1116 instructions and Publication 514 say the same). So what is not reclaimed in the source country is lost: it cannot be taken as a credit instead. For dividends from Norway the creditable part is 15% of the gross dividend (the treaty rate). The credit is claimed in the US income tax return on Form 1116, or without that form where all foreign income is passive, shown on a payee statement such as Form 1099-DIV, and the creditable tax is no more than USD 300 (USD 600 on a joint return). Box 7 of Form 1099-DIV shows the tax withheld, not the creditable part. The shares must have been held at least 16 days within the 31 days that begin 15 days before the ex-dividend date (§ 901(k)). A foreign refund received after a credit was claimed for the same tax has to be reported to the IRS (§ 905(c): Form 1040-X with a revised Form 1116). US relief, not part of the foreign reclaim.

## Forms

- **Refund application (person)**, Application for refund of Norwegian withholding tax under a Double Taxation Treaty (Skatteetaten): https://www.skatteetaten.no/globalassets/skjema/alltid/rf-1552e_20250203_utfyllbar.pdf. Per claimant; the table has 30 dividend rows in three blocks of ten, each with its sum (the form asks for the refund per year), and a total. original needed.

## Documents

- **Credit advice per dividend, explicitly showing withholding tax** (mandatory; from: Broker / account bank). Original needed. 'Withholding tax, not just tax' — the form's own wording; chain overview where relevant.
- **Holding/custody statements supporting the dividend table** (mandatory; from: Broker / account bank). 
- **IRS certification of US tax residency (Form 6166) for the year of each dividend** (mandatory; from: US Internal Revenue Service (IRS)). Enclosed in place of a signed section 4. In the claimant's name alone and valid for the year of the dividend; one per shareholder for joint holdings.
- **Power of attorney (representative signing)** (conditional; from: Claimant). Representative signs the claim. Original needed. Must be ENCLOSED with the application (printed form rule).

## Proof of residence

A certificate of residence issued by the IRS (Form 6166), enclosed with the application in place of a signed section 4. Skatteetaten accepts it although it does not refer to the tax treaty. It must be in the claimant's name alone and valid for the year in which the dividend was distributed.

- Complete the application and leave section 4 empty
- Apply to the IRS on Form 8802 for Form 6166 for the year of each dividend, and enclose it
- For joint holdings: certificates for ALL shareholders

Must cover the year(s) of the claimed dividends

One application can bundle several dividend years within the window; it then carries a Form 6166 for each of those years. The United States: the IRS certifies residence with a letter of its own, Form 6166, applied for on Form 8802 (instructions of October 2026). The fee is USD 105 per application for an individual, whatever the number of countries, years and certificates asked for on it; it is paid at Pay.gov and the form goes by mail, by fax or through the IRS's online form. The IRS asks for the application at least 45 days before the certificate is needed. A certificate covers one calendar year; earlier years can be certified on the same application. It is a computer-generated letter on Treasury letterhead that certifies residence and nothing else. A foreign claim form sent along is certified only for countries the IRS has an agreement with, which it does not list; otherwise the form is mailed back. So a certification box on a foreign form stays empty and Form 6166 goes with the claim, unless this file says the source country asks for something else.

## Signatures

- Refund application: Claimant — ALL owners for joint holdings; representative only with enclosed PoA (in ink, original). None on the form: the IRS certification of US tax residency (Form 6166) is enclosed in place of a signed section 4.

## Where to send it

- Skatteetaten: Filing of withholding-tax refund applications (persons). Address: Postboks 9200 Grønland, 0134 Oslo, Norway. (read 2026-08-06)

Order of the papers: Signed refund application (all owners for joint holdings); Credit advices per dividend (withholding tax explicitly shown); Chain-of-transactions overview (where applicable); IRS certificate of residence (Form 6166) for each dividend year, one per owner; Power of attorney (if a representative signs).

## After filing

A paper application goes by post and gets no confirmation of receipt; an online applicant gets a receipt, a digital dialogue and the decision digitally. Documentation is not returned — archive before filing.

## The refund

Skatteetaten's refunds page and form RF-1552 ask for the account holder's name and address, the bank's name and address, a Norwegian account number or an IBAN with SWIFT/BIC, a payment currency the account can receive, and a payment reference of at most 20 characters. A US bank account has no IBAN: it is identified by an account number, the bank's SWIFT/BIC and an ABA routing number, and neither the page nor the form offers that in place of an IBAN. Whether Skatteetaten pays to a US account that way, and in which currency, was not found (see the open questions). No cheque is offered. Refunds under NOK 50, interest included, are not paid. Notify Skatteetaten if payment details change.

## If the claim is refused

Complaint/appeal mechanics — Requires tax-authority confirmation.

## Tax that is not refunded: relief in the United States

The United States credits foreign income tax on a dividend against the US tax on that income (IRC § 901, within the limit of § 904), but only tax that is owed under the treaty: the part of the withholding above what the source country may keep is not creditable, whether or not a refund is claimed (Treas. Reg. § 1.901-2(e); the Form 1116 instructions and Publication 514 say the same). So what is not reclaimed in the source country is lost: it cannot be taken as a credit instead. For dividends from Norway the creditable part is 15% of the gross dividend (the treaty rate). The credit is claimed in the US income tax return on Form 1116, or without that form where all foreign income is passive, shown on a payee statement such as Form 1099-DIV, and the creditable tax is no more than USD 300 (USD 600 on a joint return). Box 7 of Form 1099-DIV shows the tax withheld, not the creditable part. The shares must have been held at least 16 days within the 31 days that begin 15 days before the ex-dividend date (§ 901(k)). A foreign refund received after a credit was claimed for the same tax has to be reported to the IRS (§ 905(c): Form 1040-X with a revised Form 1116). US relief, not part of the foreign reclaim.

## Not certain

Say these to the user where they matter; do not fill the gap with a guess.

- A filing of several dividends is not yet spread over the form's three blocks of ten rows, which the form wants summed per year
- Objection route and deadline after rejection — Requires tax-authority confirmation
- Whether the broker supports the at-source documentation regime — Requires custodian confirmation
- Whether Skatteetaten pays a refund to a bank account in the United States, which has no IBAN, on an account number with the bank's SWIFT/BIC, and in which currency, was not found: its refunds page and form RF-1552 offer a Norwegian account or an IBAN with SWIFT/BIC only — Requires tax-authority confirmation
- Nothing official was found on depositary receipts (ADRs) of Norwegian companies: whether a depositary's or a US broker's statement counts as the bank-issued credit advice with the full chain of transactions is not said
- A certificate of residence must be in each owner's name alone. Whether a Form 6166 for spouses who file a joint return names both, and whether Skatteetaten takes such a certificate, was not read on either side
- Skatteetaten's online application was not opened: what a claimant in the United States must give to create a user there is not known
- Whether Form 6166 must be enclosed in original or may be a copy was not found
- The convention was read in the IRS's English text, which has no clause on refund claims, so Norway's five years are used; the Norwegian text at Lovdata was not read
- Which languages Skatteetaten accepts for enclosed documents is not stated (its pages and form are in English, as is Form 6166)
- For which countries the IRS certifies the country's own claim form is not published: the Form 8802 instructions speak of an agreement and name no country
- Whether a tax office asks for an apostille on Form 6166 was not found on an official page; the IRS does not mention one
- The regulation does not ask a taxpayer to pursue a refund that costs more than it brings (§ 1.901-2(e)(5)); the IRS's publications do not repeat that, and how it applies to a small claim was not researched

## Sources

- Application for refund of Norwegian withholding tax under a Double Taxation Treaty (person) — the unnumbered edition read in August 2026, since replaced by RF-1552, Skatteetaten (Norwegian Tax Administration): https://www.skatteetaten.no/globalassets/skjema/alltid/1-refusjonsskjema-skatteavtale-person (read 2026-08-06)
- Refunds of withholding tax on dividends for foreign shareholders, Skatteetaten: https://www.skatteetaten.no/en/person/taxes/get-the-taxes-right/shares-and-securities/about-shares-and-securities/reduced-withholding-tax-on-dividends/refunds/ (read 2026-08-03)
- Reduced withholding tax on future dividends (documentation-requirements regime), Skatteetaten: https://www.skatteetaten.no/en/person/taxes/get-the-taxes-right/shares-and-securities/about-shares-and-securities/reduced-withholding-tax-on-dividends/future-dividends/ (read 2026-08-03)
- NO-US treaty (Oslo, 3 December 1971, with related notes; protocol signed at Oslo on 19 September 1980), official publication of the treaty: https://www.irs.gov/pub/irs-trty/norway.pdf (read 2026-12-22)
- Market Taxation Guide – Norway (equities pages), Clearstream: https://www.clearstream.com/clearstream-en/res-library/market-coverage/market-taxation-guide-norway-1280474 (read 2026-12-15)
- Refunds of withholding tax on dividends for foreign shareholders (as read on 2026-12-20), Skatteetaten (Norwegian Tax Administration): https://www.skatteetaten.no/en/person/taxes/get-the-taxes-right/shares-and-securities/about-shares-and-securities/reduced-withholding-tax-on-dividends/refunds/ (read 2026-12-20)
- Form RF-1552 — Application for refund of Norwegian withholding tax under a Double Taxation Treaty (edition of 3 February 2025), Skatteetaten (Norwegian Tax Administration): https://www.skatteetaten.no/globalassets/skjema/alltid/rf-1552e_20250203_utfyllbar.pdf (read 2026-12-21)
- Refunds of withholding tax on dividends for foreign shareholders (as read for residents of the United States on 2026-12-22), Skatteetaten (Norwegian Tax Administration): https://www.skatteetaten.no/en/person/taxes/get-the-taxes-right/shares-and-securities/about-shares-and-securities/reduced-withholding-tax-on-dividends/refunds/ (read 2026-12-22)
- Reduced withholding tax on future dividends (as read for residents of the United States on 2026-12-22), Skatteetaten (Norwegian Tax Administration): https://www.skatteetaten.no/en/person/taxes/get-the-taxes-right/shares-and-securities/about-shares-and-securities/reduced-withholding-tax-on-dividends/future-dividends/ (read 2026-12-22)
- Instructions for Form 8802, Application for United States Residency Certification (Rev. October 2026), Internal Revenue Service: https://www.irs.gov/instructions/i8802 (read 2026-12-22)
- Instructions for Form 1116, Foreign Tax Credit (Individual, Estate, or Trust), 2025, Internal Revenue Service: https://www.irs.gov/instructions/i1116 (read 2026-12-22)
- 26 CFR § 1.901-2(e), Amount of income tax that is creditable, Electronic Code of Federal Regulations (current to 18 December 2026): https://www.ecfr.gov/current/title-26/section-1.901-2 (read 2026-12-22)
- Publication 514, Foreign Tax Credit for Individuals (2025), Internal Revenue Service: https://www.irs.gov/publications/p514 (read 2026-12-22)
