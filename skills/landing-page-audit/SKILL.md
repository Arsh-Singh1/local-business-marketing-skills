---
name: landing-page-audit
description: Audits a local business landing page for conversion, finding why visitors and ad clicks don't turn into calls, bookings or form leads. Tests the page on real phone screen sizes for covered submit buttons, sticky bars that jump to the wrong form, sideways scrolling and missing call buttons, then checks the offer, trust, form length and tracking, and gives exact fixes. Use when the user says "landing page audit", "my ads get clicks but no leads", "website not converting", "conversion rate", "CRO", "landing page review" or "why is nobody filling my form".
---

# Landing Page Audit

> **Helper scripts:** `scripts/local.py` (and `scripts/mobile_check.py`) are inside this skill's own folder, not the user's project. Find them (often `.claude/skills/landing-page-audit/`, `.agents/skills/landing-page-audit/` or the same under the home folder) and run `python3 <that folder>/scripts/local.py ...` (on Windows `python` or `py`). `local.py` is Python standard library only, with no keys or installs. `mobile_check.py` needs Playwright once (`python3 -m pip install --user playwright` then `python3 -m playwright install chromium`; if pip refuses, use a virtual environment). If a script fails, do the check by reading the page yourself and say what you couldn't test. If you can't find them, search for this skill's `SKILL.md` (for example `find ~ -path "*landing-page-audit/SKILL.md" 2>/dev/null`; on Windows, search the user folder for `SKILL.md` in File Explorer) and use that folder.

When a page gets clicks but few leads, look for a broken page before blaming the traffic. A common example: a fixed "Request appointment" bar at the bottom of the phone screen sits over the form's submit button, and tapping it scrolls visitors to a second, empty form far down the page. In the ads account it just looks like bad traffic, until someone tests the page on a phone.

## Step 1: The phone test (do this first)
```bash
python3 <skill>/scripts/mobile_check.py https://example.com/book https://example.com/whitening
```
It tests each page at 3 phone sizes. It never fills or submits a form or taps a link that leaves the page, and it blocks form posts, webhooks and known trackers, so it shouldn't create a lead or a conversion (check the ads account for a stray visit after testing a live page). It FAILS a page if a submit button is covered, a sticky bottom button jumps away from the form on screen, the page is wider than the phone, or no call, book or contact button shows on the first screen. Every FAIL is the first fix, before anything else.

If Playwright can't be installed, ask the user to open the page on their own phone, fill the form up to (not including) the last tap, and tell you what covers what.

## Step 2: The page check
```bash
python3 <skill>/scripts/local.py page https://example.com/book --city "Austin" --service "dentist"
```
Use it for: click-to-call, form length, reviews on the page, booking, tracking tags and noindex.

## Step 3: Read it like a customer (5-second test)
Open the page and answer, as someone on a phone who clicked an ad:
1. Within 5 seconds, can I tell what this is, for whom, and where? (Service + city in the headline)
2. Is there a reason to act now, and is it specific? (A clear offer, availability, a price or "from" price if allowed)
3. Why trust them? (Rating and review count near the top, real photos, credentials, years, guarantees that are true)
4. Is the next step obvious and easy? (One main action repeated; call button; form with 3 to 5 fields)
5. Does the page match the ad that sent me here? (Same service, same offer, same words)

## Step 4: Tracking
A lead the ads system doesn't see can't be optimised for. Check that form submits and calls from the page count as conversions in their ads account (ask the user, or have them test once). No tracking means the ads are flying blind.

## Output
Save `landing-page-audit.md`:
1. **Broken (fix today):** every FAIL from the phone test, with the exact fix (for example, "hide the fixed bar while any form is on screen, and make its button scroll to the nearest form").
2. **Top 5 conversion fixes** in order of impact, with new copy written out (headline, subhead, button text, trust line).
3. **Tracking gaps.**
4. **Test again:** re-run `mobile_check.py` after every change, and before ads go live on any new page.

## Rules
- A sticky call-to-action must hide while a form is on screen and must scroll to the nearest form. Nothing fixed may sit over a submit button.
- Don't submit real forms to test unless the user asks and warns their team. A fake lead can trigger real calls and count as a fake conversion.
- If the page has clicks but few leads, ask for screen recordings or heatmaps (free tools like Microsoft Clarity) before rewriting copy: many "book" taps with no submits means a broken page.
