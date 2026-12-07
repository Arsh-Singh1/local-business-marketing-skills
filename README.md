# Local Business Marketing Skills for Claude Code, Codex and AI agents

**10 free local marketing skills that turn your AI agent into a marketer for your clinic, salon, gym, restaurant, law firm or trade business.** Rank in Google Maps, get more Google reviews and answer them well, fix local SEO, test your landing page on real phone sizes, plan Google Ads, stop losing enquiries, size up competitors and win back past customers.

Built by [ApsteQ](https://apsteq.com), a marketing agency, from the playbook we use with local businesses such as dental clinics. Made by [Arsh Singh](https://github.com/Arsh-Singh1).

![License: MIT](https://img.shields.io/badge/license-MIT-blue) ![Skills: 10](https://img.shields.io/badge/skills-10-green) ![No API keys](https://img.shields.io/badge/API%20keys-none-brightgreen) ![By ApsteQ](https://img.shields.io/badge/by-ApsteQ-black)

- **No accounts, no API keys, no paid tools.** Nothing logs in to your Google account. You paste, it writes.
- **Works with** Claude Code, OpenAI Codex, Cursor, Gemini CLI and any agent that reads `SKILL.md` files.
- **Made for business owners, not marketers.** Talk in plain English.

---

## Install

**Any agent (recommended):**
```bash
npx skills add Arsh-Singh1/local-business-marketing-skills
```

**Claude Code plugin:**
```
/plugin marketplace add Arsh-Singh1/local-business-marketing-skills
/plugin install local-business-marketing-skills@local-business-marketing-skills
```

**By hand:** copy the folders inside `skills/` into your agent's skills folder (for Claude Code: `~/.claude/skills/`).

Requirements: Python 3 for the website check (already on Mac and most Linux; on Windows install it from python.org, where the command is `python` or `py`). The phone test also needs Playwright once: `python3 -m pip install --user playwright` then `python3 -m playwright install chromium` (about 150 MB). If pip says the environment is "externally managed", create a virtual environment first (`python3 -m venv .venv`) and use `.venv/bin/python` (Windows: `.venv\Scripts\python`).

## Start here

Open your agent in a new folder and say:

> Help me get more customers for my business. My website is yourbusiness.com

That runs `local-marketing-context`, which asks 10 quick questions and saves `local-marketing-context.md`. Every other skill reads it.

Then, for example:

> Why am I not showing up on Google Maps?

> My Google Ads get clicks but nobody fills the form

## The skills

| Skill | What it does | Say something like |
|---|---|---|
| [local-marketing-context](skills/local-marketing-context) | Your business, services, area, customers and competitors, saved once | "Help me get more customers" |
| [google-business-profile](skills/google-business-profile) | Categories, services, description, photos and weekly updates to rank in Maps | "Optimize my Google listing" |
| [google-reviews](skills/google-reviews) | A policy-safe system and scripts to get more Google reviews | "How do I get more reviews?" |
| [review-replies](skills/review-replies) | Replies to good, bad and fake-looking reviews, privacy-safe for clinics | "Reply to this review" |
| [local-seo-audit](skills/local-seo-audit) | Website, Google profile and directory check with a ranked fix list | "Do a local SEO audit" |
| [landing-page-audit](skills/landing-page-audit) | Tests your page on 3 phone sizes for covered buttons and broken forms, then fixes the copy | "My ads get clicks but no leads" |
| [local-google-ads](skills/local-google-ads) | Campaigns, keywords, negatives, location settings, tracking and budget | "Set up Google Ads for my clinic" |
| [lead-follow-up](skills/lead-follow-up) | Response times, call scripts and text templates so enquiries turn into bookings | "We keep missing calls" |
| [local-competitor-analysis](skills/local-competitor-analysis) | You vs the top 3 in the map pack, and where you can win | "Why do they rank above me?" |
| [customer-reactivation](skills/customer-reactivation) | Win-back emails and texts for past customers, with consent rules | "Bring back old patients" |

## Use one skill by name

You don't have to remember names: ask in plain English and your agent picks the right skill. To call one directly:

| Where | How |
|---|---|
| Claude Code (installed with `npx skills` or by hand) | Type `/google-reviews`, or say "Use the google-reviews skill" |
| Claude Code (installed as a plugin) | Type `/local-business-marketing-skills:google-reviews` |
| Codex, Cursor, Gemini CLI and others | Say "Use the google-reviews skill" |

Example: *"Use the google-reviews skill. Help me get more Google reviews for my salon"*

**Want only one skill?** Install just that one:
```bash
npx skills add Arsh-Singh1/local-business-marketing-skills --skill google-reviews
```
Add `-g` to install it for every project on your computer, or `--list` to see all 10 skills first.

## The two checks

**`scripts/local.py page`** reads a page the way Google does and lists what's missing for local search and for conversions: the service and city in the title and heading, click-to-call, address, LocalBusiness schema, map, reviews, booking, form length, noindex, https, speed and tracking. It can compare your page with up to 4 competitors in one go. Python standard library only.

**`scripts/mobile_check.py`** opens your page at 3 phone sizes and fails it if a sticky bar or chat bubble covers a submit button, a sticky "Book now" button jumps visitors to the wrong form, the page is wider than the phone, or there's no call or book button on the first screen. It never fills or submits a form or taps a link that leaves the page, and it blocks form posts, webhooks and known ad and analytics trackers while it runs. Run it before ads go live and after every page change.

Both are single files. Read them before you run them.

## FAQ

**Does it log in to my Google account?** No. You paste what your profile or ads account shows, and it writes what to change. You make the changes.

**I'm a dentist / lawyer / plumber. Does it fit?** Yes. The skills ask for your business type and adapt. Health and legal businesses get extra privacy rules for reviews and messages.

**Will this guarantee rankings?** No one can. Local rankings depend on your category, reviews, distance to the searcher and competitors. The skills fix what you control.

**Is my data shared?** Your context file and plans are saved in your folder on your computer. Like anything you work on with an AI agent, what it reads is sent to the AI provider you use. The checks only contact the websites you give them.

## More from ApsteQ

- [lead-generation-skills](https://github.com/Arsh-Singh1/lead-generation-skills): find B2B leads from free data, cold email that gets replies, deliverability.
- [content-marketing-skills](https://github.com/Arsh-Singh1/content-marketing-skills): viral hooks, reel scripts, an AI reel generator, YouTube transcripts and more.
- [app-marketing-skills](https://github.com/Arsh-Singh1/app-marketing-skills): ASO audits, App Store keywords, screenshots and launch plans for app founders.
- [job-search-skills](https://github.com/Arsh-Singh1/job-search-skills): find and score jobs, tailor your resume, interview prep and salary negotiation.
- ⭐ Star this repo to hear about new packs.

Want it run for you every day? We built [HypeMyBrand](https://hypemybrand.com) at ApsteQ: a marketing team in an app that reads your website, plans, then makes the posts and reels.

## Contributing

Found a rule that changed, a wrong limit, or have a better script? Open an issue or a pull request. Keep skills free of paid tools and API keys.

## Disclaimer

Not affiliated with or endorsed by Google, Yelp, Meta or any review platform. All trademarks belong to their owners. General guidance only, not legal advice.

## License

MIT. Use it, change it, share it with a business owner who needs it.
