# Dividend tax of Italy, claimed back by an individual living in the United States

Checked against official pages on 2026-12-22. Not yet read by a second person: compare the steps with the tax office's own instructions before filing.

## In short

- Normal withholding rate: 26%
- Italy may keep: 15% of the gross dividend
- Last day to file: 4 years from the payment date. 48 months (decadence) from the date the tax was levied (prelevamento) — withholding 10-04-2026 → file by 10-04-2030. Date-based, like Denmark: prioritize accordingly.
- Usual route: Refund claim at the tax office
- What is usually reclaimable: 11 percentage points (26% withheld vs 15% treaty cap).
- Minimum amount: No official de minimis; multi-year processing weighs on viability — compare the claim with what the papers cost.
- Several dividends on one claim: yes, limits not confirmed by the tax office. One claim per claimant. Whether it may cover several dividends is not confirmed by the tax office.

Italy withholds 26%; the treaty with the United States caps it at 15%, so individuals reclaim 11 points via the Centro Operativo di Pescara — the universal Form A for dividends (Provvedimento 10-07-2013, also in English) or a simple istanza, with PE/treaty declarations and proof of the actual levy, within a DATE-BASED 48 months from the withholding. No form was agreed between Italy and the United States: the Agenzia publishes the IRS certification of US tax residency (Form 6166) as the US model, so Form 6166 is attached and the certification section of Form A stays empty. Form A has a line for a bank account outside the Economic and Monetary Union, so a US account without IBAN can be given. Processing is notoriously slow (often years), which makes the official intermediaries track for at-source relief the strategically preferred path for future dividends.

## Depositary receipts (ADRs)

Nothing was found from the Agenzia delle Entrate on depositary receipts: no circular, resolution or answer says whether the holder of an ADR can claim the refund for the dividend on the shares behind it. Form A asks for the Italian company that paid, its Italian tax number and the depositary bank that holds the securities, which the holder of an ADR does not know; the broker and the depositary would have to supply them, together with proof of the tax actually levied. No depositary's notice for an Italian ADR was read. The notices of 2026 read for other countries take a long-form claim only from the broker, as participant of the Depository Trust Company, and state a minimum fee of USD 125 per beneficial owner, owed whether or not the claim succeeds; whether a depositary offers that for Italian ADRs is not known.

## Routes

### Treaty rate at source via the Italian intermediary/withholding agent

Lower rate at the moment of payment; depends on custody chain. An official intermediaries track exists for applying convention relief directly: Form A also serves as the application for the treaty rate at source, and with the foreign authority's statement — for a US resident Form 6166 — it goes to the Italian withholding agent, who may apply the rate 'directly, under its own responsibility' (instructions to the forms). Operationally the chain must lodge the documents before payment. Through Clearstream this is a standing arrangement: the beneficial owner signs a one-time master instruction (tax identification number required) and supplies an original certificate of residence every year, valid for the calendar year and until 31 March of the next. Whether a US broker's chain uses it — Requires custodian confirmation.
- Practical deadline: Clearstream: documents by 10:00 CET on the ex-date of the first dividend; without them 26% is withheld.

### Quick refund

Quick refund through the bank; requires custodian confirmation. The Italian tax authority offers none, but the custody chain can: Clearstream refunds the 11 points to treaty residents who missed relief at source, on the same documents (the one-time master instruction signed by the owner and an original certificate of residence covering the ex-date). Whether the broker's chain passes this on — Requires custodian confirmation.
- Practical deadline: Clearstream: 10:00 CET on the eighth calendar day of the month after the payment month; paid around the tenth of that month.

### Refund assembled by a custodian / service provider

Refund through the bank or custodian; requires custodian confirmation. Service providers assemble and lodge the same Pescara claim on behalf of clients — reflective of the underlying direct procedure. Clearstream offers it to its client banks for treaty-resident individuals but advises them to use relief at source or the quick refund instead: one refund claim (Domanda di Rimborso) per dividend and owner with the home tax authority's attestation, a fixed-template power of attorney from the owner to Clearstream, original credit advices from every intermediary and a copy of the owner's ID.
- Practical deadline: Clearstream needs the documents three months before the four-year statutory deadline.
- How long it takes: No estimate; Clearstream says possibly several years.

### Direct refund claim to the Centro Operativo di Pescara

Refund claim at the tax office; available. The beneficial owner files Form A (Provvedimento 10-07-2013) or a simple istanza with the Centro Operativo di Pescara within 48 months of the levy, in two copies (one for Pescara, one for the claimant): Form 6166 attached as the residence attestation, PE/treaty-condition declarations, and documentation proving the actual levy. The forms' own instructions give the address: via Rio Sparto 21, 65129 Pescara, with a fax number and the e-mail address cop.pescara.rimborsinonresidenti@agenziaentrate.it; whether a claim sent by e-mail alone is validly filed is not said.
- How: By post to the Centro Operativo di Pescara, via Rio Sparto 21, 65129 Pescara
- How long it takes: Notoriously slow — frequently many years (secondary; no official SLA).

## Steps

1. **Identify the dividend and the Italian security** (claimant). Check that the ISIN begins with IT; verify US residence and beneficial ownership.
2. **Compute the reclaimable excess** (claimant). Reclaimable = withheld − (gross × 15%). Example: EUR 1,000 gross, EUR 260 withheld → 260 − 150 = EUR 110 reclaimable; residual EUR 150 → US foreign tax credit, Form 1116 (creditable: 15%). Factor the multi-year processing horizon into commercial viability.
3. **Choose the route** (claimant). For the dividend at hand: the Pescara refund (48-month date-based clock). In parallel: where the chain supports the intermediaries track, lodge documentation so future dividends are relieved at source and never enter the slow refund queue.
4. **Prepare Form A (dividends) or an istanza** (claimant). Assemble the claim on Form A (Provvedimento del 10 luglio 2013, dividend form, English version) or as a simple istanza. Form A asks for the foreign tax number (for a US resident the Social Security number (SSN) or ITIN), an Italian tax number 'if issued', the Italian company that paid and its Italian tax number, the depositary bank, a line per dividend (business year, payment date, number of shares, dividend per share, gross, tax paid in Italy, tax due, refund requested), the treaty basis (Art. 10(2)(b) of the IT-US treaty), the payment method, the PE declaration and other treaty conditions. The forms are not compulsory.
5. **Obtain IRS Form 6166 for the year of the dividend** (tax office of the home country). The certification section of Form A is for the tax authority of the country of residence and stays empty. Apply to the US Internal Revenue Service (IRS) on Form 8802 for Form 6166 and attach it: the Agenzia lists 'Certificato di residenza - Mod. n. 6166' as the model for the United States, and its questions and answers accept a certificate on the home authority's own model that attests residence under the treaty for the tax period or at its date of issue. For a refund the attestation may refer to several years; Form 6166 names one, so ask for each dividend year. EY reports an unpublished ruling of December 2017 in which the Agenzia took a Form 6166 in place of that section for a US company claiming relief at source.
6. **Collect proof of the actual levy** (bank or broker). Documentation must prove the ACTUAL levy of the Italian tax (documentazione atta a comprovare il prelievo effettivo).
7. **File with the Centro Operativo di Pescara** (claimant). Post the package to the Centro Operativo di Pescara, via Rio Sparto 21, 65129 Pescara (the address in the forms' instructions; confirm it against the official 'Trova l'ufficio' directory); registered mail recommended (from experience, not an official rule). Deadline: 48 months from the levy date (date-based).
8. **Track the (long) Pescara queue** (claimant). Expect multi-year processing; answer information requests; keep the claim file alive.
9. **Receive and check the refund** (claimant). Match refund to the claim. Form A's payment section takes, for an account outside the Economic and Monetary Union, the bank account details and the address of the financial institution, for which the BIC is an alternative; the currency of the payment is not stated.
10. **The tax that stays abroad: the US return** (claimant). The United States credits foreign income tax on a dividend against the US tax on that income (IRC § 901, within the limit of § 904), but only tax that is owed under the treaty: the part of the withholding above what the source country may keep is not creditable, whether or not a refund is claimed (Treas. Reg. § 1.901-2(e); the Form 1116 instructions and Publication 514 say the same). So what is not reclaimed in the source country is lost: it cannot be taken as a credit instead. For dividends from Italy the creditable part is 15% of the gross dividend (the treaty rate). The credit is claimed in the US income tax return on Form 1116, or without that form where all foreign income is passive, shown on a payee statement such as Form 1099-DIV, and the creditable tax is no more than USD 300 (USD 600 on a joint return). Box 7 of Form 1099-DIV shows the tax withheld, not the creditable part. The shares must have been held at least 16 days within the 31 days that begin 15 days before the ex-dividend date (§ 901(k)). A foreign refund received after a credit was claimed for the same tax has to be reported to the IRS (§ 905(c): Form 1040-X with a revised Form 1116). US relief, not part of the foreign reclaim.

## Forms

- **Standard model (Provv. 10-07-2013) / istanza**, Refund claim under a double-taxation convention (dividends) (Agenzia delle Entrate): https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/soggetti-non-residenti-in-italia-cittadini. Per claimant; bundling across dividends — Requires tax-authority confirmation. original needed.

## Documents

- **Documentation proving the actual levy of the tax** (mandatory; from: Broker / account bank / withholding agent). 
- **IRS Form 6166 (certification of US tax residency), attached to the claim** (mandatory; from: US Internal Revenue Service (IRS)). 
- **Dividend/custody statements** (mandatory; from: Broker / account bank). 
- **Authorisation (representative filing)** (conditional; from: Claimant). Representative files. Formalities — Not publicly confirmed.

## Proof of residence

Attestation of residence for tax purposes by the competent US authority on its own model, attached to the claim: the IRS certification of US tax residency (Form 6166), which the Agenzia itself lists as the model for the United States. It must attest residence under the treaty in the tax period of the dividend or at its date of issue.

- Complete the model/istanza
- Apply to the US Internal Revenue Service (IRS) on Form 8802 for Form 6166 for each dividend year and attach it to the claim
- Enclose with the levy evidence

Per claim

The United States: the IRS certifies residence with a letter of its own, Form 6166, applied for on Form 8802 (instructions of October 2026). The fee is USD 105 per application for an individual, whatever the number of countries, years and certificates asked for on it; it is paid at Pay.gov and the form goes by mail, by fax or through the IRS's online form. The IRS asks for the application at least 45 days before the certificate is needed. A certificate covers one calendar year; earlier years can be certified on the same application. It is a computer-generated letter on Treasury letterhead that certifies residence and nothing else. A foreign claim form sent along is certified only for countries the IRS has an agreement with, which it does not list; otherwise the form is mailed back. So a certification box on a foreign form stays empty and Form 6166 goes with the claim, unless this file says the source country asks for something else.

## Signatures

- Model / istanza: Claimant (or representative) (in ink, original). None on the form: Form 6166 is attached instead.

## Where to send it

- Agenzia delle Entrate — Centro Operativo di Pescara: Filing of convention refund claims by non-residents. Address: Centro Operativo di Pescara, via Rio Sparto, 21, 65129 Pescara, Italy. Note: The address is printed in the instructions to the forms of 2013, not on the Agenzia's web pages; the form agreed with Germany prints postcode 65100. Confirm against the office directory before posting. (read 2026-12-20)

Order of the papers: Signed model / istanza; IRS Form 6166; Documentation proving the actual levy; Dividend/custody statements; Authorisation (representative filing).

## After filing

Postal; expect a very long queue (often years, according to secondary sources).

## The refund

Form A's section 'Payment method (for refunds)' asks for the financial institution and the account holder, and then either BIC and IBAN (inside the Economic and Monetary Union) or, outside it, the 'bank account details' and the address of the financial institution, for which the BIC is an alternative. So a US account without IBAN is foreseen: account number with the bank's SWIFT/BIC or address (the form has no field named for an ABA routing number). The account is the claimant's own unless a proxy collects, whose original power of attorney, with translation, then goes to Pescara. No cheque is offered and the currency is not stated.

## If the claim is refused

Silence beyond the statutory period constitutes silent refusal appealable to the tax courts — Requires tax-authority confirmation; ask an adviser.

## Tax that is not refunded: relief in the United States

The United States credits foreign income tax on a dividend against the US tax on that income (IRC § 901, within the limit of § 904), but only tax that is owed under the treaty: the part of the withholding above what the source country may keep is not creditable, whether or not a refund is claimed (Treas. Reg. § 1.901-2(e); the Form 1116 instructions and Publication 514 say the same). So what is not reclaimed in the source country is lost: it cannot be taken as a credit instead. For dividends from Italy the creditable part is 15% of the gross dividend (the treaty rate). The credit is claimed in the US income tax return on Form 1116, or without that form where all foreign income is passive, shown on a payee statement such as Form 1099-DIV, and the creditable tax is no more than USD 300 (USD 600 on a joint return). Box 7 of Form 1099-DIV shows the tax withheld, not the creditable part. The shares must have been held at least 16 days within the 31 days that begin 15 days before the ex-dividend date (§ 901(k)). A foreign refund received after a credit was claimed for the same tax has to be reported to the IRS (§ 905(c): Form 1040-X with a revised Form 1116). US relief, not part of the foreign reclaim.

## Not certain

Say these to the user where they matter; do not fill the gap with a guess.

- Centro Operativo di Pescara postal address: taken from the instructions to the forms of 2013 (via Rio Sparto 21, 65129 Pescara) — confirm against the official office directory before posting
- Refund to a US account: the currency, and whether the account number with the bank's BIC or address is enough in practice — Requires tax-authority confirmation
- Bundling of multiple dividends/years per model — Requires tax-authority confirmation
- Whether the connected chain uses Clearstream's relief-at-source and quick-refund services for individuals resident in the United States — Requires custodian confirmation
- What the file 'Certificato di residenza - Mod. n. 6166' on the Agenzia's page for the United States contains (a specimen or instructions): it is a scan dated 28 May 2003 without a text layer and was not read
- Whether the Centro Operativo di Pescara wants the original Form 6166 or takes a copy, and whether one for the dividend's own year is required or one issued later is enough (the Agenzia's answer says: the tax period or the date of issue); whether an Italian translation is wanted is not said — Requires tax-authority confirmation
- ADRs: nothing official was found on whether the holder of an ADR can claim, or on the proof — Requires tax-authority confirmation
- Whether Pescara takes a claim by e-mail (the address is printed in the instructions to the forms) or only on paper — Requires tax-authority confirmation
- For which countries the IRS certifies the country's own claim form is not published: the Form 8802 instructions speak of an agreement and name no country
- Whether a tax office asks for an apostille on Form 6166 was not found on an official page; the IRS does not mention one
- The regulation does not ask a taxpayer to pursue a refund that costs more than it brings (§ 1.901-2(e)(5)); the IRS's publications do not repeat that, and how it applies to a small claim was not researched

## Sources

- Convenzioni contro le doppie imposizioni — Soggetti non residenti in Italia (cittadini), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/soggetti-non-residenti-in-italia-cittadini (read 2026-08-06)
- Il Centro Operativo di Pescara (contact page), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/-/il-centro-operativo-di-pescara (read 2026-08-06)
- Convenzioni — Soggetti non residenti in Italia (intermediari), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/soggetti-non-residenti-in-italia-intermediari (read 2026-08-06)
- IT-US treaty (Washington, 25 August 1999, with protocol and exchange of notes; amended before entry into force by an exchange of notes of 10 April 2006 and 27 February 2007), official publication of the treaty: https://home.treasury.gov/system/files/131/Treaty-Italy-8-24-1999.pdf (read 2026-12-22)
- Market Taxation Guide – Italy (equities pages), Clearstream: https://www.clearstream.com/clearstream-en/res-library/market-coverage/market-taxation-guide-italy-1279886 (read 2026-12-15)
- Provvedimento Prot. 2013/84404 of 10 July 2013 (forms A-F with instructions); Conventions for the avoidance of double taxation (English page with Form A), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/web/english/nse/individuals/double-taxation-relief/conventions-for-the-avoidance-of-double-taxation (read 2026-12-20)
- Convenzioni contro le doppie imposizioni — Risposte alle domande più frequenti, Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/faq-convenzioni-contro-le-doppie-imposizioni-cittadini (read 2026-12-20)
- Convenzioni contro le doppie imposizioni — Modelli e istruzioni; Stati Uniti ('Certificato di residenza - Mod. n. 6166'), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/modelli-e-istruzioni/stati-uniti (read 2026-12-22)
- Form A — Dividends (English version; Provvedimento of 10 July 2013), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/documents/180690/1186121/Form+A-Dividends_FORM_A.pdf/d227220b-5036-e08e-856c-b0280c42b30c?t=1510065091867 (read 2026-12-22)
- Instructions for filling in Forms A, B, C and D (file of 23 June 2017), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/documents/180690/1186121/Instructions+for+filling+in+forms+ABCD_ABCD_instruction.pdf/8ad3a56d-d6ea-3ece-8602-6f0a10455a80?t=1510065885435 (read 2026-12-22)
- Protocol to the Convention between the United States and Italy signed on 25 August 1999, Article 5 (English text), with the US Treasury's Technical Explanation, US Department of the Treasury (publication of the treaty text): https://home.treasury.gov/system/files/131/Treaty-Italy-8-24-1999.pdf (read 2026-12-22)
- Instructions for Form 8802, Application for United States Residency Certification (Rev. October 2026), Internal Revenue Service: https://www.irs.gov/instructions/i8802 (read 2026-12-22)
- Instructions for Form 1116, Foreign Tax Credit (Individual, Estate, or Trust), 2025, Internal Revenue Service: https://www.irs.gov/instructions/i1116 (read 2026-12-22)
- 26 CFR § 1.901-2(e), Amount of income tax that is creditable, Electronic Code of Federal Regulations (current to 18 December 2026): https://www.ecfr.gov/current/title-26/section-1.901-2 (read 2026-12-22)
- Publication 514, Foreign Tax Credit for Individuals (2025), Internal Revenue Service: https://www.irs.gov/publications/p514 (read 2026-12-22)
- Not an official source: Practitioner evidence on Italian processing (read 2026-08-06)
- Not an official source: EY Global Tax Alert of 2 March 2018: Italian tax authorities clarify requirements to benefit from the reduced treaty rate on dividends under the Italy-US treaty: https://globaltaxnews.ey.com/news/2018-5362-italian-tax-authorities-clarify-requirements-to-benefit-from-reduced-treaty-rate-on-dividends-under-italy-us-treaty (read 2026-12-22)
- Not an official source: DTC Important Notices, category 'Distributions, Tax Relief' (notices of 2026 for ADRs of French, Swiss, Japanese and Spanish companies): https://www.dtcc.com/legal/important-notices (read 2026-12-22)
