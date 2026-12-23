# Dividend tax of Japan, claimed back by an individual living in Germany

Checked against official pages on 2026-12-20. Not yet read by a second person: compare the steps with the tax office's own instructions before filing.

## In short

- Normal withholding rate: 15.315%
- Japan may keep: 15% of the gross dividend
- Last day to file: 5 years from the payment date. Five years: the NTA's Japanese page on the refund claim says the right lapses when no claim is made within five years of the day the tax was PAID to the tax office. That day follows the dividend's payment date by the time the payer took to remit, so the date shown here (five years from the payment date) is at most that much early.
- Usual route: Refund through the bank or custodian
- What is usually reclaimable: 0.315 percentage points on listed shares (15.315% withheld vs the 15% treaty cap): only the special surtax comes back. Check commercial viability before any claim.
- Minimum amount: No official de minimis — compare the claim with what the papers cost.
- Several dividends on one claim: no. Form 11 is filed per refund claim, each with its own Form 1 for the payer of that dividend.

Japan withholds 15.315% on listed-share dividends; the treaty with Germany caps source tax at 15%, so an individual recovers only the 0.315-point special surtax — check commercial viability before any claim. The PRIMARY official route is relief at source: Form 1 + Form 17 (Germany) + residence certificate lodged via the payer BEFORE the payment date, after which 15% is withheld without the surtax. Missed that window → the Form 11 refund, also filed THROUGH THE PAYER to its district tax office — there is no claimant-direct channel, making custody-chain cooperation structural (like France). An agent receiving the refund needs a PoA with Japanese translation. Form 11 supports payout to a bank account outside Japan. The claim lapses five years after the day the tax was paid.

## Routes

### Treaty rate at source (Form 1 via the payer, BEFORE payment)

Lower rate at the moment of payment; available. The PRIMARY official route: Form 1 + Form 17 (Germany) + residence certificate filed through the payer with the district tax office before the payment date applies 15% directly, without the surtax. For custody-held listed shares the filing runs through the paying agent/custody chain — Depends on custody chain for execution. Through Clearstream this works on a one-time certificate from the account holder and a per-payment list of beneficial owners; for individuals the local depository completes and files the Form 17 attachment itself.
- How: Form 1 set lodged via the payer BEFORE the payment date
- Practical deadline: Must reach the payer/tax office before the dividend payment date. Clearstream: per-payment breakdown five business days after the record date.

### Quick refund

Quick refund through the bank; not available. No distinct quick-refund procedure; late relief runs through the Form 11 refund. Clearstream offers none either.

### Refund lodged via the payer / custody chain

Refund through the bank or custodian; available. The refund route itself runs THROUGH THE PAYER by design — the payer transmits Form 11 + Form 1 to its district tax office. Custodian cooperation is therefore structural, not optional; the connected chain executes the lodgement. Clearstream offers it to its client banks for treaty residents: an original certificate of residence no more than a year old when the claim reaches the Japanese tax authority, the owner's power of attorney to Clearstream and original credit advices for every link in the chain. Japanese ADRs are excluded.
- How: Form 11 + Form 1 + Form 17-FRG + attachments via the payer
- Practical deadline: Clearstream needs the documents three months before the five-year statutory deadline.
- How long it takes: About six months (Clearstream's estimate).

### Direct filing by the beneficial owner

Refund claim at the tax office; not available. The NTA procedure routes applications through the payer to the payer's district tax office — there is no claimant-direct channel to the NTA for this flow. Ask an adviser if the payer or the chain refuses to lodge.

## Steps

1. **Identify the dividend and the Japanese security** (claimant). Check that the ISIN begins with JP; a 20.42% rate signals an unlisted holding (a different regime); identify the Japanese payer/paying agent through the chain.
2. **Compute the reclaimable excess** (claimant). Reclaimable = withheld − (gross × 15%). Example: JPY 100,000 gross, JPY 15,315 withheld → 15,315 − 15,000 = JPY 315 (0.315 points); residual 15% → German credit (the BZSt lists 15% as creditable).
3. **Choose the route** (claimant). For future dividends: lodge Form 1 + Form 17-FRG via the payer BEFORE the payment date (primary official route). For the dividend at hand: the Form 11 refund via the payer, where the 0.315 points are worth the work.
4. **Prepare Forms 11 + 1 + 17 (Germany)** (claimant). Complete Form 11 (refund claim, F-codes; refund receivable to a bank account OUTSIDE Japan per the form's options), the underlying Form 1 convention application (treaty country: Germany), and Form 17 (Germany): an individual ticks 'Individual' in section A and need not fill in the lines that follow. Form 17 (Germany) is downloaded from the NTA.
5. **Obtain the residence certificate of the German tax office (Finanzamt)** (tax office of the home country). Obtain a certificate of residence from the German tax office (Finanzamt) to accompany the application (benefits article: Form 17-FRG + residence certificate).
6. **Collect payment-verification documents** (bank or broker). Attach copies of documents verifying the payments (per the NTA refund page).
7. **Claimant signs; PoA with Japanese translation if an agent receives the refund** (claimant). Sign the forms. When an agent is to receive the refund: enclose a power of attorney WITH JAPANESE TRANSLATION (NTA rule).
8. **Payer lodges the set with its district tax office** (custodian, through the broker). Forward through the custody chain to the Japanese payer, which submits to the district director of its competent tax office. There is no claimant-direct channel — ask an adviser if the chain refuses. Deadline: Plan within five years of payment (limitation: Requires tax-authority confirmation).
9. **Receive and check the JPY refund** (claimant). Match the refund to the claim; record FX at receipt.
10. **The tax that stays abroad: the German return** (claimant). Germany credits foreign tax on a dividend against its own tax on that dividend, up to 25% of it, but only tax that cannot be reclaimed in the source country — whether or not it was reclaimed (§ 32d(5) EStG). For dividends from Japan the BZSt's table of creditable foreign withholding tax (as at 1 January 2026) lists 15% as creditable. Where part of the foreign tax can be reclaimed abroad the German paying agent leaves the credit to the assessment: the claimant asks for it in the income tax return (Anlage KAP). German relief, not part of the foreign reclaim.

## Forms

- **Form 11**, Application for Refund of the Overpaid Withholding Tax (Income Tax Convention) (NTA): https://www.nta.go.jp/law/tsutatsu/kobetsu/hojin/010705/pdf/VGX150.pdf. Per refund claim, together with the underlying Form 1. original needed.
- **Form 1**, Application Form for Income Tax Convention (relief at source for dividends) (NTA): https://www.nta.go.jp/law/tsutatsu/kobetsu/hojin/010705/pdf/VGZ120.pdf. Before the payment date (at source) or with Form 11 (refund). original needed.
- **Form 17 (Germany)**, Attachment Form for Limitation on Benefits Article — Federal Republic of Germany (Form 17-FRG) (NTA): https://www.nta.go.jp/taxes/tetsuzuki/shinsei/annai/joyaku/annai/5320/pdf/tokuten_ge.pdf. With every Form 1 / Form 11 application (LOB regime). original needed. Needed for the 15% rate: Art. 21(1) of the treaty puts all its benefits under the benefits article. Per the form's instructions it need not be filed again for dividends of listed shares unless details change.

## Documents

- **Copies of documents verifying the payments** (mandatory; from: Broker / account bank / payer). 
- **Certificate of residence from the German tax office (Finanzamt)** (mandatory; from: German tax office (Finanzamt)). Accompanies the benefits-article attachment (Form 17-FRG).
- **Dividend/custody statements** (mandatory; from: Broker / account bank). 
- **Power of attorney WITH Japanese translation** (conditional; from: Claimant). An agent receives the refund. Original needed. Translation needed.

## Proof of residence

Certificate of residence issued by the competent authority of Germany (the German tax office (Finanzamt)), accompanying Form 17-FRG. In original; one shown to the payer instead of attached must have been issued within the year before.

- Request the certificate from the German tax office (Finanzamt)
- Attach it with Form 17 (Germany) to the Form 1 / Form 11 set

Per application — Requires tax-authority confirmation for multi-payment coverage

Germany: the claimant's own tax office (Wohnsitzfinanzamt) confirms residence, as a rule on the foreign tax authority's own form. Where the foreign authority has no form of its own, the office uses the federal form 'Ansässigkeitsbescheinigung nach DBA' (no. 034450, bilingual; also German-French, -Italian, -Spanish and -Russian), which the claimant fills in and files in duplicate; the certificate is valid in original only, with the office's seal and signature, and is issued for the year of the income. The German tax administration does not accept free-form certificates.

## Signatures

- Forms 11 / 1 / 17-FRG: Claimant (or agent under translated PoA) (in ink, original). Paper originals lodged via the payer.

## Where to send it

- District director of the tax office competent for the PAYER: All applications lodge via the payer — claimant-specific. Address: Resolved per payer through the custody chain. (read 2026-08-06)

Order of the papers: Form 11 (refund) or Form 1 (at source); Form 1 underlying the refund claim; Form 17 (Germany) — benefits-article attachment; Certificate of residence; Payment-verification documents; PoA with Japanese translation (agent receiving the refund).

## After filing

Runs through the payer/chain; the tax office corresponds via the payer.

## The refund

JPY refund; Form 11 supports payout to a bank account outside Japan.

## If the claim is refused

Objection mechanics against a refusal — Requires tax-authority confirmation.

## Tax that is not refunded: relief in Germany

Germany credits foreign tax on a dividend against its own tax on that dividend, up to 25% of it, but only tax that cannot be reclaimed in the source country — whether or not it was reclaimed (§ 32d(5) EStG). For dividends from Japan the BZSt's table of creditable foreign withholding tax (as at 1 January 2026) lists 15% as creditable. Where part of the foreign tax can be reclaimed abroad the German paying agent leaves the credit to the assessment: the claimant asks for it in the income tax return (Anlage KAP). German relief, not part of the foreign reclaim.

## Not certain

Say these to the user where they matter; do not fill the gap with a guess.

- Five-year limit: the NTA says the claim lapses five years after the day the TAX WAS PAID, while the deadline shown here counts from the dividend's payment date; the two differ by the days the payer took to remit — file well before either
- Whether one residence certificate/Form 17 covers multiple payments — Requires tax-authority confirmation
- Connected chain's willingness to lodge Forms 1/11 for retail individuals resident in Germany — Requires custodian confirmation
- The NTA's files of Forms 1 and 11 were changed on 18 December 2026 (they now name a special income tax for defence beside the reconstruction surtax; the combined 15.315% is unchanged and runs to the end of 2047): take the form from the tax office's own page
- How long a German tax office takes to certify residence, and whether it charges outside North Rhine-Westphalia, was not found on an official page

## Sources

- No.13002 — Application for Refund of the Overpaid Withholding Tax (Income Tax Convention), NTA (National Tax Agency, Japan): https://www.nta.go.jp/english/taxes/withholing/Information/13002.htm (read 2026-08-05)
- NTA forms: Form 1 (relief at source), Form 11 (refund), Form 17 — Federal Republic of Germany (benefits-article attachment), NTA: https://www.nta.go.jp/english/taxes/withholing/tax_convention.htm (read 2026-08-05)
- Non-resident withholding rates on listed-share dividends, NTA guidance: https://www.nta.go.jp/english/taxes/individual/12006.htm (read 2026-08-05)
- JP-DE treaty (Tokyo, 17 December 2015; no amending protocol; modified by the BEPS Multilateral Instrument (MLI)), official publication of the treaty: https://www.bundesfinanzministerium.de/Content/DE/Standardartikel/Themen/Steuern/Internationales_Steuerrecht/Staatenbezogene_Informationen/Laender_A_Z/Japan/2025-06-18-Abkommen-Synthetisierter-Text.pdf?__blob=publicationFile&v=3 (read 2026-12-19)
- Market Taxation Guide – Japan (equities pages), Clearstream: https://www.clearstream.com/clearstream-en/res-library/tax-announcements/market-taxation-guide-japan-1278872 (read 2026-12-15)
- A3-14 — refund claim for tax withheld above the treaty rate (租税条約に関する源泉徴収税額の還付請求), NTA (National Tax Agency, Japan): https://www.nta.go.jp/taxes/tetsuzuki/shinsei/annai/joyaku/annai/1648_49.htm (read 2026-12-20)
- Q&A on the special income taxes for defence and reconstruction, withholding (May 2026), NTA (National Tax Agency, Japan): https://www.nta.go.jp/publication/pamph/pdf/0026005-024_03.pdf (read 2026-12-20)
- Agreement between Japan and the Federal Republic of Germany, signed 17 December 2015 — Article 21, Ministry of Finance, Japan: https://www.mof.go.jp/tax_policy/summary/international/press_release/20151217de_b.pdf (read 2026-12-20)
- Anrechenbarkeit der Quellensteuer auf Dividenden und Zinsen von Staaten, mit denen Deutschland ein Doppelbesteuerungsabkommen abgeschlossen hat (Stand 1. Januar 2026), Bundeszentralamt für Steuern (BZSt): https://www.bzst.de/SharedDocs/Downloads/DE/EU_OECD/anrechenbare_ausl_quellensteuer_2026.pdf?__blob=publicationFile&v=1 (read 2026-12-20)
- § 32d Abs. 5 Einkommensteuergesetz, gesetze-im-internet.de (Federal Ministry of Justice): https://www.gesetze-im-internet.de/estg/__32d.html (read 2026-12-20)
- BMF-Schreiben of 14 May 2025, Einzelfragen zur Abgeltungsteuer, nos. 204 and 207a (in EStH 2025, Anhang 19 II), Bundesministerium der Finanzen: https://esth.bundesfinanzministerium.de/esth/2025/B-Anhaenge/Anhang-19/II/inhalt.html (read 2026-12-20)
- Ausländische Formulare (relief from foreign withholding tax), Bundeszentralamt für Steuern (BZSt): https://www.bzst.de/DE/Service/SteuerlichesInfocenter/Ausl_Formulare/auslaendische_formulare_node.html (read 2026-12-20)
- Ansässigkeitsbescheinigung (tax offices of North Rhine-Westphalia); Ansässigkeitsbescheinigungen nach Doppelbesteuerungsabkommen (Bavarian State Tax Office), Oberfinanzdirektion Nordrhein-Westfalen; Bayerisches Landesamt für Steuern: https://www.finanzamt.nrw.de/steuerinfos/weitere-themen/bescheinigungen/ansaessigkeitsbescheinigung (read 2026-12-20)
- Not an official source: Refund limitation period: https://www.nta.go.jp/english/taxes/withholing/Information/13002.htm (read 2026-08-05)
