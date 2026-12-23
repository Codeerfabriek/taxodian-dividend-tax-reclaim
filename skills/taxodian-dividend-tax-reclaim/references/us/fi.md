# Dividend tax of Finland, claimed back by an individual living in the United States

Checked against official pages on 2026-12-22. Not yet read by a second person: compare the steps with the tax office's own instructions before filing.

## In short

- Normal withholding rate: 30%
- Finland may keep: 15% of the gross dividend
- Last day to file: 31 December of year 3 after the year of payment. Within three calendar years after the year in which the tax was withheld (withholding 2026 → file by 31-12-2029). Refunds cannot be requested until AFTER the year of payment.
- Usual route: Refund claim at the tax office
- What is usually reclaimable: 15 percentage points at the standard 30% rate; 20 points when the 35% undocumented-nominee rate applied (TRACE).
- Minimum amount: OFFICIAL de minimis: excess withholding under EUR 10 per year is not refunded (vero.fi).
- Several dividends on one claim: yes. Form 6164e takes one payment; every further payment goes on its enclosure 6167e.

Finland withholds 30% (35% from holders of nominee-registered shares whose details the payer lacks, under TRACE); the treaty with the United States caps it at 15%. Individuals reclaim with form 6164e (+ 6167e for several payments), filed after the payment year and within three calendar years, in MyTax (a foreign user signs in with the Finnish Authenticator app) or on paper to P.O. Box 560, FI-00052 VERO (address on the form). The certification section of the form stays empty: the IRS certification of US tax residency (Form 6166), issued for the year of the dividend, is enclosed, which the instructions to the form allow. Refunds under EUR 10 a year are not paid (official de minimis). Where the custody chain includes an Authorised Intermediary, register investor documentation once and future dividends are withheld at 15% at source. Refunds are paid in euros; for an account outside SEPA, such as a US account, the form takes a clearing code, the bank's name and address and the account number in place of an IBAN.

## Depositary receipts (ADRs)

Finland does not turn the holder of an ADR away, as Denmark does: the Tax Administration's instructions to the refund form for corporate entities (6163e) say that an application for a dividend paid on the basis of a depositary receipt carries an attachment explaining the matter and a dividend voucher addressed to the holder of the depositary receipt. The instructions to the individual's form 6164e have no such section, so that the same holds for an individual is a reading, not a statement. Whether a US broker's statement counts as that voucher, and whether 30% or 35% was withheld on the shares behind the ADR, was not found. No depositary's notice for a Finnish ADR was read; the notices of 2026 read for other countries take a long-form claim only from the broker, as participant of the Depository Trust Company, and state a minimum fee of USD 125 per beneficial owner, owed whether or not the claim succeeds. Whether a depositary files for Finnish ADRs at all is not known.

## Routes

### Treaty rate at source via an Authorised Intermediary (TRACE)

Lower rate at the moment of payment; depends on custody chain. Officially available where the custody chain includes a registered Authorised Intermediary and the investor is documented (investor self-declaration); undocumented nominee holders are withheld at 35% instead. Whether the broker's chain has an AI — Requires custodian confirmation. Clearstream applies the same condition: for client assets its account holder must itself be an Authorised Intermediary and report each payment in a pooled breakdown one business day after the record date.
- How: Investor documentation registered with the AI before payment

### Payer correction during the payment year

Quick refund through the bank; requires custodian confirmation. Within the TRACE regime the payer/AI can correct over-withholding during the payment year (the form itself notes refunds from Vero start only AFTER the payment year — the in-year window belongs to the payer). Availability through the connected chain — Requires custodian confirmation. Clearstream offers it on the same Authorised Intermediary condition.
- Practical deadline: Only during the calendar year of payment; Clearstream takes requests between 1 June and 1 November and pays about six weeks after the documents.

### Refund assembled by a custodian / service provider

Refund through the bank or custodian; requires custodian confirmation. Service providers file the same 6164e claim as agents (section 6 of the form + letter of authorisation) — reflective of the underlying direct procedure. Clearstream offers it to its client banks for individuals: form 6164e (plus 6167e for more than one dividend), a certificate of residence or the home tax authority's certification on 6164e, and powers of attorney and credit advices for every link in the chain — all originals, per claim.
- Practical deadline: Clearstream needs the documents four months before the statutory deadline; claims are processed only from the start of the year after the dividend.
- How long it takes: About six months from receipt by the Finnish tax authority (Clearstream's estimate).

### Direct refund with form 6164e to Vero

Refund claim at the tax office; available. The beneficial owner files 6164e (enclosure 6167e for several payments) in MyTax or on paper to P.O. Box 560, FI-00052 VERO. In MyTax a foreign user identifies with the Finnish Authenticator app, after registering a foreign identifier and verifying identity; the EU's eIDAS sign-in is not open to a US resident. Whether a US individual gets through that registration was not found, and the paper form is always open; attachments to a paper form go on paper too. Print from tax.fi; no photocopies (OCR processing).
- How: MyTax (subject to access) or paper by post
- Practical deadline: Not before the end of the payment year.

## Steps

1. **Identify the dividend and the Finnish security** (claimant). Check that the ISIN begins with FI; a 35% withholding signals an UNDOCUMENTED nominee holding under TRACE — larger reclaim, and a prompt to document the investor with the chain's AI for future payments.
2. **Compute the reclaimable excess (EUR 10 de minimis)** (claimant). Reclaimable = withheld − (gross × 15%). Example: EUR 1,000 gross at 30% → 300 − 150 = EUR 150. OFFICIAL de minimis: excess under EUR 10 per year is not refunded — mark such cases ineligible, not merely uneconomic.
3. **Choose the route** (claimant). Vero refunds start only AFTER the payment year: in-year over-withholding belongs to the payer/AI correction window (chain-dependent). Schedule the 6164e filing for after 31 December of the payment year; deadline three calendar years later.
4. **Prepare 6164e (+ 6167e)** (claimant). Fill in 6164e: family and given name, tax identification number (the Social Security number (SSN) or ITIN), date of birth (ddmmyyyy), country of residence, payer ISIN, payment date, shares, gross/withheld/requested amounts in euros-and-cents split, the dividends, direct-shareholding and tax-treaty checkboxes, and section 5 for the refund account. A US account is outside SEPA: give a country-specific clearing code, the name and address of the receiving bank, the account holder's name and the account number in place of IBAN and BIC. Several payments → enclosure 6167e. Print from tax.fi-quality PDFs — no photocopies.
5. **Obtain IRS Form 6166 for the year of the dividend** (tax office of the home country). Apply to the US Internal Revenue Service (IRS) on Form 8802 for Form 6166 for the calendar year of the dividend; earlier years can be asked for on the same application. Leave the 'Certificate of Fiscal Residence' section of 6164e empty, tick the checkbox that a certificate issued by local authorities is enclosed, and enclose Form 6166: the instructions to the form accept a separate certificate issued by the tax authority for the tax year the application concerns.
6. **Claimant signs (agent: section 6 + authorisation letter)** (claimant). Sign with printed name and date. When an agent files: complete section 6 and enclose the letter of authorisation (checkbox 6.9). The undersigned also declares no Finnish permanent establishment and no prior refund for the same tax.
7. **File in MyTax or post to Vero** (claimant). Post to: Finnish Tax Administration, P.O. Box 560, FI-00052 VERO, Finland (address printed on the form) — or file in MyTax where the claimant has access. Deadline: After the payment year; within three calendar years after the withholding year.
8. **Receive and check the EUR refund** (claimant). Match refund to the claim; sub-EUR-10 non-payouts are expected per the de minimis.
9. **Document the investor with the chain's AI for future dividends** (bank or broker). Where the chain includes a registered AI, lodge the investor documentation so future dividends are withheld at 15% at source (and never at the 35% undocumented rate).
10. **The tax that stays abroad: the US return** (claimant). The United States credits foreign income tax on a dividend against the US tax on that income (IRC § 901, within the limit of § 904), but only tax that is owed under the treaty: the part of the withholding above what the source country may keep is not creditable, whether or not a refund is claimed (Treas. Reg. § 1.901-2(e); the Form 1116 instructions and Publication 514 say the same). So what is not reclaimed in the source country is lost: it cannot be taken as a credit instead. For dividends from Finland the creditable part is 15% of the gross dividend (the treaty rate). The credit is claimed in the US income tax return on Form 1116, or without that form where all foreign income is passive, shown on a payee statement such as Form 1099-DIV, and the creditable tax is no more than USD 300 (USD 600 on a joint return). Box 7 of Form 1099-DIV shows the tax withheld, not the creditable part. The shares must have been held at least 16 days within the 31 days that begin 15 days before the ex-dividend date (§ 901(k)). A foreign refund received after a credit was claimed for the same tax has to be reported to the IRS (§ 905(c): Form 1040-X with a revised Form 1116). US relief, not part of the foreign reclaim.

## Forms

- **6164e**, Application for refund of Finnish withholding tax — individual applicant (Vero): https://www.vero.fi/contentassets/c10f3e2f303547d0852d1acb971234a1/6164ev24_ws.pdf. Per claimant per claim; one payment on 6164e, additional payments on 6167e. original needed.
- **6167e**, Specification of dividend payments (enclosure for multiple batches) (Vero): https://www.vero.fi/globalassets/lomakkeet/6167ev20_ws.pdf. Enclosure to 6164e when more than one dividend payment is claimed. original needed.

## Documents

- **IRS Form 6166 (certification of US tax residency) for the year of the dividend** (mandatory; from: US Internal Revenue Service (IRS)). Enclosure checkbox on the form; the claim is incomplete without it. The certification section on 6164e itself stays empty.
- **Dividend statements supporting sections 3 / 6167e** (conditional; from: Broker / account bank). Vero may request evidence during processing.
- **Letter of authorisation (agent filing, checkbox 6.9)** (conditional; from: Claimant). Agent completes section 6. Original needed.

## Proof of residence

A separate certificate of fiscal residence issued by the claimant's tax authority for the tax year the application concerns, enclosed with 6164e — for a US resident the IRS certification of US tax residency (Form 6166). The instructions to the form give this as the alternative to having the form's own 'Certificate of Fiscal Residence' section filled in. They do not name Form 6166. A document of a municipality or population register is not accepted.

- Apply to the US Internal Revenue Service (IRS) on Form 8802 for Form 6166 for the year of the dividend
- Tick the enclosure checkbox on 6164e
- Enclose the certificate with the filing

Covering the withholding period claimed

Whether one certificate covers all payments of a year — Requires tax-authority confirmation. The United States: the IRS certifies residence with a letter of its own, Form 6166, applied for on Form 8802 (instructions of October 2026). The fee is USD 105 per application for an individual, whatever the number of countries, years and certificates asked for on it; it is paid at Pay.gov and the form goes by mail, by fax or through the IRS's online form. The IRS asks for the application at least 45 days before the certificate is needed. A certificate covers one calendar year; earlier years can be certified on the same application. It is a computer-generated letter on Treasury letterhead that certifies residence and nothing else. A foreign claim form sent along is certified only for countries the IRS has an agreement with, which it does not list; otherwise the form is mailed back. So a certification box on a foreign form stays empty and Form 6166 goes with the claim, unless this file says the source country asks for something else.

## Signatures

- Form 6164e: Claimant (or agent with enclosed letter of authorisation) (in ink, original). Signature + printed name + date; OCR forms — no photocopies.

## Where to send it

- Finnish Tax Administration (Vero): Paper filing of 6164e refund applications (individuals). Address: P.O. Box 560, FI-00052 VERO, Finland. (read 2026-08-06)
- Vero — MyTax: Electronic filing alternative (a foreign user signs in with the Finnish Authenticator app). Online: https://www.vero.fi/en/e-file/mytax/. (read 2026-08-06)

Order of the papers: Signed 6164e; 6167e enclosure (multiple payments); IRS Form 6166 for the year of the dividend; Letter of authorisation (agent filing).

## After filing

Vero may request further evidence during processing; respond where possible.

## The refund

Paid in euros, whatever the currency of the account. A US account has no IBAN: for a payment outside SEPA section 5 of form 6164e asks for a country-specific clearing code, the name and address of the receiving bank, the account holder's name and the account number (the instructions to the form, updated 27 October 2026). Whether the clearing code of a US bank is its ABA routing number, and whether the bank's SWIFT/BIC is wanted as well, is not said. A cheque is not mentioned. Excess under EUR 10 a year is not refunded.

## If the claim is refused

Appeal mechanics against a refund decision — Requires tax-authority confirmation.

## Tax that is not refunded: relief in the United States

The United States credits foreign income tax on a dividend against the US tax on that income (IRC § 901, within the limit of § 904), but only tax that is owed under the treaty: the part of the withholding above what the source country may keep is not creditable, whether or not a refund is claimed (Treas. Reg. § 1.901-2(e); the Form 1116 instructions and Publication 514 say the same). So what is not reclaimed in the source country is lost: it cannot be taken as a credit instead. For dividends from Finland the creditable part is 15% of the gross dividend (the treaty rate). The credit is claimed in the US income tax return on Form 1116, or without that form where all foreign income is passive, shown on a payee statement such as Form 1099-DIV, and the creditable tax is no more than USD 300 (USD 600 on a joint return). Box 7 of Form 1099-DIV shows the tax withheld, not the creditable part. The shares must have been held at least 16 days within the 31 days that begin 15 days before the ex-dividend date (§ 901(k)). A foreign refund received after a credit was claimed for the same tax has to be reported to the IRS (§ 905(c): Form 1040-X with a revised Form 1116). US relief, not part of the foreign reclaim.

## Not certain

Say these to the user where they matter; do not fill the gap with a guess.

- MyTax from the United States: whether a US individual can complete the registration for the Finnish Authenticator app (identity verification with a US passport), or whether paper is the only practical way — Requires tax-authority confirmation
- Whether one residence certificate covers all payments of a year — Requires tax-authority confirmation
- Connected chain's Authorised Intermediary status (at-source and in-year correction) — Requires custodian confirmation
- Form edition: Clearstream reports (December 2025) a planned new 6164e requiring proof of the dividend and the tax withheld — take the form from vero.fi
- Whether a copy of Form 6166 is enough for the Finnish Tax Administration or the original is wanted, and whether it must be the one for the dividend's own year: the instructions say 'for the tax year that the application concerns' and nothing about originals — Requires tax-authority confirmation
- Whether the 'clearing code' asked for an account outside SEPA is the ABA routing number of a US bank, and whether a dollar account is credited without more (the refund is paid in euros) — Requires tax-authority confirmation
- ADRs: the guidance on depositary receipts is in the instructions to the corporate form only. Whether it holds for an individual, whether a US broker's statement is a 'dividend voucher addressed to the holder', and which rate was withheld on the underlying shares — Requires tax-authority confirmation
- The language of enclosures is not prescribed on the pages read; forms 6164e and 6167e exist in English, and the language of the form decides the language of the decision
- For which countries the IRS certifies the country's own claim form is not published: the Form 8802 instructions speak of an agreement and name no country
- Whether a tax office asks for an apostille on Form 6166 was not found on an official page; the IRS does not mention one
- The regulation does not ask a taxpayer to pursue a refund that costs more than it brings (§ 1.901-2(e)(5)); the IRS's publications do not repeat that, and how it applies to a small claim was not researched

## Sources

- Form 6164e — Application for refund of Finnish withholding tax (individual applicant), Vero (Finnish Tax Administration): https://www.vero.fi/contentassets/c10f3e2f303547d0852d1acb971234a1/6164ev24_ws.pdf (read 2026-08-06)
- Application for refund of Finnish withholding tax — individual (6164e, 6167e), Vero: https://www.vero.fi/en/About-us/contact-us/forms/descriptions/application_for_refund_of_finnish_withh/ (read 2026-08-03)
- TRACE / Authorised Intermediary regime (at-source relief; 35% for unidentified holders), Vero: https://www.vero.fi/en/businesses-and-corporations/business-operations/financial-sector/ (read 2026-08-05)
- FI-US treaty (Helsinki, 21 September 1989; amending Protocol signed at Helsinki on 31 May 2006), official publication of the treaty: https://www.irs.gov/pub/irs-trty/finlandprot06.pdf (read 2026-12-22)
- Market Taxation Guide – Finland (equities pages), Clearstream: https://www.clearstream.com/clearstream-en/res-library/market-coverage/market-taxation-guide-finland--1279400 (read 2026-12-15)
- Form 6164e + Enclosure 6167e — filling instructions; Paying dividends, interest and royalties to foreign beneficiaries, Finnish Tax Administration (vero.fi): https://www.vero.fi/en/About-us/contact-us/forms/filling-instructions/form_6164e__enclosure_6167e_application2/ (read 2026-12-20)
- Filling instructions: Form 6164e (enclosure 6167e), application for refund of Finnish withholding tax, individual applicant (page updated 27 October 2026), Finnish Tax Administration (Vero): https://www.vero.fi/en/About-us/contact-us/forms/filling-instructions/form_6164e__enclosure_6167e_application2/ (read 2026-12-22)
- Digitalisation of tax-at-source applications (page updated 23 November 2026), Finnish Tax Administration (Vero): https://www.vero.fi/en/businesses-and-corporations/business-operations/financial-sector/digitalisation-of-tax-at-source-applications/ (read 2026-12-22)
- Filling instructions: Form 6163e (enclosure 6167e), corporate entities — section 'Depositary receipts (such as ADR)' (page updated 27 October 2026), Finnish Tax Administration (Vero): https://www.vero.fi/en/About-us/contact-us/forms/filling-instructions/form-6163e-enclosure-6167e-application/ (read 2026-12-22)
- Paying dividends, interest and royalties to non-residents (page updated 12 September 2025), Finnish Tax Administration (Vero): https://www.vero.fi/en/individuals/tax-cards-and-tax-returns/moving_away_from_finland/paying_dividends_interest_and_royalties/ (read 2026-12-22)
- Convention between the United States and Finland of 21 September 1989 and Protocol of 31 May 2006 — searched for a period for refund claims, Internal Revenue Service (publication of the treaty texts): https://www.irs.gov/pub/irs-trty/finland.pdf (read 2026-12-22)
- Instructions for Form 8802, Application for United States Residency Certification (Rev. October 2026), Internal Revenue Service: https://www.irs.gov/instructions/i8802 (read 2026-12-22)
- Instructions for Form 1116, Foreign Tax Credit (Individual, Estate, or Trust), 2025, Internal Revenue Service: https://www.irs.gov/instructions/i1116 (read 2026-12-22)
- 26 CFR § 1.901-2(e), Amount of income tax that is creditable, Electronic Code of Federal Regulations (current to 18 December 2026): https://www.ecfr.gov/current/title-26/section-1.901-2 (read 2026-12-22)
- Publication 514, Foreign Tax Credit for Individuals (2025), Internal Revenue Service: https://www.irs.gov/publications/p514 (read 2026-12-22)
- Not an official source: DTC Important Notices, category 'Distributions, Tax Relief' (notices of 2026 for ADRs of French, Swiss, Japanese and Spanish companies): https://www.dtcc.com/legal/important-notices (read 2026-12-22)
