# Dividend tax of France, claimed back by an individual living in Germany

Checked against official pages on 2026-12-20. Not yet read by a second person: compare the steps with the tax office's own instructions before filing.

## In short

- Normal withholding rate: 12.8%
- France may keep: 12.8% of the gross dividend
- Last day to file: 30 December of year 2 after the year of payment. 30 December of the second year following the payment of the withholding to the French Treasury: BOFIP §120 wants the claim made before 31 December — e.g. Withholding remitted 2026 → file by 30-12-2028. The notice to Form 5000 says by 31 December, and that the claim must have arrived by then; the earlier day is used here. The basis is the Treasury-remittance date.
- Usual route: Refund through the bank or custodian
- What is usually reclaimable: When 12.8% was correctly applied at source: nothing to reclaim. Excess arises only when an undocumented chain withheld more (commonly 25%): then withheld − 12.8% of gross.
- Minimum amount: No official de minimis; institution/chain fees make small claims uneconomic (from secondary sources).
- Several dividends on one claim: yes, paid in one calendar year. Form 5001 lists several dividends of one recipient, within one calendar year.

France's domestic rate for non-resident individuals is 12.8% (below the 15% treaty cap), so the reclaim baseline is 12.8%. Correctly documented custody chains withhold 12.8% at source via the certified Form 5000 (relief at source); when a higher rate was withheld, the refund runs THROUGH the paying institution: claimant completes 5000 + 5001 cols 1-7, the German tax office (Finanzamt) certifies box IV, the institution completes cols 8-11, refunds the excess and settles via declaration 2777 — before 31 December of the second year after the Treasury remittance. Institution cooperation is structural and, per practitioners, often the operational bottleneck. A direct claim to the French administration requires tax-authority confirmation before use.

## Routes

### Relief at source (procédure simplifiée, Form 5000 before payment)

Lower rate at the moment of payment; available. If the certified Form 5000 reaches the paying institution before the dividend payment, the 12.8% rate is applied directly at source and no reclaim arises. Operationally this depends on the custody chain lodging the certificate in time — Depends on custody chain. Clearstream runs it for foreign individuals at 12.8% on Form 5000 or a certificate of residence, valid three years for individuals; without documents 25% is withheld.
- How: Certified Form 5000 to the établissement payeur before payment
- Practical deadline: Certificate must be with the institution BEFORE the payment date. Clearstream: one business day before the record date of the first dividend; its 2026 reminder asks for Form 5000 ten business days before the first payment date.

### Quick refund

Quick refund through the bank; requires custodian confirmation. French law has no distinct quick-refund procedure, but the custody chain can correct a late certificate shortly after payment: Clearstream refunds down to 12.8% for foreign individuals on the same documents as relief at source (Form 5000 or a certificate of residence). Whether the broker's chain passes this on — Requires custodian confirmation.
- Practical deadline: Clearstream: instruction by the 10th of the month after the payment month.

### Standard refund through the paying institution (procédure normale)

Refund through the bank or custodian; available. The standard route: claimant completes 5000 + 5001 (cols 1-7), the German tax office (Finanzamt) certifies box IV, the paying institution completes 5001 cols 8-11, refunds the excess and settles with the DGFiP via declaration 2777. The institution's cooperation is STRUCTURAL — practitioners report it is often hard to obtain. Clearstream offers this standard refund to its client banks for foreign individuals on original Forms 5000 and 5001, with several dividends of one calendar year on one claim.
- How: Certified forms to the paying institution; institution refunds and settles via decl. 2777
- Practical deadline: Clearstream needs the documents two months before the statutory deadline; other chains set their own cut-offs.
- How long it takes: Six months to two years (Clearstream's estimate).

### Direct claim to the French administration

Refund claim at the tax office; requires tax authority confirmation. BOFIP frames the normal procedure through the paying institution; a direct réclamation to the non-residents tax service exists in general tax law, but its use for this flow (and the correct current address) is not confirmed. Do not file directly without confirmation — ask an adviser when the institution refuses.

## Steps

1. **Identify the dividend and the French security** (claimant). Check that the ISIN begins with FR; CRITICALLY: compare the applied rate against 12.8% — when 12.8% was correctly applied at source there is NOTHING to reclaim; excess arises only when a higher (undocumented-chain) rate was withheld.
2. **Compute the reclaimable excess (baseline 12.8%)** (claimant). Reclaimable = withheld − (gross × 12.8%). Example: EUR 1,000 gross withheld at 25% → 250 − 128 = EUR 122 reclaimable; residual EUR 128 → German credit (the BZSt lists 12.8% as creditable).
3. **Choose the route** (claimant). Before payment: relief at source (certified 5000 lodged in time). After payment: the normal procedure THROUGH the paying institution. Where the institution refuses to cooperate — the direct route needs tax-authority confirmation first.
4. **Prepare Forms 5000 + 5001** (claimant). Fill in Form 5000 (identity, treaty country: Germany, on all three copies: two in English, one in French) and 5001 columns 1-7 (company/ISIN, payment date, shares, per-share, total); columns 8-11 stay empty for the paying institution.
5. **The German tax office (Finanzamt) certifies box IV of Form 5000** (tax office of the home country). The claimant sends the three copies to their German tax office (Finanzamt); the authority certifies residence in box IV (declaration of the foreign tax authority), keeps one of the English copies and returns the other two. The claimant keeps one and passes the French copy on.
6. **Paying institution completes 5001 columns 8-11 and refunds** (custodian, through the broker). Forward the French copy of the certified set through the custody chain to the établissement payeur, which completes columns 8-11 (tax withheld, treaty tax, reclaim), repays the excess and settles with the DGFiP via declaration 2777. Deadline: File by 30 December of the second year after the Treasury remittance: the claim has to be in before 31 December.
7. **Receive and check the refund** (claimant). Match refund to the claim; Compare amounts and any chain fees. Form 5000 box VIII carries IBAN/SWIFT for direct authority repayment where that variant applies.
8. **The tax that stays abroad: the German return** (claimant). Germany credits foreign tax on a dividend against its own tax on that dividend, up to 25% of it, but only tax that cannot be reclaimed in the source country — whether or not it was reclaimed (§ 32d(5) EStG). For dividends from France the BZSt's table of creditable foreign withholding tax (as at 1 January 2026) lists 12.8% as creditable. Where part of the foreign tax can be reclaimed abroad the German paying agent leaves the credit to the assessment: the claimant asks for it in the income tax return (Anlage KAP). German relief, not part of the foreign reclaim.

## Forms

- **5000-EN (cerfa 12816)**, Affidavit of residence (DGFiP): https://www.impots.gouv.fr/sites/default/files/formulaires/5000-sd/2023/5000-sd_2268.pdf. Per claimant per claim; three copies, two in English and one in French. original needed.
- **5001-EN (cerfa 12816)**, Calculation of withholding tax on dividends — attachment to 5000 (DGFiP): https://www.impots.gouv.fr/sites/default/files/formulaires/5001-sd/2023/5001-sd_4046.pdf. Per claim; the schedule bundles multiple dividends of the same recipient. original needed.

## Documents

- **Form 5001 columns 8-11 completed by the paying institution** (mandatory; from: Établissement payeur (via the custody chain)). Structural institution involvement — the refund cannot complete without it.
- **Dividend and custody statements** (mandatory; from: Broker / account bank). 
- **Authorisation for the institution/representative to act** (conditional; from: Claimant). When the institution files under agreement with the shareholder (§120).

## Proof of residence

Certification ON Form 5000 box IV by the German tax office (Finanzamt): that is the rule. Where the home tax office issues a paper or electronic certificate of residence instead, box IV may be left empty (notice to form 5000).

- Complete and sign Forms 5000 and 5001 (three copies)
- Send to the claimant's German tax office (Finanzamt) for box IV certification
- Return the certified set for lodging with the paying institution

Per claim; for relief at source the certificate must be lodged before payment

Germany: the claimant's own tax office (Wohnsitzfinanzamt) confirms residence, as a rule on the foreign tax authority's own form. Where the foreign authority has no form of its own, the office uses the federal form 'Ansässigkeitsbescheinigung nach DBA' (no. 034450, bilingual; also German-French, -Italian, -Spanish and -Russian), which the claimant fills in and files in duplicate; the certificate is valid in original only, with the office's seal and signature, and is issued for the year of the income. The German tax administration does not accept free-form certificates.

## Signatures

- Form 5000: Claimant (box III declaration) (in ink, original). Certification by the German tax office (Finanzamt) in box IV; paying institution declaration in box V.
- Form 5001: Claimant (recipient section); paying institution (columns 8-11) (in ink, original). 

## Where to send it

- Établissement payeur (French paying institution): Lodging of the certified 5000 + 5001 set; the institution refunds and settles via decl. 2777. (read 2026-08-06)

Order of the papers: Certified Form 5000 (the French copy); Form 5001 with columns 1-7 completed; Dividend/custody statements supporting the schedule; Authorisation (when the institution files by agreement).

## After filing

Runs through the paying institution / custody chain; direct DGFiP correspondence only in the unconfirmed direct variant.

## The refund

The institution repays the excess (settling via declaration 2777); chain fees may apply. Box VIII of Form 5000 carries IBAN/SWIFT where direct authority repayment applies.

## If the claim is refused

Disputes follow the French contentieux rules via the institution/administration — Requires tax-authority confirmation; ask an adviser.

## Tax that is not refunded: relief in Germany

Germany credits foreign tax on a dividend against its own tax on that dividend, up to 25% of it, but only tax that cannot be reclaimed in the source country — whether or not it was reclaimed (§ 32d(5) EStG). For dividends from France the BZSt's table of creditable foreign withholding tax (as at 1 January 2026) lists 12.8% as creditable. Where part of the foreign tax can be reclaimed abroad the German paying agent leaves the credit to the assessment: the claimant asks for it in the income tax return (Anlage KAP). German relief, not part of the foreign reclaim.

## Not certain

Say these to the user where they matter; do not fill the gap with a guess.

- Direct-claim variant (service + current address) when the institution refuses — Requires tax-authority confirmation
- BOFIP §120-130 edition currency (2012 text). Checked on 2026-12-20: still the only version; the BOFiP item of 16 March 2026 on dividends paid from 1 January 2026 concerns nine states whose treaties give no or a nil withholding, Germany not among them
- Chain service fees and cut-offs for the Euroclear route — Requires custodian confirmation
- The treaty with Germany (Art. 25 b) allows a refund claim until the end of the fourth calendar year after payment; whether that longer period also holds for a claim down to the domestic 12.8%, rather than to the treaty's 15%, is not said, and the general two-year period is kept — Requires tax-authority confirmation
- How long a German tax office takes to certify residence, and whether it charges outside North Rhine-Westphalia, was not found on an official page

## Sources

- BOI-INT-DG-20-20-20-20 — Modalités d'obtention des avantages conventionnels (dividendes), DGFiP (bofip.impots.gouv.fr): https://bofip.impots.gouv.fr/bofip/3042-PGP.html/identifiant=BOI-INT-DG-20-20-20-20-20120912 (read 2026-08-06)
- BOI-RPPM-RCM-30-30-10-20 — Taux de la retenue à la source, DGFiP (bofip.impots.gouv.fr): https://bofip.impots.gouv.fr/bofip/2674-PGP.html/identifiant=BOI-RPPM-RCM-30-30-10-20-20220629 (read 2026-08-03)
- Form 5000-EN (cerfa 12816) — Affidavit of residence, DGFiP: https://www.impots.gouv.fr/sites/default/files/formulaires/5000-sd/2023/5000-sd_2268.pdf (read 2026-08-03)
- Form 5001-EN (cerfa 12816) — Calculation of withholding tax on dividends, DGFiP: https://www.impots.gouv.fr/sites/default/files/formulaires/5001-sd/2023/5001-sd_4046.pdf (read 2026-08-03)
- FR-DE treaty (Paris, 21 July 1959; revision protocol of 9 June 1969, supplementary agreements of 28 September 1989, 20 December 2001 and 31 March 2015; modified by the BEPS Multilateral Instrument (MLI)), official publication of the treaty: https://www.bundesfinanzministerium.de/Content/DE/Standardartikel/Themen/Steuern/Internationales_Steuerrecht/Staatenbezogene_Informationen/Laender_A_Z/Frankreich/2025-01-01-Abkommen-Synthetisierter-Text.pdf?__blob=publicationFile&v=3 (read 2026-12-19)
- Market Taxation Guide – France (securities held in CEU) (equities pages), Clearstream: https://www.clearstream.com/clearstream-en/res-library/market-coverage/market-taxation-guide-france-securities-held-in-ceu--3056190 (read 2026-12-15)
- Notice to form 5000 (5000 NOT-FR, 51147#07), 2023 edition, Direction générale des Finances publiques (impots.gouv.fr): https://www.impots.gouv.fr/sites/default/files/formulaires/5000-sd/2023/5000-sd_4667.pdf (read 2026-12-20)
- Anrechenbarkeit der Quellensteuer auf Dividenden und Zinsen von Staaten, mit denen Deutschland ein Doppelbesteuerungsabkommen abgeschlossen hat (Stand 1. Januar 2026), Bundeszentralamt für Steuern (BZSt): https://www.bzst.de/SharedDocs/Downloads/DE/EU_OECD/anrechenbare_ausl_quellensteuer_2026.pdf?__blob=publicationFile&v=1 (read 2026-12-20)
- § 32d Abs. 5 Einkommensteuergesetz, gesetze-im-internet.de (Federal Ministry of Justice): https://www.gesetze-im-internet.de/estg/__32d.html (read 2026-12-20)
- BMF-Schreiben of 14 May 2025, Einzelfragen zur Abgeltungsteuer, nos. 204 and 207a (in EStH 2025, Anhang 19 II), Bundesministerium der Finanzen: https://esth.bundesfinanzministerium.de/esth/2025/B-Anhaenge/Anhang-19/II/inhalt.html (read 2026-12-20)
- Ausländische Formulare (relief from foreign withholding tax), Bundeszentralamt für Steuern (BZSt): https://www.bzst.de/DE/Service/SteuerlichesInfocenter/Ausl_Formulare/auslaendische_formulare_node.html (read 2026-12-20)
- Ansässigkeitsbescheinigung (tax offices of North Rhine-Westphalia); Ansässigkeitsbescheinigungen nach Doppelbesteuerungsabkommen (Bavarian State Tax Office), Oberfinanzdirektion Nordrhein-Westfalen; Bayerisches Landesamt für Steuern: https://www.finanzamt.nrw.de/steuerinfos/weitere-themen/bescheinigungen/ansaessigkeitsbescheinigung (read 2026-12-20)
- Not an official source: Practitioner evidence on institution cooperation and Euroclear routing (read 2026-08-03)
