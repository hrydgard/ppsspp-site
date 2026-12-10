#!/usr/bin/env python3
"""Purge changed files from Cloudflare's cache.

Reads the paths rsync printed (relative to build/, one per line) on stdin
and purges the corresponding https://<host>/... URLs. foo/index.html is
purged as foo/ (the canonical URL visitors and Cloudflare actually use).

Needs CF_API_TOKEN (permission Zone > Cache Purge > Purge) and CF_ZONE_ID
in the environment.

Usage: rsync ... --out-format=%n | python3 util/cf_purge.py www.ppsspp.org
"""

import json
import os
import sys
import urllib.request

BATCH = 30  # max URLs per purge request on the Free plan


def to_url(host, path):
    path = path.strip()
    if path.startswith("deleting "):
        path = path[len("deleting "):]
    if path.startswith("build/"):
        path = path[len("build/"):]
    if not path or path.endswith("/") or path == "build":
        return None  # directories
    if path == "index.html":
        return f"https://{host}/"
    if path.endswith("/index.html"):
        return f"https://{host}/{path[:-len('index.html')]}"
    return f"https://{host}/{path}"


def main():
    host = sys.argv[1]
    token = os.environ.get("CF_API_TOKEN")
    zone = os.environ.get("CF_ZONE_ID")
    if not token or not zone:
        sys.exit("CF_API_TOKEN / CF_ZONE_ID not set, not purging")

    urls = sorted({u for line in sys.stdin if (u := to_url(host, line))})
    if not urls:
        print("Cloudflare: nothing changed, nothing to purge")
        return

    failed = False
    for i in range(0, len(urls), BATCH):
        batch = urls[i:i + BATCH]
        req = urllib.request.Request(
            f"https://api.cloudflare.com/client/v4/zones/{zone}/purge_cache",
            data=json.dumps({"files": batch}).encode(),
            headers={"Authorization": f"Bearer {token}",
                     "Content-Type": "application/json"},
            method="POST")
        try:
            with urllib.request.urlopen(req) as r:
                result = json.load(r)
        except urllib.error.HTTPError as e:
            result = json.load(e)
        if not result.get("success"):
            print(f"Cloudflare purge failed: {result.get('errors')}", file=sys.stderr)
            failed = True
            break

    if failed:
        sys.exit(1)
    print(f"Cloudflare: purged {len(urls)} URLs")
    if len(urls) <= 10:
        for u in urls:
            print("  " + u)


if __name__ == "__main__":
    main()
