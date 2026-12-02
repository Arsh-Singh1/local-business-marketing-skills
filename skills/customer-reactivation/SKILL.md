---
name: customer-reactivation
description: Plans a win-back campaign to bring past customers, patients or clients back, using the business's own customer list. Covers who to contact, the reason to come back, email, SMS and WhatsApp messages, a 3-step schedule, consent rules and tracking in Google Sheets. Use when the user says "reactivation campaign", "win back customers", "bring back old patients", "recall", "past customers", "dormant customers", "re-engagement email" or "my old clients don't come back".
---

# Customer Reactivation

Past customers already know and trust the business. Bringing back a few of them is usually cheaper than winning new ones, and many just need a reminder and an easy way to book.

## Before you start
Read `local-marketing-context.md`. Ask: what list they have (a CSV export from their booking or billing system with name, contact, last visit date and service), how they collected the contacts (and whether people agreed to hear from them), and the main service people should come back for.

## Step 1: Segment the list
In a Google Sheet, split by last visit: 6 to 12 months, 12 to 24 months, over 24 months. Remove: anyone who unsubscribed or complained, people known to have moved away, and anyone who shouldn't be contacted for a sensitive reason. Health businesses: also leave out anyone who is deceased or under a clinician's care elsewhere if known.

## Step 2: A real reason to come back
Pick one, true and specific: a routine visit that's typically due ("it's been a year since your last visit", never the condition or treatment), something new (a service, a technology, a team member, longer hours), a limited, real offer, or simply "we haven't seen you in a while". The reason should match each segment.

## Step 3: Messages
Write in the business's voice, short:
1. **Email (day 0):** personal subject ("{name}, it's been a while"), 3 to 5 lines, the reason, one button to book or a phone number.
2. **SMS or WhatsApp (day 4),** only to people who agreed to texts: one line with the reason and the booking link.
3. **Last email (day 10):** a short, friendly last note. Then stop for this campaign.

Every email: the business name and address, and an easy unsubscribe. Every text: the business name and how to opt out (for example "Reply STOP to opt out").

## Step 4: Track
Columns: name, segment, messages sent, opened or replied, booked (date), revenue if known, opted out. Report: bookings per 100 contacted, by segment and message.

## Output
Save `reactivation-campaign.md` with the segments and their sizes, the reason per segment, every message, the schedule, the sheet columns and the compliance checklist.

## Rules (general guidance, not legal advice)
- Use only the business's own customer list. Never buy lists.
- **UK and EU:** the "soft opt-in" lets a business email (and in the UK, text) its own past customers about its own similar services, but only if they were given a chance to opt out when their details were collected and in every message since. For people who haven't bought in years, or where that wasn't done, prefer explicit consent or skip them.
- **US:** marketing email is allowed with a clear opt-out and the business address. Marketing texts need prior written consent, business texting numbers usually need carrier registration (10DLC), and opt-outs must be honoured however the person asks (not only "STOP"), within 10 business days.
- **WhatsApp** business messages need the person's opt-in and, outside a recent conversation, approved message templates.
- Health and legal businesses: no condition, treatment or case details in any message.
- Honour every opt-out immediately and keep it on file.
