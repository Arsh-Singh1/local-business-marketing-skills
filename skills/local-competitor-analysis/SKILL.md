---
name: local-competitor-analysis
description: Compares a local business with the top 3 competitors in Google Maps and search for its main service and city, covering categories, reviews, rating, photos, website pages, offers, booking and calls to action, and finds where the business can win. Use when the user says "local competitor analysis", "competitor analysis", "why do they rank above me", "compare me with competitors", "who are my competitors" or "what are other dentists doing" (or any local business type).
---

# Local Competitor Analysis

> **Helper scripts:** `scripts/local.py` (and `scripts/mobile_check.py`) are inside this skill's own folder, not the user's project. Find them (often `.claude/skills/local-competitor-analysis/`, `.agents/skills/local-competitor-analysis/` or the same under the home folder) and run `python3 <that folder>/scripts/local.py ...` (on Windows `python` or `py`). `local.py` is Python standard library only, with no keys or installs. `mobile_check.py` needs Playwright once (`python3 -m pip install --user playwright` then `python3 -m playwright install chromium`; if pip refuses, use a virtual environment). If a script fails, do the check by reading the page yourself and say what you couldn't test. If you can't find them, search for this skill's `SKILL.md` (for example `find ~ -path "*local-competitor-analysis/SKILL.md" 2>/dev/null`; on Windows, search the user folder for `SKILL.md` in File Explorer) and use that folder.

Customers compare the 3 businesses they see in the map pack. Knowing exactly what those 3 do better (or worse) shows the fastest wins.

## Before you start
Read `local-marketing-context.md`. Get the money service and city.

## Step 1: Find the real competitors
Ask the user to search Google for "{service} {city}" and "{service} near me" from their business location (or on a phone nearby), and paste the top 3 map results: name, rating, review count, primary category (shown under the name), and website. Don't scrape Google: its terms forbid it, and results change with the searcher's location anyway.

## Step 2: Compare the websites
```bash
python3 <skill>/scripts/local.py page https://our-site.com https://competitor-a.com https://competitor-b.com https://competitor-c.com --city "Austin" --service "dentist"
```
Then open each site and note: the headline offer, prices or "from" prices, guarantees, booking options, how fast you can call or book on a phone, reviews shown, and the services they give their own pages.

## Step 3: The comparison table
| | Us | A | B | C |
|---|---|---|---|---|
| Rating / reviews | | | | |
| Reviews in the last 3 months (ask the user to check) | | | | |
| Primary category | | | | |
| Photos on the profile (rough count) | | | | |
| Page for the money service | | | | |
| Title has service + city | | | | |
| Click-to-call / online booking | | | | |
| Offer or reason to choose them | | | | |
| Local page check score | | | | |

## Output
Save `competitor-analysis.md`: the table, where each competitor is stronger and why that likely matters, where the user can win (gaps all 3 leave open), and a 30-day plan of 5 actions in order.

## Rules
- Compare only what's public. Never suggest fake reviews of competitors, copying their content, or reporting their genuine reviews.
- Say when a difference is a guess (for example, why one ranks higher) rather than a fact.
