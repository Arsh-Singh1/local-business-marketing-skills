#!/usr/bin/env python3
"""
mobile_check.py - test a landing page on three phone screen sizes the way a visitor's thumb uses it.

  python3 mobile_check.py https://example.com/book [more links...]

Needs Playwright once:  pip install playwright   then   python3 -m playwright install chromium

For every page, at 360x640, 393x727 and 412x915, it checks:
  1. Every form's submit button can be tapped: nothing fixed or sticky (a "Call now" bar, a chat bubble, a cookie
     banner) sits on top of it, when the page loads and when the button is scrolled to the bottom of the screen.
  2. A sticky button at the bottom, tapped near the top form, keeps the visitor on that form and doesn't jump them
     to a different form further down.
  3. The page doesn't scroll sideways (content wider than the phone).
  4. A call, book or contact button is visible on the first screen.
  Also listed as warnings (not failures): JavaScript errors on load.

It never fills or submits a form and never taps a link that leaves the page. While it runs it blocks form posts,
webhooks, background data calls to other sites (fetch, beacons, websockets), known ad and analytics trackers, and any
request to your own network, so test visits shouldn't create leads or count as conversions. Still, check your ads
and analytics for a stray visit after testing a live page.
Prints PASS or FAIL per page with the reasons, and a JSON summary at the end. Exit code 1 if any page fails.
"""
import ipaddress
import json
import re
import socket
import sys
import urllib.parse

SIZES = [(360, 640), (393, 727), (412, 915)]
BLOCK = re.compile(r"google-analytics\.com|analytics\.google\.com|googleadservices\.com|doubleclick\.net|/pagead/|"
                   r"facebook\.com/tr|connect\.facebook\.net|clarity\.ms|hotjar\.com|analytics\.tiktok\.com|snap\.licdn\.com|"
                   r"bat\.bing\.com|hooks\.zapier\.com|hook\.[a-z0-9.]*make\.com|/webhook", re.I)
CTA = re.compile(r"\b(call|book|appointment|schedule|quote|contact|enquire|inquire|get started|reserve|order|request)\b", re.I)

CHECK_JS = r"""
async (screenW) => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const label = el => ((el.innerText || el.value || el.getAttribute('aria-label') || el.className || el.tagName) + '').trim().replace(/\s+/g, ' ').slice(0, 40);
  const words = el => ((el.innerText || el.value || el.getAttribute('aria-label') || '') + '').trim().replace(/\s+/g, ' ').slice(0, 40);
  const shown = el => { const cs = getComputedStyle(el); const r = el.getBoundingClientRect();
    return cs.display !== 'none' && cs.visibility !== 'hidden' && +cs.opacity > 0.05 && r.width > 0 && r.height > 0; };
  const out = { forms: 0, covered: [], fixedCtas: 0, overflowPx: 0, firstScreenCta: [] };
  const forms = [...document.querySelectorAll('form')].filter(shown);
  out.forms = forms.length;
  for (const f of forms) {
    const btn = f.querySelector('button[type=submit], input[type=submit], button:not([type]), input[type=image]');
    if (!btn || !shown(btn)) continue;
    for (const pos of ['load', 'bottom of screen']) {
      if (pos === 'load') window.scrollTo(0, 0); else btn.scrollIntoView({ block: 'end' });
      await sleep(450);
      const r = btn.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) continue;
      for (const y of [r.top + r.height / 2, r.bottom - 3]) {
        if (y < 0 || y >= innerHeight) continue;
        const el = document.elementFromPoint(r.left + r.width / 2, y);
        if (el && el !== btn && !btn.contains(el) && !(el.closest && el.closest('form') === f)) {
          out.covered.push(`the "${label(btn)}" button (form ${forms.indexOf(f) + 1}, ${pos}) is covered by "${label(el)}"`); break;
        }
      }
    }
  }
  window.scrollTo(0, 0); await sleep(300);
  out.fixedCtas = [...document.querySelectorAll('body *')].filter(el => {
    const cs = getComputedStyle(el);
    return (cs.position === 'fixed' || cs.position === 'sticky') && shown(el) && el.offsetHeight > 20 &&
           el.getBoundingClientRect().top > innerHeight / 2 && el.querySelector('a, button');
  }).length;
  out.overflowPx = Math.max(0, document.documentElement.scrollWidth - screenW);
  out.firstScreenCta = [...document.querySelectorAll('a, button, input[type=submit]')].filter(el => {
    const r = el.getBoundingClientRect(); return shown(el) && r.top >= 0 && r.bottom <= innerHeight && r.width >= 30 && r.height >= 24;
  }).map(words).filter(t => CTA_RX.test(t)).slice(0, 5);
  const tel = [...document.querySelectorAll('a[href^="tel:"]')].filter(el => { const r = el.getBoundingClientRect(); return shown(el) && r.top >= 0 && r.bottom <= innerHeight; });
  if (tel.length) out.firstScreenCta.push('tap-to-call link');
  return out;
}
"""


_HOSTS = {}


def public_host(host):
    if host not in _HOSTS:
        ok = True
        try:
            for info in socket.getaddrinfo(host, None):
                ip = ipaddress.ip_address(info[4][0].split("%")[0])
                if ip.version == 6 and ip.ipv4_mapped:
                    ip = ip.ipv4_mapped
                if not ip.is_global or ip.is_multicast:
                    ok = False
        except (socket.gaierror, UnicodeError, ValueError):
            ok = False
        _HOSTS[host] = ok
    return _HOSTS[host]


def public(url):
    p = urllib.parse.urlparse(url)
    return p.scheme in ("http", "https") and bool(p.hostname) and public_host(p.hostname)


def site_of(host):
    parts = (host or "").split(".")
    return ".".join(parts[-3:] if len(parts) > 2 and len(parts[-2]) <= 3 and len(parts[-1]) == 2 else parts[-2:])


def check(browser, url):
    problems, notes, warnings = [], [], []
    for w, h in SIZES:
        ctx = browser.new_context(viewport={"width": w, "height": h}, is_mobile=True, has_touch=True, device_scale_factor=2,
                                  service_workers="block",
                                  user_agent="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) "
                                             "Chrome/124.0 Mobile Safari/537.36 mobile-check")
        page = ctx.new_page()
        page.set_default_timeout(45000)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)[:100]))

        home = site_of(urllib.parse.urlparse(url).hostname)

        def route(r):
            q = r.request
            u = urllib.parse.urlparse(q.url)
            if u.scheme in ("data", "blob", "file"):
                return r.continue_()
            third_party = site_of(u.hostname) != home
            if (q.method not in ("GET", "HEAD") or BLOCK.search(q.url) or q.resource_type in ("ping", "websocket", "eventsource")
                    or (third_party and q.resource_type in ("fetch", "xhr"))
                    or (third_party and q.resource_type == "image" and TRACK_IMG.search(q.url))
                    or (q.resource_type == "document" and q.frame == page.main_frame and q.is_navigation_request()
                        and visited[0] and urllib.parse.urldefrag(q.url)[0] != urllib.parse.urldefrag(url)[0])
                    or (u.scheme in ("http", "https") and not public_host(u.hostname))):
                return r.abort()
            return r.continue_()

        visited = [False]
        ctx.route("**/*", route)
        if hasattr(ctx, "route_web_socket"):  # websockets skip normal routing: close them all during the test
            ctx.route_web_socket("**/*", lambda ws: ws.close())
        try:
            page.goto(url, wait_until="load")
            visited[0] = True  # from now on, block navigations away from the page
            try:
                page.wait_for_load_state("networkidle", timeout=8000)
            except Exception:
                pass  # pages with video or polling never go idle; check them anyway
        except Exception as e:
            problems.append(f"{w}x{h}: the page didn't load ({str(e).splitlines()[0][:90]})")
            ctx.close()
            continue
        page.wait_for_timeout(800)
        res = page.evaluate(CHECK_JS.replace("CTA_RX", CTA_JS), w)
        if errors:
            warnings.append(f"JavaScript errors (may come from the trackers this test blocks; check the page by hand): {' | '.join(errors[:2])}")
        problems += [f"{w}x{h}: {c}" for c in res["covered"]]
        if res["overflowPx"] > 4:
            problems.append(f"{w}x{h}: the page is {res['overflowPx']}px wider than the screen, so phones zoom it out or it scrolls sideways (text looks tiny)")
        if not res["firstScreenCta"]:
            problems.append(f"{w}x{h}: no call, book or contact button on the first screen")
        if res["forms"] > 1 and res["fixedCtas"]:
            page.evaluate("window.scrollTo(0, 0)")
            page.wait_for_timeout(300)
            first = page.evaluate("(() => { const f = [...document.querySelectorAll('form')][0]; if (!f) return false; "
                                  "const r = f.getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0; })()")
            target = page.evaluate(f"""(() => {{ const el = document.elementFromPoint({w / 2}, {h - 25});
                if (!el) return 'none'; const a = el.closest('a'); if (el.closest('form') || el.closest('[type=submit]')) return 'form';
                if (a) {{ const href = a.getAttribute('href') || ''; return href.startsWith('#') ? 'anchor' : 'leaves'; }}
                return 'button'; }})()""")
            if first and target in ("anchor", "button"):
                before = page.url
                page.touchscreen.tap(w / 2, h - 25)
                page.wait_for_timeout(2500)
                if urllib.parse.urldefrag(page.url)[0] != urllib.parse.urldefrag(before)[0]:
                    problems.append(f"{w}x{h}: the sticky bottom button takes visitors to another page while a form is on screen")
                on = page.evaluate("[...document.querySelectorAll('form')].map((f, i) => { const r = f.getBoundingClientRect(); "
                                   "return r.top < innerHeight && r.bottom > 0 ? i : -1; }).filter(i => i >= 0)")
                if on and 0 not in on:
                    problems.append(f"{w}x{h}: the sticky bottom button, tapped while the first form is on screen, jumps to form "
                                    f"{on[0] + 1} of {res['forms']} instead of staying on the first one")
        notes.append({"size": f"{w}x{h}", "forms": res["forms"], "sticky_bottom_buttons": res["fixedCtas"],
                      "first_screen_actions": res["firstScreenCta"]})
        ctx.close()
    return {"url": url, "result": "PASS" if not problems else "FAIL", "problems": list(dict.fromkeys(problems)),
            "warnings": list(dict.fromkeys(warnings)), "seen": notes}


TRACK_IMG = re.compile(r"pixel|/tr\b|/collect|conversion|/track|beacon|/event|/p\.gif|/i\.gif|/1x1", re.I)
CTA_JS = "/" + CTA.pattern.replace("/", "\\/") + "/i"


def main():
    urls = [u for u in sys.argv[1:] if not u.startswith("-")]
    if not urls or "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        return 0
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(json.dumps({"error": "Playwright isn't installed. Run: python3 -m pip install --user playwright   then   python3 -m playwright install chromium (about 150 MB). If pip refuses (externally managed), make a virtual environment first: python3 -m venv .venv, then use .venv/bin/python"}))
        return 2
    results = []
    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch()
        except Exception:
            print(json.dumps({"error": "Chromium isn't installed for Playwright. Run: python3 -m playwright install chromium"}))
            return 2
        if len(urls) > 10:
            print(f"Checking the first 10 of {len(urls)} links.", file=sys.stderr)
        for u in urls[:10]:
            if not re.match(r"^https?://", u, re.I):
                u = "https://" + u
            if not public(u):
                results.append({"url": u, "result": "SKIPPED", "problems": ["not a public website link"]})
                continue
            try:
                r = check(browser, u)
            except Exception as e:
                r = {"url": u, "result": "ERROR", "problems": [f"the check crashed: {str(e).splitlines()[0][:120]}"]}
            results.append(r)
            print(f"{r['result']}  {u}", file=sys.stderr)
            for p in r["problems"]:
                print(f"   - {p}", file=sys.stderr)
        browser.close()
    print(json.dumps(results, indent=2, ensure_ascii=False))
    return 1 if any(r["result"] == "FAIL" for r in results) else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
