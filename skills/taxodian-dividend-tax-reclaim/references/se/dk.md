# Dividend tax of Denmark, claimed back by an individual living in Sweden

Checked against official pages on 2026-12-27. Not yet read by a second person: compare the steps with the tax office's own instructions before filing.

## In short

- Normal withholding rate: 27%
- Denmark may keep: 15% of the gross dividend
- Last day to file: 5 years from the payment date. Five years from the time the dividend tax was withheld (skat.dk and section A.B.4.1.4.2 of the Danish legal guide, after the Supreme Court's judgment of 11 June 2026). The Nordic tax treaty of 1996 has no article on refunds and sets no period of its own, and the legal guide's page on it names none. Dividend paid 15-05-2026 → file by 15-05-2031.
- Usual route: Refund claim at the tax office
- What is usually reclaimable: 12 percentage points (27% withheld vs 15% treaty cap).
- Minimum amount: No official de minimis — compare the claim with what the papers cost.
- Several dividends on one claim: yes. The online claim takes up to 20 distributions of one shareholder (skat.dk, read on 2026-12-22).

Denmark withholds 27%; the Nordic tax treaty of 1996 (Art. 10(3)) caps it at 15%, so individuals reclaim 12 points via the ONLINE claim form on skat.dk, which is one form for every foreign shareholder (with MitID, or without login for a claimant who has no Danish credentials). Required uploads: a statement of residence for tax purposes on the DISTRIBUTION DATE, certified by the Swedish Tax Agency (Skatteverket) and showing full tax liability, plus shareholding/dividend/withholding documentation. The deadline: five years from the time the dividend tax was withheld. The refund is paid in Danish kroner only, and the receiving bank must be able to take kroner. Interest is paid when processing exceeds six months (sec. 69 B); post-2015, beneficial-ownership scrutiny is strict. The claimant (or an intermediary via the official bulk format) files.

## Routes

### Net withholding at treaty rate

Lower rate at the moment of payment; not available. No generally available at-source scheme exists for foreign portfolio individuals — dividends are withheld at 27% and relief runs through the refund. Custodian-specific arrangements would require custodian confirmation. Clearstream offers none for Danish equities either.

### Quick refund

Quick refund through the bank; not available. No quick-refund mechanism is offered by Skattestyrelsen. Clearstream offers none either.

### Bulk claims via an intermediary

Refund through the bank or custodian; requires custodian confirmation. Skattestyrelsen officially documents a bulk-claim submission format for intermediaries — available through a participating custodian/service provider; reflective of the underlying online-claim procedure. Whether the broker uses it is broker-specific. Clearstream offers a standard refund to its client banks for treaty residents, individuals included, with heavy ownership evidence per claim: account statements for every bank in the chain, custody statements with movements until six months after the distribution, and trade vouchers for six months either side.
- Practical deadline: Clearstream needs the documents two months before the statutory deadline.

### Direct online claim to Skattestyrelsen

Refund claim at the tax office; available. The beneficial owner files the ONLINE claim form on skat.dk. It is one form for every foreign shareholder: skat.dk has no separate form, annex or office for a resident of Sweden. There are two ways in: with MitID, the Danish eID, or the form without MitID, which is the route for a claimant who has no Danish credentials. skat.dk names no sign-in with another country's eID, so whether the sign-in takes a Swedish eID under eIDAS was not found. The form without MitID opened without credentials on 27 December 2026, in Danish or English: six steps (applicant, shareholder, refund details, other documentation, payout details, summary); the country of residence is chosen from a list that includes Sweden, and a person is identified by a Danish CPR number, a TIN or neither. One shareholder per claim, up to 20 distributions per claim. Uploads: the certified statement of residence covering the distribution date, and documentation of shareholding, dividend and tax withheld. No route between the Nordic tax offices was found for dividend tax: the Nordic agreement on the collection and transfer of tax lets tax be transferred to the country of residence at the request of its tax authority, but names tax on income from work, pensions and business only (its Art. 8). The excess is claimed from the Danish tax agency by the shareholder.
- How: Online claim form on skat.dk (digital uploads)
- How long it takes: If processing exceeds six months, interest is paid on the refund (sec. 69 B). Post-2015 scrutiny means long tails are common (secondary).

## Steps

1. **Identify the dividend and the Danish security** (claimant). Check that the ISIN begins with DK; verify SE residence and beneficial ownership — Denmark applies STRICT beneficial-ownership scrutiny; check for securities lending and for a long chain of banks.
2. **Compute the reclaimable excess** (claimant). Reclaimable = withheld − (gross × 15%). Example: DKK 10,000 gross, DKK 2,700 withheld → 2,700 − 1,500 = DKK 1,200 reclaimable; residual → Swedish credit (avräkning, at most the treaty's 15%).
3. **Choose the route** (claimant). Select the direct online claim (default). NOTE the deadline: five years from the time the dividend tax was withheld. Until June 2026 Denmark applied three years from receipt.
4. **Obtain the certified residence declaration** (tax office of the home country). Skat.dk asks for a statement of the shareholder's place of residence for tax purposes AT THE TIME OF THE DISTRIBUTION, certified by the foreign competent authority and showing full tax liability in the home country; a passport copy or a tax return is not enough. It offers its own form 02.050 (Danish and English, certified by the tax authority of the home country) as an example, not as a requirement, and says that the home country may have its own rules for such statements. So either apply to the Swedish Tax Agency (Skatteverket) for the Swedish certificate of tax residence (hemvistintyg), for Denmark and for the year of the distribution, or fill in form 02.050 and send it to that office to be certified. Scan the certified document for upload.
5. **Collect shareholding, dividend and withholding documentation** (bank or broker). Document the shareholding at the distribution, the dividend received and the Danish tax withheld — digital copies suffice for the online upload.
6. **Prepare the online claim data** (claimant). Gather the data (claimant, dividend lines, bank details) and the papers to upload for entry into the skat.dk online form — a portal entry, not a PDF.
7. **File the online claim on skat.dk** (claimant). File via the online claim form — MitID login where available, otherwise the no-login route. Record the confirmation/reference. Deadline: The claim must be made within five years from the time the dividend tax was withheld.
8. **Answer Skattestyrelsen scrutiny requests** (claimant). Expect beneficial-ownership questions; respond with chain evidence. Interest accrues on the refund when processing exceeds six months (sec. 69 B).
9. **Receive and check the refund (+ any sec. 69 B interest)** (claimant). Match the refund and any interest supplement separately. The refund is paid in Danish kroner only, and skat.dk says the receiving bank must be able to take kroner. The claim form's payout step provides for an account outside Denmark: it has fields for the bank's name, the account holder's name and address, SWIFT, IBAN and a routing number. Those are the form's field names as read in its HTML on 22 December 2026; the step was not opened again on 27 December 2026, and the labels on screen and which fields are compulsory were not seen — capture what the form asks at filing time.
10. **The tax that stays abroad: the Swedish return** (claimant). Sweden credits foreign tax on a dividend against the Swedish tax on that income (avräkning, lagen (1986:468) om avräkning av utländsk skatt), but only final foreign tax, never more than the source country may charge under the tax treaty and never more than the Swedish tax on the foreign income. What was withheld above the treaty rate is not credited: Skatteverket tells the taxpayer to ask the source country for it. For dividends from Denmark the treaty rate is 15% of the gross dividend (art. 10(3) of the Nordic tax treaty, lag (1996:1512)), so at most 15% is credited in Sweden. Where the foreign tax is on the bank's income statement (kontrolluppgift) Skatteverket gives the credit automatically, counting 15% of the dividend for every country except Austria (10%) and the United Kingdom (5%); the specification to the return shows the amount. Without an income statement, or where the automatic amount is wrong, the claimant asks for the credit under 'Övriga upplysningar' in the income tax return (Inkomstdeklaration 1) for the year of the dividend, or on form SKV 2703, and must be able to show that the tax was paid. With a deficit in capital income at most SEK 500 is credited; what cannot be credited can be carried forward for five years, on request. For shares on an investeringssparkonto (ISK) the credit cannot exceed the Swedish tax on the account's standard income. If foreign tax for which a credit was given is reduced afterwards, the claimant must report that to Skatteverket within three months of the decision (form SKV 2705). Swedish relief, not part of the foreign reclaim.

## Forms

- **Online claim**, Claim refund of Danish dividend tax (digital form) (Skattestyrelsen): https://skat.dk/en-us/businesses/companies-and-foundations/companies-and-foundations/declaring-and-paying-dividends-and-dividend-tax/claiming-refund-of-danish-dividend-tax. One shareholder per claim, up to 20 distributions. Digital uploads; exports the data and bundle.

## Documents

- **Residence declaration certified by the Swedish Tax Agency (Skatteverket) (distribution date)** (mandatory; from: Swedish Tax Agency (Skatteverket)). Must attest residence at the time of the distribution.
- **Documentation of shareholding, dividend and tax withheld** (mandatory; from: Broker / account bank). 
- **Custody statements at the distribution date** (mandatory; from: Broker / account bank). 

## Proof of residence

A statement of residence for tax purposes at the time of the distribution, certified by the foreign competent authority (the Swedish Tax Agency (Skatteverket)) and showing full tax liability in the home country: either the Swedish certificate of tax residence (hemvistintyg) or the Danish form 02.050 certified by that office. skat.dk offers the form as an example and does not say which of the two it prefers.

- Prepare the residence declaration for the distribution date
- Request certification from the claimant's Swedish Tax Agency (Skatteverket)
- Upload the certified scan with the online claim

Tied to the distribution date

Whether one certified declaration covers several distributions in a year — Requires tax-authority confirmation. Sweden: Skatteverket issues a certificate of residence under a tax treaty (hemvistintyg), in Swedish and English, for the country it will be used in and for the year named in the application. It is applied for in the e-service 'Hemvistintyg' (a Swedish e-legitimation is needed) or on form SKV 2734 'Beställning av hemvistintyg', sent through the web form 'Ställ en fråga eller lämna ett svar' or by post to Skatteverket, 205 30 Malmö. The application states the personnummer, a foreign tax number if there is one, the country and the year. Skatteverket sends the certificate to the claimant's digital mailbox, or by ordinary post to the registered address where there is none; not by e-mail. A certificate for the coming year is issued from 1 December. Where a foreign tax authority or bank has a form of its own on which Skatteverket is asked to certify residence, that form cannot go through the e-service: it is sent to Skatteverket by the same web form or by post to the Malmö address. Skatteverket's pages state no fee and no processing time. A representative encloses a power of attorney (original or certified copy).

## Signatures

- Online claim: Claimant (digital identity where MitID is used) (electronic signature allowed). Digital filing; the no-login route's authentication mechanics — Not publicly confirmed in detail.

## Where to send it

- Skattestyrelsen: Online dividend-tax refund claims (individuals; MitID or no-login route). Online: https://skat.dk/en-us/businesses/companies-and-foundations/companies-and-foundations/declaring-and-paying-dividends-and-dividend-tax/claiming-refund-of-danish-dividend-tax. (read 2026-08-06)

Order of the papers: Online claim entry (claimant, dividend lines, bank details); Upload: certified residence declaration; Upload: shareholding/dividend/withholding documentation.

## After filing

Digital; strict beneficial-ownership scrutiny; respond with chain evidence.

## The refund

The refund is paid in Danish kroner only, and skat.dk says the receiving bank must be able to take kroner. The claim form's payout step provides for an account outside Denmark: it has fields for the bank's name, the account holder's name and address, SWIFT, IBAN and a routing number. Those are the form's field names as read in its HTML on 22 December 2026; the step was not opened again on 27 December 2026, and the labels on screen and which fields are compulsory were not seen. An interest supplement is paid when processing exceeded six months (sec. 69 B).

## If the claim is refused

Complaint mechanics (Skatteankestyrelsen route) — Requires tax-authority confirmation.

## Tax that is not refunded: relief in Sweden

Sweden credits foreign tax on a dividend against the Swedish tax on that income (avräkning, lagen (1986:468) om avräkning av utländsk skatt), but only final foreign tax, never more than the source country may charge under the tax treaty and never more than the Swedish tax on the foreign income. What was withheld above the treaty rate is not credited: Skatteverket tells the taxpayer to ask the source country for it. For dividends from Denmark the treaty rate is 15% of the gross dividend (art. 10(3) of the Nordic tax treaty, lag (1996:1512)), so at most 15% is credited in Sweden. Where the foreign tax is on the bank's income statement (kontrolluppgift) Skatteverket gives the credit automatically, counting 15% of the dividend for every country except Austria (10%) and the United Kingdom (5%); the specification to the return shows the amount. Without an income statement, or where the automatic amount is wrong, the claimant asks for the credit under 'Övriga upplysningar' in the income tax return (Inkomstdeklaration 1) for the year of the dividend, or on form SKV 2703, and must be able to show that the tax was paid. With a deficit in capital income at most SEK 500 is credited; what cannot be credited can be carried forward for five years, on request. For shares on an investeringssparkonto (ISK) the credit cannot exceed the Swedish tax on the account's standard income. If foreign tax for which a credit was given is reduced afterwards, the claimant must report that to Skatteverket within three months of the decision (form SKV 2705). Swedish relief, not part of the foreign reclaim.

## Not certain

Say these to the user where they matter; do not fill the gap with a guess.

- No-login route mechanics and representative filing for single claims — Requires tax-authority confirmation
- Payment to an account in Sweden: which of IBAN, SWIFT and routing number the form makes compulsory, whether the account must be the shareholder's own, and what the claimant's bank does with, and charges for, an incoming payment in Danish kroner were not found — capture from the claim form at filing
- Whether one certified residence declaration covers multiple distributions — Requires tax-authority confirmation
- The five years rest on skat.dk's general statement, on section A.B.4.1.4.2 of the Danish legal guide and on the silence of the Nordic tax treaty; skat.dk says that treaties may set special periods and names none
- Whether the Nordic tax offices settle Danish dividend tax between them in any case was not found. The Nordic agreement on the collection and transfer of tax (trækaftalen; circular no. 174 of 3 December 1997, annex 2) names tax on income from work, pensions and business only, and the legal guide's page on it does not mention dividends; the page of the Nordic tax portal (nordisketax.net) on Danish shares could not be read
- Sign-in: skat.dk names MitID and the form without MitID only. The MitID sign-in runs through Denmark's NemLog-in; whether it takes a Swedish eID under eIDAS for this claim form was not found. The form without MitID needs no credentials
- Skat.dk does not say which document of the Swedish Tax Agency (Skatteverket) it takes: it asks for a statement certified by the foreign competent authority that covers the date of the distribution and shows full tax liability, and offers form 02.050 as an example. That the Swedish certificate of tax residence (hemvistintyg) is accepted in place of the form is not said in so many words — Requires tax-authority confirmation
- In which language enclosures may be uploaded is not stated; the form and its guidance are in Danish and English
- Skatteverket's page on the hemvistintyg says a foreign authority's or bank's own form, on which Skatteverket is asked to certify residence, is sent in outside the e-service (web form or post to Malmö). It does not say in so many words that the form comes back signed or stamped, how long that takes, or whether the paper original has to be posted rather than uploaded
- No fee and no processing time for the hemvistintyg are stated on Skatteverket's pages
- Whether a hemvistintyg is issued for an earlier year was not found: the application names 'the year the certificate is to apply to', and the page only says from when one for the coming year is issued
- Skatteverket's legal guidance (Rättslig vägledning, www4.skatteverket.se) refused automated reading, so what counts as final foreign tax, and whether tax that a source country refunds on application under its own law is creditable in Sweden, was read on the public pages only
- The dividend articles of the treaties with Belgium, Germany, Spain, France and Italy were read in the government bills (original wording); the consolidated texts could not be read, and later protocols were checked for France only
- No Skatteverket page was found that describes, per source country, how a Swedish resident reclaims foreign dividend tax or which foreign forms Skatteverket certifies
- A Swedish kapitalförsäkring: the insurer owns the shares and has the credit for foreign tax against its avkastningsskatt; whether and how an insurer reclaims foreign tax above the treaty rate was not found, and the policyholder has no claim of their own in what was read
- No Swedish official page was read that says an ordinary Swedish bank account has an IBAN, or anything about how a refund from abroad is received

## Sources

- Claiming refund of Danish dividend tax, Skattestyrelsen (skat.dk): https://skat.dk/en-us/businesses/companies-and-foundations/companies-and-foundations/declaring-and-paying-dividends-and-dividend-tax/claiming-refund-of-danish-dividend-tax (read 2026-08-03)
- DK-SE treaty (Nordic Convention on income and capital: multilateral, Helsinki, 23 September 1996, between Denmark, the Faroe Islands, Finland, Iceland, Norway and Sweden; protocols of 6 October 1997, 4 April 2008 and 29 August 2018, of which only the 2008 protocol touches the dividend article), official publication of the treaty: https://data.riksdagen.se/dokument/sfs-1996-1512.text (read 2026-12-27)
- Market Taxation Guide – Denmark (equities pages), Clearstream: https://www.clearstream.com/clearstream-en/res-library/market-coverage/market-taxation-guide-denmark-1279440 (read 2026-12-15)
- Announcement C26032 – Denmark: Supreme Court confirms 5-year reclaim period for WHT reclaims, Clearstream: https://www.clearstream.com/clearstream-en/res-library/tax-announcements/c26032-5361814 (read 2026-12-15)
- Claiming refund of Danish dividend tax (as read on 2026-12-21), Skattestyrelsen (skat.dk): https://skat.dk/en-us/businesses/companies-and-foundations/companies-and-foundations/declaring-and-paying-dividends-and-dividend-tax/claiming-refund-of-danish-dividend-tax (read 2026-12-20)
- Claiming refund of Danish dividend tax (English and Danish pages, as read on 2026-12-27), Skattestyrelsen (skat.dk): https://skat.dk/en-us/businesses/companies-and-foundations/companies-and-foundations/declaring-and-paying-dividends-and-dividend-tax/claiming-refund-of-danish-dividend-tax (read 2026-12-27)
- 02.050 DA/EN – Place of residence statement for private individuals (Refund of dividend tax), form page, Skattestyrelsen (skat.dk): https://skat.dk/en-us/help/forms/02-tax-certificates/02050-hjemstedserklaering-for-privatpersonerplace-of-residence-statement-for-private-individuals (read 2026-12-27)
- Online claim form for refund of Danish dividend tax, route without MitID (first step, as read on 2026-12-27), Skattestyrelsen: https://udbytterefusion.skat.dk/SelfService/submission/submit/Skattestyrelsen (read 2026-12-27)
- Den juridiske vejledning 2026-2, A.B.4.1.4.2 Tilbagebetaling af udbytteskat, Skattestyrelsen (legal guide): https://info.skat.dk/data.aspx?oid=2089962 (read 2026-12-27)
- Den juridiske vejledning 2026-2, C.F.9.2.14.8.2 Norden — Gennemgang af DBO'en, Skattestyrelsen (legal guide): https://info.skat.dk/data.aspx?oid=2083402 (read 2026-12-27)
- Den juridiske vejledning 2026-2, C.F.9.2.14.8.3 Norden — Bistandskonvention og trækaftale, Skattestyrelsen (legal guide): https://info.skat.dk/data.aspx?oid=2296786 (read 2026-12-27)
- Hemvistintyg, Skatteverket: https://www.skatteverket.se/privat/internationellt/hemvistintyg.4.70ac421612e2a997f85800093362.html (read 2026-12-27)
- Beställning av hemvistintyg (SKV 2734), Skatteverket: https://www.skatteverket.se/privat/etjansterochblanketter/blanketterbroschyrer/blanketter/info/2734.4.4a4d586616058d860bcd1ff.html (read 2026-12-27)
- Avräkning av utländsk skatt, Skatteverket: https://www.skatteverket.se/privat/internationellt/avrakningavutlandskskatt.4.7856a2b411550b99fb7800088114.html (read 2026-12-27)
- Automatisk avräkning av utländsk skatt, Skatteverket: https://www.skatteverket.se/privat/internationellt/avrakningavutlandskskatt/automatiskavrakningavutlandskskatt.4.3684199413c956649b512df5.html (read 2026-12-27)
- Lag (1986:468) om avräkning av utländsk skatt (ändrad t.o.m. SFS 2025:1354), Sveriges riksdag (Svensk författningssamling): https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-1986468-om-avrakning-av-utlandsk-skatt_sfs-1986-468/ (read 2026-12-27)
- Kan jag få avräkning för utländsk skatt som jag har betalt för utländska aktier som finns på mitt investeringssparkonto?, Skatteverket: https://www.skatteverket.se/privat/etjansterochblanketter/svarpavanligafragor/investeringssparkonto/investeringssparkonto/kanjagfaavrakningforutlandskskattsomjagharbetaltforutlandskaaktiersomfinnspamittinvesteringssparkonto.5.71004e4c133e23bf6db80001429.html (read 2026-12-27)
- Svar på vanliga frågor - Kapitalförsäkringar, Skatteverket: https://www.skatteverket.se/privat/etjansterochblanketter/svarpavanligafragor/kapitalforsakringar.4.71004e4c133e23bf6db80001094.html (read 2026-12-27)
- Lag (1990:661) om avkastningsskatt på pensionsmedel (ändrad t.o.m. SFS 2023:761), Sveriges riksdag (Svensk författningssamling): https://data.riksdagen.se/dokument/sfs-1990-661.text (read 2026-12-27)
- Sweden - Information on Tax Identification Numbers, OECD (AEOI portal; information supplied by Sweden): https://www.oecd.org/content/dam/oecd/en/topics/policy-issue-focus/aeoi/sweden-tin.pdf (read 2026-12-27)
- Lag (1996:1512) om dubbelbeskattningsavtal mellan de nordiska länderna (ändrad t.o.m. SFS 2024:1276), Sveriges riksdag (Svensk författningssamling): https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/_sfs-1996-1512/ (read 2026-12-27)
- Not an official source: Post-2015 processing environment (read 2026-08-03)
