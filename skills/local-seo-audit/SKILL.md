---
name: local-seo-audit
description: Runs a local SEO audit for a small business, checking the website page for the city and service in the title and headings, phone and address, LocalBusiness schema, map, reviews, noindex mistakes and speed, plus the Google Business Profile, name, address and phone consistency across directories, and service and area pages. Gives a prioritized fix list. Use when the user says "local SEO", "local SEO audit", "rank locally", "SEO for my business", "why don't I show up on Google", "near me searches" or "SEO for dentists" (or any local business type).
---

# Local SEO Audit

> **Helper scripts:** `scripts/local.py` (and `scripts/mobile_check.py`) are inside this skill's own folder, not the user's project. Find them (often `.claude/skills/local-seo-audit/`, `.agents/skills/local-seo-audit/` or the same under the home folder) and run `python3 <that folder>/scripts/local.py ...` (on Windows `python` or `py`). `local.py` is Python standard library only, with no keys or installs. `mobile_check.py` needs Playwright once (`python3 -m pip install --user playwright` then `python3 -m playwright install chromium`; if pip refuses, use a virtual environment). If a script fails, do the check by reading the page yourself and say what you couldn't test. If you can't find them, search for this skill's `SKILL.md` (for example `find ~ -path "*local-seo-audit/SKILL.md" 2>/dev/null`; on Windows, search the user folder for `SKILL.md` in File Explorer) and use that folder.

Local search has two results to win: the map pack (driven by the Google Business Profile) and the normal results below it (driven by the website). This audit checks both and gives the few fixes that matter most.

## Before you start
Read `local-marketing-context.md` (run `local-marketing-context` first if it's missing). Get the website, the main city and the money service.

## Step 1: Check the website pages
Run it on the home page and the page for the money service:
```bash
python3 <skill>/scripts/local.py page https://example.com --city "Austin" --service "dentist"
python3 <skill>/scripts/local.py page https://example.com/teeth-whitening --city "Austin" --service "whitening"
```
It reports problems and what's already right: noindex, title and H1 with the service and city, description, click-to-call, address, LocalBusiness schema, map, reviews on the page, booking, form length, mobile setup, https, speed and tracking. It reads the raw page, so if something looks missing, open the page and confirm before reporting it.

## Step 2: Pages the site should have
- One page per money service (not one "Services" page listing everything), each with its own title, a clear call to action, photos, FAQs and reviews about that service.
- If they serve several towns, a page per main town only when there's something real to say about each (directions, local photos, local reviews). Copy-paste city pages with only the name swapped hurt more than they help.
- Contact page with the full name, address and phone (NAP), hours, and a map.

## Step 3: Google Business Profile
Run through `google-business-profile`. The primary category, reviews and photos usually matter more than anything on the website.

## Step 4: Consistency across the web
Ask the user to search their business name and phone on Google and check the top directories for their country and trade (for example Apple Maps, Bing Places, Yelp, Facebook, industry directories). The name, address and phone must match the Google profile exactly. Old addresses and phone numbers confuse Google and customers.

## Step 5: Report
Save `local-seo-audit.md`:
1. A one-paragraph summary: what's holding them back.
2. Top 5 fixes ordered by impact and effort, each with exactly what to change (for example, the new title tag text, the schema JSON-LD block to paste, filled in with their real details).
3. Everything else, grouped by website, Google profile and directories.
4. What to check again in 30 days.

## Rules
- Never promise rankings or a timeline. Local rankings also depend on where the searcher is.
- Don't recommend buying links, fake reviews or fake locations.
- Next: `landing-page-audit` to turn more visitors into calls, `local-competitor-analysis` to compare with the top 3.
