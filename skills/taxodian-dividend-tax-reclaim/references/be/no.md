# Dividend tax of Norway, claimed back by an individual living in Belgium

Checked against official pages on 2026-12-20. Not yet read by a second person: compare the steps with the tax office's own instructions before filing.

## In short

- Normal withholding rate: 25%
- Norway may keep: 15% of the gross dividend
- Last day to file: 31 December of year 5 after the year of payment. Five years from the end of the year in which the dividend was received (dividend 2026 → file by 31-12-2031).
- Usual route: Refund claim at the tax office
- What is usually reclaimable: 10 percentage points (25% withheld vs 15% treaty cap) — the form itself labels the column 'Refund claim 10%'.
- Minimum amount: No official de minimis — compare the claim with what the papers cost.
- Several dividends on one claim: yes. The table of the form takes up to 30 dividend lines, across years.

Norway withholds 25%; the treaty with Belgium caps it at 15%, so individuals reclaim 10 points with the official three-page refund application, posted to Skatteetaten in Oslo (address on the form) within five years from the end of the dividend year. Evidence standard is strict: each credit advice must explicitly show WITHHOLDING tax, joint owners must all sign, and chains of transactions need an overview. Residence is certified on the form or via a separate certificate. The refund pays in NOK to a NOK-capable IBAN. Uniquely, Norway also offers official relief at source for FUTURE dividends via advance documentation with the custodian — register it once and stop reclaiming. The application is a fillable PDF.

## Routes

### Reduced withholding on future dividends (documentation regime)

Lower rate at the moment of payment; available. Officially available for FUTURE dividends: the shareholder registers residence documentation with the custodian in advance (RF-1005 regime); the chain then withholds at the treaty rate. Prefer this over repeated refunds where the broker supports it — Depends on custody chain for execution. Clearstream runs it for individuals on a one-time certificate from the account holder, an original certificate of residence no older than three years at payment and a beneficial-owner certificate signed once by the owner; individuals need no approval letter from the Norwegian tax authority.
- How: Documentation registered with the custodian before the dividend
- Practical deadline: Documentation must be in place before the relevant dividend. Clearstream: four business days before the record date of the first dividend.

### Quick refund

Quick refund through the bank; not available. Skatteetaten offers no quick-refund procedure; corrections go through the standard refund. Clearstream offers none either.

### Refund assembled by a custodian / service provider

Refund through the bank or custodian; requires custodian confirmation. Service providers file the same person refund application on behalf of clients — reflective of the underlying direct procedure. Clearstream offers it to its client banks for individuals: the refund application pre-filled for payment to its depository, residence certified on the form or by separate certificate, the owner's power of attorney listing the dividends, and credit advices for every link in the chain that name the deduction as withholding tax.
- Practical deadline: Clearstream needs the documents four months before the five-year statutory deadline.
- How long it takes: Skatteetaten's refunds page: 'currently up to 3 years'. Clearstream estimated about twelve months, up to 18.

### Direct refund application to Skatteetaten

Refund claim at the tax office; available. The beneficial owner (or a representative with an enclosed PoA) files the three-page application by post to Skatteetaten in Oslo, with credit advices per dividend (explicitly showing WITHHOLDING TAX, not just tax), residence certification on the form or a separate certificate, and the claimant's TIN (national register number).
- How: Postal filing of the signed original application + enclosures
- How long it takes: Skatteetaten's refunds page: 'currently up to 3 years'.

## Steps

1. **Identify the dividend and the Norwegian security** (claimant). Check that the ISIN begins with NO; capture the VPS (CSD) account number where available — the dividend table asks for it; verify BE residence and beneficial ownership.
2. **Compute the reclaimable excess** (claimant). Reclaimable = withheld − (gross × 15%). Example: NOK 10,000 gross, NOK 2,500 withheld → 2,500 − 1,500 = NOK 1,000 reclaimable (the form's own column heading: refund claim 10%); residual → no Belgian credit: Belgium taxes what is left after it.
3. **Choose the route** (claimant). For the dividend at hand: the standard refund. In parallel, recommend registering residence documentation with the custodian so FUTURE dividends are withheld at 15% at source (official regime).
4. **Prepare the refund application** (claimant). Fill in the application (form RF-1552): claimant + TIN (national register number), treaty = Belgium with the standard treaty rate ticked as legal basis, dividend table (VPS account, year, ISIN, company, gross, withholding, refund claim), payment details with a NOK-capable IBAN + SWIFT/BIC, payment reference (max 20 chars). Section 6 on share lending is the claimant's to answer.
5. **Collect credit advices meeting the withholding-tax standard** (bank or broker). Each credit advice must explicitly show that the payment was subject to WITHHOLDING TAX — not just 'tax'. Where the dividend passed through a chain of transactions, an overview of the chain must be enclosed.
6. **Certificate of residence — on the form or separate** (tax office of the home country). The Belgian tax office (FPS Finance) signs no foreign form, so section 4 of the application stays empty: enclose the Belgian certificate of tax residence (form 276 conv) instead. Skatteetaten wants it to say that the claimant was resident under the tax treaty with Norway when the dividend was paid, and to be valid for the year of the dividend.
7. **Claimant signs (all joint owners where applicable)** (claimant). The claimant signs the beneficial-owner declaration. Joint holdings (e.g. spouses): ALL owners must sign the application/PoA and residence certificates are required for all shareholders. A representative signs only with the PoA enclosed.
8. **Post the application to Skatteetaten in Oslo** (claimant). Mail to: Skatteetaten, Postboks 9200 Grønland, 0134 Oslo, Norway (address printed on the form). Documentation is not returned — archive digitally first. Deadline: Five years from the end of the dividend year.
9. **Receive and check the NOK refund** (claimant). The account must be able to receive NOK — verify before filing. Match the refund via the payment reference; contact Skatteetaten if payment details change.
10. **What Belgium does with the tax that stays abroad** (claimant). Belgium gives a private investor no credit for foreign tax on a dividend: it taxes the dividend at 30% on what is left after the foreign tax (the first EUR 833 of dividends per taxpayer is exempt for income years 2025 and 2026). Foreign tax above the treaty rate is not relieved in Belgium, so it has to be reclaimed in the source country.

## Forms

- **Refund application (person)**, Application for refund of Norwegian withholding tax under a Double Taxation Treaty (Skatteetaten): https://www.skatteetaten.no/globalassets/skjema/alltid/rf-1552e_20250203_utfyllbar.pdf. Per claimant; the table has 30 dividend rows in three blocks of ten, each with its sum (the form asks for the refund per year), and a total. original needed.

## Documents

- **Credit advice per dividend, explicitly showing withholding tax** (mandatory; from: Broker / account bank). Original needed. 'Withholding tax, not just tax' — the form's own wording; chain overview where relevant.
- **Holding/custody statements supporting the dividend table** (mandatory; from: Broker / account bank). 
- **Certificate of residence (on-form section 4 or separate)** (mandatory; from: Belgian tax office (FPS Finance)). Must cover the distribution date; one per shareholder for joint holdings.
- **Power of attorney (representative signing)** (conditional; from: Claimant). Representative signs the claim. Original needed. Must be ENCLOSED with the application (printed form rule).

## Proof of residence

Section 4 of the form signed by the residence-state tax authority, OR a separate certificate of residence enclosed — covering the distribution date.

- Complete the application including section 4
- Request the Belgian certificate of tax residence (form 276 conv) and enclose it; the Belgian tax office does not sign section 4
- For joint holdings: certificates for ALL shareholders

Must cover the year(s) of the claimed dividends

One application (and certification) can bundle multiple dividend years within the window. Belgium: FPS Finance issues its own certificate of tax residence (form 276 conv) and does NOT certify other countries' forms, so a certification box on a foreign form stays empty and the Belgian certificate goes with the claim instead. It is requested in MyMinfin ('Een document aanvragen', 'Fiscaal woonplaatsattest in België (276conv)') and is normally available the same day; by post it takes about a month. Without a period it covers the income year of its date; a certificate for an EARLIER period or with income amounts takes a separate form and one to three months. It is issued only for income from a treaty country. A bank or accountant can request it under a mandate 'fiscale woonplaats'. FPS Finance advises sending the PDF itself to the foreign authority.

## Signatures

- Refund application: Claimant — ALL owners for joint holdings; representative only with enclosed PoA (in ink, original). None on the form: the Belgian certificate of tax residence (form 276 conv) is enclosed in place of a signed section 4.

## Where to send it

- Skatteetaten: Filing of withholding-tax refund applications (persons). Address: Postboks 9200 Grønland, 0134 Oslo, Norway. (read 2026-08-06)

Order of the papers: Signed refund application (all owners for joint holdings); Credit advices per dividend (withholding tax explicitly shown); Chain-of-transactions overview (where applicable); Certificate(s) of residence (if not certified on the form); Power of attorney (if a representative signs).

## After filing

Postal; documentation is not returned — archive before filing.

## The refund

Paid in NOK to the stated account — 'the account must be able to receive payments in NOK' (foreign IBAN accepted subject to NOK capability); payment reference max 20 characters; notify Skatteetaten if payment details change.

## If the claim is refused

Complaint/appeal mechanics — Requires tax-authority confirmation.

## Tax that is not refunded: relief in Belgium

Belgium gives a private investor no credit for foreign tax on a dividend: it taxes the dividend at 30% on what is left after the foreign tax (the first EUR 833 of dividends per taxpayer is exempt for income years 2025 and 2026). Foreign tax above the treaty rate is not relieved in Belgium, so it has to be reclaimed in the source country.

## Not certain

Say these to the user where they matter; do not fill the gap with a guess.

- A filing of several dividends is not yet spread over the form's three blocks of ten rows, which the form wants summed per year
- Objection route and deadline after rejection — Requires tax-authority confirmation
- Whether the broker supports the at-source documentation regime — Requires custodian confirmation
- The language of the Belgian certificate (276 conv) and whether it costs anything are not stated on the official page; legalisation or an apostille, where a country asks for one, is charged

## Sources

- Application for refund of Norwegian withholding tax under a Double Taxation Treaty (person) — the unnumbered edition read in August 2026, since replaced by RF-1552, Skatteetaten (Norwegian Tax Administration): https://www.skatteetaten.no/globalassets/skjema/alltid/1-refusjonsskjema-skatteavtale-person (read 2026-08-06)
- Refunds of withholding tax on dividends for foreign shareholders, Skatteetaten: https://www.skatteetaten.no/en/person/taxes/get-the-taxes-right/shares-and-securities/about-shares-and-securities/reduced-withholding-tax-on-dividends/refunds/ (read 2026-08-03)
- Reduced withholding tax on future dividends (documentation-requirements regime), Skatteetaten: https://www.skatteetaten.no/en/person/taxes/get-the-taxes-right/shares-and-securities/about-shares-and-securities/reduced-withholding-tax-on-dividends/future-dividends/ (read 2026-08-03)
- NO-BE treaty (Oslo, 23 April 2014; amending Protocol signed at Oslo 8 September 2021 — not in force according to Lovdata, see "In force"), official publication of the treaty: https://lovdata.no/dokument/TRAKTATEN/traktat/2014-04-23-4 (read 2026-12-20)
- Market Taxation Guide – Norway (equities pages), Clearstream: https://www.clearstream.com/clearstream-en/res-library/market-coverage/market-taxation-guide-norway-1280474 (read 2026-12-15)
- Refunds of withholding tax on dividends for foreign shareholders (as read on 2026-12-20), Skatteetaten (Norwegian Tax Administration): https://www.skatteetaten.no/en/person/taxes/get-the-taxes-right/shares-and-securities/about-shares-and-securities/reduced-withholding-tax-on-dividends/refunds/ (read 2026-12-20)
- Form RF-1552 — Application for refund of Norwegian withholding tax under a Double Taxation Treaty (edition of 3 February 2025), Skatteetaten (Norwegian Tax Administration): https://www.skatteetaten.no/globalassets/skjema/alltid/rf-1552e_20250203_utfyllbar.pdf (read 2026-12-21)
- Fiscaal woonplaatsattest (particulieren), FOD Financiën / FPS Finance: https://fin.belgium.be/nl/particulieren/internationaal/fiscaal-woonplaatsattest (read 2026-12-20)
- Circulaire 2021/C/49 — FAQ betreffende het forfaitair gedeelte van de buitenlandse belasting (FBB) en dividenden van Franse oorsprong, FOD Financiën / FPS Finance (Fisconetplus): https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/6b1b4417-54d7-4878-878d-304de2bad5cb (read 2026-12-20)
- Circulaire 2025/C/69 betreffende het forfaitair gedeelte van de buitenlandse belasting (FBB) en dividenden van Franse oorsprong, FOD Financiën / FPS Finance (Fisconetplus): https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/d82b3865-84e5-4f35-8b25-969d91cd1c37 (read 2026-12-20)
- Artikel 285 WIB 92 (inkomsten 2026), FOD Financiën / FPS Finance (Fisconetplus): https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/2f889a75-bbd5-4449-bdab-5ff5eecae801 (read 2026-12-20)
- Inkomsten van spaargeld en beleggingen; Vrijstellingen dividenden, FOD Financiën / FPS Finance: https://fin.belgium.be/nl/particulieren/belastingaangifte/inkomsten/spaargeld-beleggingen (read 2026-12-20)
