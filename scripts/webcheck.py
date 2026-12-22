#!/usr/bin/env python3
"""Fetch each link and say what happened.

  ok          answered normally
  moved       answered, but from another host than the one asked for
  blocked     refused a scripted request, which says nothing about the page
  down        the server answered with a fault of its own, so it is broken now
              and may be back tomorrow
  dead        answered that the page does not exist
  unreachable no answer at all

Only dead and unreachable count as failures. The others are kept and labelled.
"""

import concurrent.futures
import ssl
import urllib.error
import urllib.parse
import urllib.request

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/124.0 Safari/537.36")
TIMEOUT = 20

CTX = ssl.create_default_context()


def host(url):
    return urllib.parse.urlparse(url).netloc.lower().removeprefix("www.")


def check(url):
    """Fetch a URL and report what actually happened."""
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    })
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT, context=CTX) as r:
            final = r.geturl()
            state = "moved" if host(final) != host(url) else "ok"
            return {"state": state, "status": r.status, "final": final}
    except urllib.error.HTTPError as e:
        # A bot filter refusing a script says nothing about the resource.
        if e.code in (401, 403, 405, 406, 429):
            return {"state": "blocked", "status": e.code, "final": url}
        # A server fault means broken today, not gone. Keep it and say so.
        if e.code >= 500:
            return {"state": "down", "status": e.code, "final": url}
        return {"state": "dead", "status": e.code, "final": url}
    except Exception as e:
        return {"state": "unreachable", "status": 0, "final": url,
                "error": type(e).__name__}


def check_all(urls, workers=8):
    out = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(check, u): u for u in urls}
        for f in concurrent.futures.as_completed(futures):
            out[futures[f]] = f.result()
    return out


if __name__ == "__main__":
    import json
    import sys
    print(json.dumps(check_all(sys.argv[1:]), indent=2))
