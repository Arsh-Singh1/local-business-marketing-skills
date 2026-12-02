---
name: local-marketing-context
description: Sets up the local business marketing context every other skill in this pack reads, so the owner explains their business, services, area, customers and competitors only once. Asks 10 quick questions and saves local-marketing-context.md. Use first, or when the user says "local marketing", "marketing for my business", "get more customers", "small business marketing", "more patients", "more bookings" or when another skill needs context that doesn't exist yet.
---

# Local Marketing Context

Local marketing comes down to three questions: can people nearby find you, do they trust you, and is it easy to book or call? This skill learns the business once so every other skill can answer them.

## Steps
1. If `local-marketing-context.md` already exists in the project folder, read it, show a 5-line summary and ask what changed. Update only that.
2. If the user shared their website or Google Maps listing link, read what you can first so you ask fewer questions.
3. Ask these, all at once, in plain words. Accept short answers. Skip any the website already answered.

| # | Question | Why it matters |
|---|---|---|
| 1 | Business name, type, and the full address (or service area if you go to customers) | Local search starts with where |
| 2 | Your top 3 services, and which one makes the most money | Pages, ads and posts focus there |
| 3 | Which towns or neighbourhoods do customers come from? | The area to win |
| 4 | Who is your typical customer, and why do they pick you? | Words for every page and post |
| 5 | How do new customers reach you now: calls, forms, walk-ins, WhatsApp, online booking? | Where leads can be lost |
| 6 | How many new customers a month now, and how many would you like? | The goal |
| 7 | Your Google rating and number of reviews | Trust baseline |
| 8 | 3 competitors nearby that customers compare you with | Who to beat |
| 9 | Do you run ads now? Where, and roughly what monthly budget? | Paid vs free work |
| 10 | Anything you can't say or offer (rules for your profession, prices you won't publish) | Guardrails |

If the user can't answer something, make a reasonable guess from their website, mark it [assumed], and ask them to check those lines.

4. Save `local-marketing-context.md` with these sections: **Business** (name, type, address or service area, phone, website, booking method), **Money services**, **Area**, **Customers and why they choose us**, **Lead channels**, **Goal**, **Reviews baseline**, **Competitors**, **Ads**, **Never say**.
5. Suggest the next step: `local-seo-audit` for a full check, or `google-business-profile` if the Google listing is weak.

## Rules
- Never invent reviews, ratings, prices or credentials.
- Keep the file under one page. The file stays on the user's computer.
