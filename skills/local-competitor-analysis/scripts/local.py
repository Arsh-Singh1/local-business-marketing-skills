#!/usr/bin/env python3
"""
local.py - check a local business website the way Google and a customer on a phone see it. No accounts, no API keys.

  python3 local.py page https://example-clinic.com [--city "Austin"] [--service "dentist"]
  python3 local.py page https://site-a.com https://site-b.com https://site-c.com --city "Austin" --service "dentist"

page   Reads one page (or up to 5, to compare with competitors) and reports what matters for local search and for
       turning visitors into calls and bookings: title, description, headings, city and service in the right places,
       phone and click-to-call, address, LocalBusiness schema, map, reviews on the page, booking, forms and how long
       they are, tracking tags, mobile setup, and anything blocking Google (noindex).

Output: JSON on screen. Nothing is saved. The only requests are to the pages you give it.
"""
import html
import ipaddress
import json
import re
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "local-business-marketing-skills/1.0 (+https://github.com/Arsh-Singh1/local-business-marketing-skills)"
MAX_BYTES = 5 * 1024 * 1024


class LocalError(Exception):
    pass


def out(obj):
    print(json.dumps(obj, indent=2, ensure_ascii=False))


def arg_value(args, flag, default):
    if flag in args:
        i = args.index(flag)
        if i + 1 >= len(args):
            raise LocalError(f"{flag} needs a value, e.g. {flag} \"Austin\"")
        val = args[i + 1]
        del args[i:i + 2]
        return val
    return default


def public_host(host):
    try:
        infos = socket.getaddrinfo(host, None)
    except (socket.gaierror, UnicodeError, ValueError):
        return False
    for info in infos:
        ip = ipaddress.ip_address(info[4][0].split("%")[0])
        if ip.version == 6 and ip.ipv4_mapped:
            ip = ip.ipv4_mapped
        if not ip.is_global or ip.is_multicast:
            return False
    return True


class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        p = urllib.parse.urlparse(newurl)
        if p.scheme not in ("http", "https") or not p.hostname or not public_host(p.hostname):
            raise urllib.error.HTTPError(newurl, code, "redirect to a non-public address blocked", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


OPENER = urllib.request.build_opener(SafeRedirect)


def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
    t = time.time()
    try:
        with OPENER.open(req, timeout=timeout) as r:
            ctype = r.headers.get("Content-Type", "")
            raw = r.read(MAX_BYTES)
            final, headers = r.geturl(), r.headers
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 429):
            return None, f"HTTP {e.code}: this site blocks automated checks. Open it yourself and check by eye", url, None, 0
        return None, f"HTTP {e.code}", url, None, 0
    except Exception as e:
        reason = str(getattr(e, "reason", "")) or type(e).__name__
        if "CERTIFICATE" in reason.upper():
            reason = "its security certificate is invalid or expired (visitors see a warning too)"
        return None, reason[:120], url, None, 0
    m = re.search(r"charset=([\w-]+)", ctype)
    enc = m.group(1) if m else None
    if not enc:
        mb = re.search(rb"""<meta[^>]{0,80}charset=["']?([\w-]+)""", raw[:4096], re.I)
        enc = mb.group(1).decode("ascii", "ignore") if mb else None
    try:
        body = raw.decode(enc or "utf-8")
    except (LookupError, UnicodeDecodeError):
        try:
            body = raw.decode("utf-8")
        except UnicodeDecodeError:
            body = raw.decode("cp1252", "replace")
    return body, None, final, headers, round(time.time() - t, 1)


def text(s, n=None):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s or ""))
    s = re.sub(r"\s+", " ", s).strip()
    return s[:n] if n else s


def norm_url(u):
    u = (u or "").strip()
    if not re.match(r"^https?://", u, re.I):
        u = "https://" + u
    p = urllib.parse.urlparse(u)
    if p.scheme not in ("http", "https") or not p.hostname or "." not in p.hostname:
        return None
    return u


def meta(body, name):
    for tag in re.findall(r"<meta\b[^>]*>", body, re.I):
        if re.search(r"""\bname\s*=\s*["']?""" + name + r"""\b""", tag, re.I):
            m = re.search(r"""\bcontent\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", tag, re.I)
            if m:
                return text(m.group(1) or m.group(2) or m.group(3) or "")
    return ""


def has(rx, s):
    return bool(re.search(rx, s, re.I))


TRACKING = {
    "google_analytics": r"\bG-[A-Z0-9]{6,}\b|google-analytics\.com/analytics\.js",
    "google_tag_manager": r"googletagmanager\.com/gtm\.js|\bGTM-[A-Z0-9]{4,}",
    "google_ads_tag": r"\bAW-\d{6,}",
    "meta_pixel": r"connect\.facebook\.net/[^\"']*/fbevents\.js|fbq\(\s*['\"]init",
    "tiktok_pixel": r"analytics\.tiktok\.com",
    "call_tracking": r"callrail|calltrackingmetrics|whatconverts|invoca|ringba",
    "heatmap_tool": r"static\.hotjar\.com|clarity\.ms",
}
BOOKING = r"calendly\.com|acuityscheduling|booksy|fresha|vagaro|opentable|resy\.com|zocdoc|setmore|squareup\.com/appointments|" \
          r"simplybook|mindbodyonline|nexhealth|localmed|jane\.app|janeapp|schedulista|book now|book online|book an appointment|request an appointment"
CHAT = r"intercom|crisp\.chat|tawk\.to|drift\.com|js\.hs-scripts\.com|livechatinc|tidio|podium|birdeye|wa\.me/|api\.whatsapp\.com"
REVIEWS = r"\breviews?\b|testimonials?|\b5[- ]stars?\b|five[- ]star|★|google rating|rated \d|" \
          r"(patients|clients|customers|guests) (say|love)|love our (patients|clients|customers)|happy (patients|clients|customers)"


def schema_types(body):
    types = []
    for block in re.findall(r"<script[^>]+application/ld\+json[^>]*>(.*?)</script>", body, re.I | re.S):
        try:
            data = json.loads(html.unescape(block.strip()))
        except (json.JSONDecodeError, ValueError):
            types.append("(broken JSON-LD)")
            continue
        stack = [data]
        while stack:
            d = stack.pop()
            if isinstance(d, list):
                stack.extend(d)
            elif isinstance(d, dict):
                t = d.get("@type")
                if t:
                    types.extend(t if isinstance(t, list) else [t])
                stack.extend(v for k, v in d.items() if k in ("@graph", "mainEntity", "itemListElement") or isinstance(v, (dict, list)))
    return sorted({str(t) for t in types})


LOCAL_TYPES = r"LocalBusiness|Dentist|Physician|MedicalClinic|MedicalBusiness|LegalService|Attorney|Restaurant|FoodEstablishment|" \
              r"HealthAndBeautyBusiness|BeautySalon|HairSalon|DaySpa|ExerciseGym|SportsActivityLocation|HomeAndConstructionBusiness|" \
              r"Plumber|Electrician|RoofingContractor|HVACBusiness|AutoRepair|AutomotiveBusiness|Store|ProfessionalService|" \
              r"AccountingService|FinancialService|RealEstateAgent|VeterinaryCare|ChildCare|EducationalOrganization|LodgingBusiness|Hotel|Optician|Pharmacy"


def check_page(url, city, service):
    u = norm_url(url)
    if not u:
        return {"url": url, "status": "not a website link"}
    if not public_host(urllib.parse.urlparse(u).hostname):
        return {"url": u, "status": "skipped (domain doesn't resolve or isn't public)"}
    body, err, final, headers, secs = fetch(u)
    https_failed = None
    if err and u.startswith("https://"):
        https_failed = err
        body, err, final, headers, secs = fetch("http://" + u[8:])
    if err:
        return {"url": u, "status": f"couldn't open ({err})"}
    hm = re.search(r"<head.*?</head>", body, re.I | re.S)
    head = hm.group(0) if hm else body
    title = text((re.search(r"<title[^>]*>(.*?)</title>", body, re.I | re.S) or [None, ""])[1])
    desc = meta(body, "description")
    h1 = [text(h, 120) for h in re.findall(r"<h1[^>]*>(.*?)</h1>", body, re.I | re.S)]
    h2 = [text(h, 80) for h in re.findall(r"<h2[^>]*>(.*?)</h2>", body, re.I | re.S)][:8]
    visible = text(re.sub(r"<(script|style|noscript)[^>]*>.*?</\1>", " ", body, flags=re.I | re.S))
    robots_meta = (meta(body, "robots") + " " + meta(body, "googlebot")).lower()
    x_robots = (headers.get("X-Robots-Tag", "") if headers else "").lower()
    tel = sorted({urllib.parse.unquote(t).strip() for t in re.findall(r"""href=["']?tel:([^"'\s>]+)""", body, re.I)})
    forms = re.findall(r"<form\b.*?</form>", body, re.I | re.S)
    form_fields = [len(re.findall(r"<(?:input|select|textarea)\b(?![^>]*type=[\"']?(?:hidden|submit|button)\b)", f, re.I)) for f in forms]
    imgs = re.findall(r"<img\b[^>]*>", body, re.I)
    no_alt = sum(1 for i in imgs if not re.search(r"""\balt=["'][^"']+""", i, re.I))
    types = schema_types(body)
    c, s = (city or "").lower(), (service or "").lower()
    in_ = lambda needle, hay: bool(needle) and needle in hay.lower()
    problems, good = [], []

    def flag(ok, good_msg, bad_msg):
        (good if ok else problems).append(good_msg if ok else bad_msg)

    flag(not ("noindex" in robots_meta or "noindex" in x_robots), "Google may index this page",
         "The page tells Google not to index it (noindex). It can't rank at all until that's removed.")
    flag(30 <= len(title) <= 65, f"Title length ok ({len(title)} characters)",
         f"Title is {len(title)} characters: aim for 30 to 65, service and city first" if title else "No page title")
    if city or service:
        want = " and ".join(x for x in (f"the service ({service})" if service else "", f"the city ({city})" if city else "") if x)
        flag((not s or in_(s, title)) and (not c or in_(c, title)), f"Title has {want}", f"Title should name {want}")
        flag(any(in_(c, h) or in_(s, h) for h in h1), "Main heading mentions the service or city",
             "The main heading (H1) doesn't mention the service or the city")
        if city:
            flag(in_(c, visible), "City named in the page text", "The city isn't named in the visible text")
    flag(bool(desc), f"Meta description present ({len(desc)} characters)", "No meta description: Google writes its own snippet")
    flag(len(h1) == 1, "One main heading (H1)", f"{len(h1)} H1 headings: use exactly one" if h1 else "No H1 heading")
    flag(bool(tel), f"Click-to-call link ({', '.join(tel[:2])})", "No click-to-call link: phone visitors can't tap to call")
    street_rx = (r"\b\d{1,5}[A-Za-z]?\s+(?:[A-Z0-9][\w'.-]*\s+){1,4}(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Drive|Dr|Lane|Ln|"
                 r"Way|Place|Pl|Court|Ct|Parkway|Pkwy|Highway|Hwy|Terrace|Close|Crescent|Square|Sq)\b\.?"
                 r"|\b[A-Z]{1,2}\d[A-Z\d]? ?\d[A-Z]{2}\b"  # UK postcode
                 r"|\b\w+(?:strasse|straße)\s+\d+|\b(?:Calle|Rue|Via)\s+[A-Z]")
    flag(bool(re.search(street_rx, visible)) or "PostalAddress" in body, "A street address appears on the page",
         "No street address found on the page")
    local_schema = [t for t in types if re.fullmatch(LOCAL_TYPES, t)]
    flag(bool(local_schema), f"LocalBusiness schema ({', '.join(local_schema)})",
         "No LocalBusiness (or Dentist, Plumber...) schema: add it with name, address, phone, hours")
    flag(has(r"google\.[a-z.]+/maps|maps\.google\.|maps\.app\.goo\.gl|goo\.gl/maps", body), "Map or directions link",
         "No Google Maps embed or directions link")
    flag(has(REVIEWS, visible), "Reviews or testimonials on the page", "No reviews or testimonials on the page")
    flag(has(BOOKING, body), "Online booking or a clear 'book' call to action", "No online booking or 'book' button found")
    if forms:
        longest = max(form_fields)
        flag(longest <= 6, f"{len(forms)} form(s), longest has {longest} fields",
             f"A form has {longest} fields: every extra field loses leads, keep it to 3 to 5")
    flag(has(r"""<meta[^>]+name=["']?viewport""", head), "Mobile viewport set",
         "No mobile viewport tag: the page may render tiny on phones")
    flag(final.startswith("https://"), "Uses https", "Not on https: browsers mark it 'not secure'")
    flag(len(body) < 1_500_000 and secs < 4, f"HTML {round(len(body) / 1024)} KB, answered in {secs}s",
         f"Heavy or slow page (HTML {round(len(body) / 1024)} KB, {secs}s). Test it on pagespeed.web.dev")
    if imgs:
        flag(no_alt <= len(imgs) // 4, f"Most images have alt text ({len(imgs) - no_alt}/{len(imgs)})",
             f"{no_alt} of {len(imgs)} images have no alt text")
    tracking = [k for k, rx in TRACKING.items() if has(rx, body)]
    flag(bool(tracking), f"Tracking: {', '.join(tracking)}", "No analytics or ads tracking found: you can't tell which visits become calls")
    if https_failed:
        problems.append(f"The https version didn't open ({https_failed}), so the http version was checked")
    return {
        "url": final, "status": "ok", "score": f"{len(good)}/{len(good) + len(problems)}",
        "problems": problems, "good": good,
        "title": title, "description": desc[:200], "h1": h1[:3], "h2": h2,
        "phones": tel[:3], "schema_types": types[:10], "chat_or_whatsapp": has(CHAT, body), "tracking": tracking,
        "note": "Raw HTML only: content added later by JavaScript may be missed. For the phone experience, run mobile_check.py.",
    }


def main():
    args = []
    for a in sys.argv[1:]:
        if a.startswith("--") and "=" in a:
            args += a.split("=", 1)
        else:
            args.append(a)
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, rest = args[0], args[1:]
    if cmd != "page":
        raise LocalError(f"Unknown command '{cmd}'. Run: python3 local.py --help")
    city = arg_value(rest, "--city", "")
    service = arg_value(rest, "--service", "")
    if not rest:
        raise LocalError("Give a website link: page https://example.com")
    if len(rest) > 5:
        raise LocalError("Give at most 5 links at a time (yours plus up to 4 competitors).")
    results = []
    for i, u in enumerate(rest):
        if i:
            time.sleep(1)
        results.append(check_page(u, city, service))
    out(results[0] if len(results) == 1 else results)


if __name__ == "__main__":
    try:
        main()
    except LocalError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False))
        sys.exit(1)
    except KeyboardInterrupt:
        sys.exit(130)
