# Dividend tax of Italy, claimed back by an individual living in Belgium

Checked against official pages on 2026-12-20. Not yet read by a second person: compare the steps with the tax office's own instructions before filing.

## In short

- Normal withholding rate: 26%
- Italy may keep: 15% of the gross dividend
- Last day to file: 4 years from the payment date. 48 months (decadence) from the date the tax was levied (prelevamento) — withholding 10-04-2026 → file by 10-04-2030. Date-based, like Denmark: prioritize accordingly.
- Usual route: Refund claim at the tax office
- What is usually reclaimable: 11 percentage points (26% withheld vs 15% treaty cap).
- Minimum amount: No official de minimis; multi-year processing weighs on viability — compare the claim with what the papers cost.
- Several dividends on one claim: yes, limits not confirmed by the tax office. One claim per claimant. Whether it may cover several dividends is not confirmed by the tax office.

Italy withholds 26%; the treaty with Belgium caps it at 15%, so individuals reclaim 11 points via the Centro Operativo di Pescara — the standard model (Provvedimento 10-07-2013) or a simple istanza, with the residence attestation of the Belgian tax office (FPS Finance), PE/treaty declarations and proof of the actual levy, within a DATE-BASED 48 months from the withholding. Processing is notoriously slow (often years), which makes the official intermediaries track for at-source relief the strategically preferred path for future dividends.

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

Refund claim at the tax office; available. The beneficial owner files the standard model (Provvedimento 10-07-2013) or a simple istanza with the Centro Operativo di Pescara within 48 months of the levy: residence attestation by the Belgian tax office (FPS Finance), PE/treaty-condition declarations, and documentation proving the actual levy. The forms' own instructions give the address: via Rio Sparto 21, 65129 Pescara.
- How: By post to the Centro Operativo di Pescara, via Rio Sparto 21, 65129 Pescara
- How long it takes: Notoriously slow — frequently many years (secondary; no official SLA).

## Steps

1. **Identify the dividend and the Italian security** (claimant). Check that the ISIN begins with IT; verify BE residence and beneficial ownership.
2. **Compute the reclaimable excess** (claimant). Reclaimable = withheld − (gross × 15%). Example: EUR 1,000 gross, EUR 260 withheld → 260 − 150 = EUR 110 reclaimable; residual EUR 150 → no Belgian credit: Belgium taxes what is left after it. Factor the multi-year processing horizon into commercial viability.
3. **Choose the route** (claimant). For the dividend at hand: the Pescara refund (48-month date-based clock). In parallel: where the chain supports the intermediaries track, lodge documentation so future dividends are relieved at source and never enter the slow refund queue.
4. **Prepare the standard model / istanza** (claimant). Assemble the claim on the standard model (Provvedimento del 10 luglio 2013, dividend model) or as a simple istanza: claimant identity, dividend and levy details, treaty basis (Art. 10(2) of the IT-BE treaty), refund amount, bank details, PE declaration and other treaty conditions.
5. **Obtain the residence attestation of the Belgian tax office (FPS Finance)** (tax office of the home country). The Belgian tax office (FPS Finance) does not complete the model's certification section: it attests residence on its own certificate (form 276 conv), which the Agenzia accepts when attached to the claim. It must attest residence under the treaty for the tax period of the dividend.
6. **Collect proof of the actual levy** (bank or broker). Documentation must prove the ACTUAL levy of the Italian tax (documentazione atta a comprovare il prelievo effettivo).
7. **File with the Centro Operativo di Pescara** (claimant). Post the package to the Centro Operativo di Pescara, via Rio Sparto 21, 65129 Pescara (the address in the forms' instructions; confirm it against the official 'Trova l'ufficio' directory); registered mail recommended (from experience, not an official rule). Deadline: 48 months from the levy date (date-based).
8. **Track the (long) Pescara queue** (claimant). Expect multi-year processing; answer information requests; keep the claim file alive.
9. **Receive and check the refund** (claimant). Match refund to the claim. Payout-account mechanics (foreign IBAN): Not publicly confirmed — capture from the model at filing time.
10. **What Belgium does with the tax that stays abroad** (claimant). Belgium gives a private investor no credit for foreign tax on a dividend: it taxes the dividend at 30% on what is left after the foreign tax (the first EUR 833 of dividends per taxpayer is exempt for income years 2025 and 2026). Foreign tax above the treaty rate is not relieved in Belgium, so it has to be reclaimed in the source country.

## Forms

- **Standard model (Provv. 10-07-2013) / istanza**, Refund claim under a double-taxation convention (dividends) (Agenzia delle Entrate): https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/soggetti-non-residenti-in-italia-cittadini. Per claimant; bundling across dividends — Requires tax-authority confirmation. original needed.

## Documents

- **Documentation proving the actual levy of the tax** (mandatory; from: Broker / account bank / withholding agent). 
- **Residence attestation by the competent Belgian authority** (mandatory; from: Belgian tax office (FPS Finance)). 
- **Dividend/custody statements** (mandatory; from: Broker / account bank). 
- **Authorisation (representative filing)** (conditional; from: Claimant). Representative files. Formalities — Not publicly confirmed.

## Proof of residence

Attestation of residence for tax purposes by the competent Belgian authority on its own model (the Belgian certificate of tax residence (form 276 conv)), attached to the claim and covering the tax period of the dividend.

- Complete the model/istanza
- Request the Belgian certificate of tax residence (form 276 conv) and attach it to the claim
- Enclose with the levy evidence

Per claim

Belgium: FPS Finance issues its own certificate of tax residence (form 276 conv) and does NOT certify other countries' forms, so a certification box on a foreign form stays empty and the Belgian certificate goes with the claim instead. It is requested in MyMinfin ('Een document aanvragen', 'Fiscaal woonplaatsattest in België (276conv)') and is normally available the same day; by post it takes about a month. Without a period it covers the income year of its date; a certificate for an EARLIER period or with income amounts takes a separate form and one to three months. It is issued only for income from a treaty country. A bank or accountant can request it under a mandate 'fiscale woonplaats'. FPS Finance advises sending the PDF itself to the foreign authority.

## Signatures

- Model / istanza: Claimant (or representative) (in ink, original). None on the model: the Belgian certificate of tax residence (form 276 conv) is attached instead.

## Where to send it

- Agenzia delle Entrate — Centro Operativo di Pescara: Filing of convention refund claims by non-residents. Address: Centro Operativo di Pescara, via Rio Sparto, 21, 65129 Pescara, Italy. Note: The address is printed in the instructions to the forms of 2013, not on the Agenzia's web pages; the form agreed with Germany prints postcode 65100. Confirm against the office directory before posting. (read 2026-12-20)

Order of the papers: Signed model / istanza; Residence attestation of the Belgian tax office (FPS Finance); Documentation proving the actual levy; Dividend/custody statements; Authorisation (representative filing).

## After filing

Postal; expect a very long queue (often years, according to secondary sources).

## The refund

EUR refund; payout-account mechanics (foreign IBAN) — Not publicly confirmed.

## If the claim is refused

Silence beyond the statutory period constitutes silent refusal appealable to the tax courts — Requires tax-authority confirmation; ask an adviser.

## Tax that is not refunded: relief in Belgium

Belgium gives a private investor no credit for foreign tax on a dividend: it taxes the dividend at 30% on what is left after the foreign tax (the first EUR 833 of dividends per taxpayer is exempt for income years 2025 and 2026). Foreign tax above the treaty rate is not relieved in Belgium, so it has to be reclaimed in the source country.

## Not certain

Say these to the user where they matter; do not fill the gap with a guess.

- Centro Operativo di Pescara postal address: taken from the instructions to the forms of 2013 (via Rio Sparto 21, 65129 Pescara) — confirm against the official office directory before posting
- Payout to foreign IBAN — Not publicly confirmed
- Bundling of multiple dividends/years per model — Requires tax-authority confirmation
- Whether the connected chain uses Clearstream's relief-at-source and quick-refund services for individuals resident in Belgium — Requires custodian confirmation
- The language of the Belgian certificate (276 conv) and whether it costs anything are not stated on the official page; legalisation or an apostille, where a country asks for one, is charged

## Sources

- Convenzioni contro le doppie imposizioni — Soggetti non residenti in Italia (cittadini), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/soggetti-non-residenti-in-italia-cittadini (read 2026-08-06)
- Il Centro Operativo di Pescara (contact page), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/-/il-centro-operativo-di-pescara (read 2026-08-06)
- Convenzioni — Soggetti non residenti in Italia (intermediari), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/soggetti-non-residenti-in-italia-intermediari (read 2026-08-06)
- IT-BE treaty (Rome, 29 April 1983, with Protocol; Additional Protocol signed at Rome 19 December 1984; second additional protocol signed at Brussels 11 October 2004 — not on the dividend article, see "In force"), official publication of the treaty: https://www.finanze.gov.it/export/sites/finanze/.galleries/Documenti/dipartimento_pol_fisc/bel-en.pdf (read 2026-12-20)
- Market Taxation Guide – Italy (equities pages), Clearstream: https://www.clearstream.com/clearstream-en/res-library/market-coverage/market-taxation-guide-italy-1279886 (read 2026-12-15)
- Provvedimento Prot. 2013/84404 of 10 July 2013 (forms A-F with instructions); Conventions for the avoidance of double taxation (English page with Form A), Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/web/english/nse/individuals/double-taxation-relief/conventions-for-the-avoidance-of-double-taxation (read 2026-12-20)
- Convenzioni contro le doppie imposizioni — Risposte alle domande più frequenti, Agenzia delle Entrate: https://www.agenziaentrate.gov.it/portale/schede/rimborsi/convenzioni-contro-le-doppie-imposizioni/faq-convenzioni-contro-le-doppie-imposizioni-cittadini (read 2026-12-20)
- Fiscaal woonplaatsattest (particulieren), FOD Financiën / FPS Finance: https://fin.belgium.be/nl/particulieren/internationaal/fiscaal-woonplaatsattest (read 2026-12-20)
- Circulaire 2021/C/49 — FAQ betreffende het forfaitair gedeelte van de buitenlandse belasting (FBB) en dividenden van Franse oorsprong, FOD Financiën / FPS Finance (Fisconetplus): https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/6b1b4417-54d7-4878-878d-304de2bad5cb (read 2026-12-20)
- Circulaire 2025/C/69 betreffende het forfaitair gedeelte van de buitenlandse belasting (FBB) en dividenden van Franse oorsprong, FOD Financiën / FPS Finance (Fisconetplus): https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/d82b3865-84e5-4f35-8b25-969d91cd1c37 (read 2026-12-20)
- Artikel 285 WIB 92 (inkomsten 2026), FOD Financiën / FPS Finance (Fisconetplus): https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/2f889a75-bbd5-4449-bdab-5ff5eecae801 (read 2026-12-20)
- Inkomsten van spaargeld en beleggingen; Vrijstellingen dividenden, FOD Financiën / FPS Finance: https://fin.belgium.be/nl/particulieren/belastingaangifte/inkomsten/spaargeld-beleggingen (read 2026-12-20)
- Not an official source: Practitioner evidence on Italian processing (read 2026-08-06)
