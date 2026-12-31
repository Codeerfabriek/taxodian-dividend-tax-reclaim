# Dividend tax of Italy, claimed back by an individual living in Germany

Checked against official pages on 2026-12-20. Not yet read by a second person: compare the steps with the tax office's own instructions before filing.

## In short

- Normal withholding rate: 26%
- Italy may keep: 15% of the gross dividend
- Last day to file: 4 years from the payment date. 48 months (decadence) from the date the tax was levied (prelevamento) — withholding 10-04-2026 → file by 10-04-2030. Date-based, like Denmark: prioritize accordingly.
- Usual route: Refund claim at the tax office
- What is usually reclaimable: 11 percentage points (26% withheld vs 15% treaty cap).
- Minimum amount: No official de minimis; multi-year processing weighs on viability — compare the claim with what the papers cost.
- Several dividends on one claim: yes, limits not confirmed by the tax office. One claim per claimant. Whether it may cover several dividends is not confirmed by the tax office.

Italy withholds 26%; the treaty with Germany caps it at 15%, so individuals reclaim 11 points via the Centro Operativo di Pescara — the standard model (Provvedimento 10-07-2013) or a simple istanza, with the residence attestation of the German tax office (Finanzamt), PE/treaty declarations and proof of the actual levy, within a DATE-BASED 48 months from the withholding. Processing is notoriously slow (often years), which makes the official intermediaries track for at-source relief the strategically preferred path for future dividends.

## Routes

### Treaty rate at source via the Italian intermediary/withholding agent

Lower rate at the moment of payment; depends on custody chain. An official intermediaries track exists for applying convention relief directly; operationally the chain must lodge residence documentation before payment. Through Clearstream this is a standing arrangement: the beneficial owner signs a one-time master instruction (tax identification number required) and supplies an original certificate of residence every year, valid for the calendar year and until 31 March of the next. Whether the broker's chain uses it — Requires custodian confirmation.
- Practical deadline: Clearstream: documents by 10:00 CET on the ex-date of the first dividend; without them 26% is withheld.

### Quick refund

Quick refund through the bank; requires custodian confirmation. The Italian tax authority offers none, but the custody chain can: Clearstream refunds the 11 points to treaty residents who missed relief at source, on the same documents (the one-time master instruction signed by the owner and an original certificate of residence covering the ex-date). Whether the broker's chain passes this on — Requires custodian confirmation.
- Practical deadline: Clearstream: 10:00 CET on the eighth calendar day of the month after the payment month; paid around the tenth of that month.

### Refund assembled by a custodian / service provider

Refund through the bank or custodian; requires custodian confirmation. Service providers assemble and lodge the same Pescara claim on behalf of clients — reflective of the underlying direct procedure. Clearstream offers it to its client banks for treaty-resident individuals but advises them to use relief at source or the quick refund instead: one refund claim (Domanda di Rimborso) per dividend and owner with the home tax authority's attestation, a fixed-template power of attorney from the owner to Clearstream, original credit advices from every intermediary and a copy of the owner's ID.
- Practical deadline: Clearstream needs the documents three months before the four-year statutory deadline.
- How long it takes: No estimate; Clearstream says possibly several years.

### Direct refund claim to the Centro Operativo di Pescara

Refund claim at the tax office; available. The beneficial owner files the standard model (Provvedimento 10-07-2013) or a simple istanza with the Centro Operativo di Pescara within 48 months of the levy: residence attestation by the German tax office (Finanzamt), PE/treaty-condition declarations, and documentation proving the actual levy. The forms' own instructions give the address: via Rio Sparto 21, 65129 Pescara.
- How: By post to the Centro Operativo di Pescara, via Rio Sparto 21, 65129 Pescara
- How long it takes: Notoriously slow — frequently many years (secondary; no official SLA).

## Steps

1. **Identify the dividend and the Italian security** (claimant). Check that the ISIN begins with IT; verify DE residence and beneficial ownership.
2. **Compute the reclaimable excess** (claimant). Reclaimable = withheld − (gross × 15%). Example: EUR 1,000 gross, EUR 260 withheld → 260 − 150 = EUR 110 reclaimable; residual EUR 150 → German credit (the BZSt lists 15% as creditable). Factor the multi-year processing horizon into commercial viability.
3. **Choose the route** (claimant). For the dividend at hand: the Pescara refund (48-month date-based clock). In parallel: where the chain supports the intermediaries track, lodge documentation so future dividends are relieved at source and never enter the slow refund queue.
4. **Prepare the standard model / istanza** (claimant). Assemble the claim on the form agreed with Germany (R/DE-I/1, Italian/German: one claim per Italian paying company, two copies and one for the claimant) or on the standard model (Provvedimento del 10 luglio 2013, dividend model, Form A) or as a simple istanza: claimant identity, dividend and levy details, treaty basis (Art. 10(2) of the IT-DE treaty), refund amount, bank details, PE declaration and other treaty conditions.
5. **Obtain the residence attestation of the German tax office (Finanzamt)** (tax office of the home country). The German tax office (Finanzamt) attests residence for tax purposes — on form R/DE-I/1 itself (it keeps the second copy), on the model's certification section, or as a separate certificate.
6. **Collect proof of the actual levy** (bank or broker). Documentation must prove the ACTUAL levy of the Italian tax (documentazione atta a comprovare il prelievo effettivo).
7. **File with the Centro Operativo di Pescara** (claimant). Post the package to the Centro Operativo di Pescara, via Rio Sparto 21, 65129 Pescara (the address in the forms' instructions; confirm it against the official 'Trova l'ufficio' directory); registered mail recommended (from experience, not an official rule). Deadline: 48 months from the levy date (date-based).
8. **Track the (long) Pescara queue** (claimant). Expect multi-year processing; answer information requests; keep the claim file alive.
9. **Receive and check the refund** (claimant). Match refund to the claim. Payout-account mechanics (foreign IBAN): Not publicly confirmed — capture from the model at filing time.
10. **The tax that stays abroad: the German return** (claimant). Germany credits foreign tax on a dividend against its own tax on that dividend, up to 25% of it, but only tax that cannot be reclaimed in the source country — whether or not it was reclaimed (§ 32d(5) EStG). For dividends from Italy the BZSt's table of creditable foreign withholding tax (as at 1 January 2026) lists 15% as creditable. Where part of the foreign tax can be reclaimed abroad the German paying agent leaves the credit to the assessment: the claimant asks for it in the income tax return (Anlage KAP). German relief, not part of the foreign reclaim.

## Forms

- **Standard model (Provv. 10-07-2013) / istanza**, Refund claim under a double-taxation convention (dividends) (Agenzia delle Entrate): https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/soggetti-non-residenti-in-italia-cittadini. Per claimant; bundling across dividends — Requires tax-authority confirmation. original needed.

## Documents

- **Documentation proving the actual levy of the tax** (mandatory; from: Broker / account bank / withholding agent). 
- **Residence attestation by the competent German authority** (mandatory; from: German tax office (Finanzamt)). 
- **Dividend/custody statements** (mandatory; from: Broker / account bank). 
- **Authorisation (representative filing)** (conditional; from: Claimant). Representative files. Formalities — Not publicly confirmed.

## Proof of residence

Attestation of residence for tax purposes issued by the competent German authority (model certification section or separate certificate).

- Complete the model/istanza
- Obtain the attestation of the German tax office (Finanzamt)
- Enclose with the levy evidence

Per claim

Germany: the claimant's own tax office (Wohnsitzfinanzamt) confirms residence, as a rule on the foreign tax authority's own form. Where the foreign authority has no form of its own, the office uses the federal form 'Ansässigkeitsbescheinigung nach DBA' (no. 034450, bilingual; also German-French, -Italian, -Spanish and -Russian), which the claimant fills in and files in duplicate; the certificate is valid in original only, with the office's seal and signature, and is issued for the year of the income. The German tax administration does not accept free-form certificates.

## Signatures

- Model / istanza: Claimant (or representative) (in ink, original). Residence attestation of the German tax office (Finanzamt) (model section or separate certificate).

## Where to send it

- Agenzia delle Entrate — Centro Operativo di Pescara: Filing of convention refund claims by non-residents. Address: Centro Operativo di Pescara, via Rio Sparto, 21, 65129 Pescara, Italy. Note: The address is printed in the instructions to the forms of 2013, not on the Agenzia's web pages; the form agreed with Germany prints postcode 65100. Confirm against the office directory before posting. (read 2026-12-20)

Order of the papers: Signed model / istanza; Residence attestation of the German tax office (Finanzamt); Documentation proving the actual levy; Dividend/custody statements; Authorisation (representative filing).

## After filing

Postal; expect a very long queue (often years, according to secondary sources).

## The refund

EUR refund; payout-account mechanics (foreign IBAN) — Not publicly confirmed.

## If the claim is refused

Silence beyond the statutory period constitutes silent refusal appealable to the tax courts — Requires tax-authority confirmation; ask an adviser.

## Tax that is not refunded: relief in Germany

Germany credits foreign tax on a dividend against its own tax on that dividend, up to 25% of it, but only tax that cannot be reclaimed in the source country — whether or not it was reclaimed (§ 32d(5) EStG). For dividends from Italy the BZSt's table of creditable foreign withholding tax (as at 1 January 2026) lists 15% as creditable. Where part of the foreign tax can be reclaimed abroad the German paying agent leaves the credit to the assessment: the claimant asks for it in the income tax return (Anlage KAP). German relief, not part of the foreign reclaim.

## Not certain

Say these to the user where they matter; do not fill the gap with a guess.

- Centro Operativo di Pescara postal address: taken from the instructions to the forms of 2013 (via Rio Sparto 21, 65129 Pescara) — confirm against the official office directory before posting
- Payout to foreign IBAN — Not publicly confirmed
- Bundling of multiple dividends/years per model — Requires tax-authority confirmation
- Whether the connected chain uses Clearstream's relief-at-source and quick-refund services for individuals resident in Germany — Requires custodian confirmation
- For a German resident the agreed Italian/German form R/DE-I/1 remains valid beside the universal Form A; which of the two the Centro Operativo di Pescara prefers is not said — the universal forms are 'not agreed with the foreign tax authorities' and not compulsory
- How long a German tax office takes to certify residence, and whether it charges outside North Rhine-Westphalia, was not found on an official page

## Sources

- Convenzioni contro le doppie imposizioni — Soggetti non residenti in Italia (cittadini), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/soggetti-non-residenti-in-italia-cittadini (read 2026-08-06)
- Il Centro Operativo di Pescara (contact page), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/-/il-centro-operativo-di-pescara (read 2026-08-06)
- Convenzioni — Soggetti non residenti in Italia (intermediari), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/soggetti-non-residenti-in-italia-intermediari (read 2026-08-06)
- IT-DE treaty (Bonn, 18 October 1989; no amending protocol listed by the BMF), official publication of the treaty: https://www.bundesfinanzministerium.de/Content/DE/Standardartikel/Themen/Steuern/Internationales_Steuerrecht/Staatenbezogene_Informationen/Laender_A_Z/Italien/1990-08-18-Italien-Abkommen-DBA-Gesetz.pdf?__blob=publicationFile&v=1 (read 2026-12-19)
- Market Taxation Guide – Italy (equities pages), Clearstream: https://www.clearstream.com/clearstream-en/res-library/market-coverage/market-taxation-guide-italy-1279886 (read 2026-12-15)
- Provvedimento Prot. 2013/84404 of 10 July 2013 (forms A-F with instructions); Conventions for the avoidance of double taxation (English page with Form A), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/web/english/nse/individuals/double-taxation-relief/conventions-for-the-avoidance-of-double-taxation (read 2026-12-20)
- Convenzioni contro le doppie imposizioni — Risposte alle domande più frequenti, Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/faq-convenzioni-contro-le-doppie-imposizioni-cittadini (read 2026-12-20)
- Convenzioni contro le doppie imposizioni — Modelli e istruzioni; Germania (form R/DE-I/1, Domanda di rimborso parziale / Antrag auf Teilerstattung), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/modelli-e-istruzioni/germania (read 2026-12-20)
- Anrechenbarkeit der Quellensteuer auf Dividenden und Zinsen von Staaten, mit denen Deutschland ein Doppelbesteuerungsabkommen abgeschlossen hat (Stand 1. Januar 2026), Bundeszentralamt für Steuern (BZSt): https://www.bzst.de/SharedDocs/Downloads/DE/EU_OECD/anrechenbare_ausl_quellensteuer_2026.pdf?__blob=publicationFile&v=1 (read 2026-12-20)
- § 32d Abs. 5 Einkommensteuergesetz, gesetze-im-internet.de (Federal Ministry of Justice): https://www.gesetze-im-internet.de/estg/__32d.html (read 2026-12-20)
- BMF-Schreiben of 14 May 2025, Einzelfragen zur Abgeltungsteuer, nos. 204 and 207a (in EStH 2025, Anhang 19 II), Bundesministerium der Finanzen: https://esth.bundesfinanzministerium.de/esth/2025/B-Anhaenge/Anhang-19/II/inhalt.html (read 2026-12-20)
- Ausländische Formulare (relief from foreign withholding tax), Bundeszentralamt für Steuern (BZSt): https://www.bzst.de/DE/Service/SteuerlichesInfocenter/Ausl_Formulare/auslaendische_formulare_node.html (read 2026-12-20)
- Ansässigkeitsbescheinigung (tax offices of North Rhine-Westphalia); Ansässigkeitsbescheinigungen nach Doppelbesteuerungsabkommen (Bavarian State Tax Office), Oberfinanzdirektion Nordrhein-Westfalen; Bayerisches Landesamt für Steuern: https://www.finanzamt.nrw.de/steuerinfos/weitere-themen/bescheinigungen/ansaessigkeitsbescheinigung (read 2026-12-20)
- Not an official source: Practitioner evidence on Italian processing (read 2026-08-06)
