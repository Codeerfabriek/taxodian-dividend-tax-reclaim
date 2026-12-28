# Reclaim foreign dividend tax: a skill for Claude and ChatGPT

Foreign countries often withhold more tax on a dividend than their tax treaty allows. This skill helps a private investor get the excess back. Describe a dividend, and the assistant works out how much can be reclaimed and by when, says which form and proof the tax office wants and where to send it, and writes the letter to your broker.

**For whom:** individuals with ordinary shares in a private account, living in the Netherlands, Belgium, Germany, Denmark, Norway, Sweden, Switzerland or the United States.

**Dividends from:** Austria, Belgium, Denmark, Finland, France, Germany, Ireland, Italy, Japan, Norway, Poland, Spain, Sweden and Switzerland.

**Not covered:** companies, funds, retirement accounts, shares held in an insurance (such as a Swedish kapitalförsäkring), and other countries. Where two countries have no tax treaty, such as Denmark and Spain, the skill says so.

## Read this first

- This is general information, not tax, legal or investment advice. Rules change. Check the tax office's own page before you file; every country file links to it and says when it was read.
- You check, sign and send the claim yourself. The skill files nothing.
- Only the files for residents of the Netherlands have been read by a second person. The others say so at the top.
- Do not put tax numbers or account numbers in the chat. The skill does not need them.

## Install

**Claude in the browser or the app:** download [taxodian-dividend-tax-reclaim.zip](https://github.com/Codeerfabriek/taxodian-dividend-tax-reclaim/releases/latest/download/taxodian-dividend-tax-reclaim.zip) and leave it zipped. In Claude, open Customize, then Skills, choose + and Upload a skill, and pick the file.

**Claude Code**

```
claude plugin marketplace add Codeerfabriek/taxodian-dividend-tax-reclaim
claude plugin install taxodian-dividend-tax-reclaim@taxodian
```

**ChatGPT on the web:** download [taxodian-dividend-tax-reclaim-chatgpt.zip](https://github.com/Codeerfabriek/taxodian-dividend-tax-reclaim/releases/latest/download/taxodian-dividend-tax-reclaim-chatgpt.zip) and leave it zipped. In ChatGPT, open Plugins, choose Add ZIP file, and pick the file. Not every account shows that option; OpenAI does not say which plans have it.

**ChatGPT Business, Enterprise, Healthcare or Edu:** you can also add the skill alone, with the first ZIP: Plugins, the Skills tab, Add, Upload from your computer. Your administrator can switch this off.

Both ZIP files hold the same skill, to the letter. The one for ChatGPT adds a small description file. The steps for ChatGPT follow OpenAI's help pages as read on 23 December 2026; we have not yet tried them in an account.

## Try it

- "I live in the Netherlands and received CHF 295 dividend on Nestlé in April 2025, of which CHF 103.25 tax was withheld. What can I get back?"
- "Here is a list of my foreign dividends from 2023 to 2025. Which ones are still worth reclaiming? I live in Germany."
- "Write a letter to my broker asking for the proof I need to reclaim Danish dividend tax. I live in Belgium."
- "I live in Sweden and got CHF 122 from Nestlé at Avanza; CHF 42.70 Swiss tax was withheld. Can I get some of it back?"

## What is inside

Instructions, one file per pair of countries (105), notes on brokers, and a small Python script that calculates amounts and deadlines from a list. The script reads the list you give it and the rates beside it; it does not use the internet and stores nothing.

**Your data:** the skill has no server, collects nothing and sends nothing to Taxodian. What you type is handled by the assistant you use: Claude under Anthropic's terms, ChatGPT under OpenAI's.

## Licence

Free to use and to pass on unchanged. You may not sell it, publish a changed version, or use the country files in a product or service of your own without permission. The full text is in [LICENSE](LICENSE).

## Questions and corrections

Found a rule, a form or an address that has changed? Write to info@taxodian.com with the link to the official page.

Taxodian is a product of Legal Reaction B.V. in the Netherlands: https://www.taxodian.com. It also has a free account to keep track of claims. You do not need it to use this skill. Taxodian is not affiliated with Anthropic or OpenAI.
