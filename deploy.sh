#!/bin/bash

if [ -z "$1" ] ; then
  echo "No argument supplied. Allowed: local, dev, prod"
  exit 1
fi

echo Deleting build/...
rm -rf build

echo Building...

# Used to use --release here, but now debug builds are fast and there's not much point.
cargo run -- --skip-serve --$1

echo deploying to www@main:/srv/www/ppsspp.org/$1

# -c (checksum): build/ is recreated every time, so compare content rather
# than mtimes. Then the files listed (directories are filtered out: their
# mtimes always change) are the ones that really changed, and
# only those get purged from Cloudflare's cache.
CHANGED=$(mktemp)
rsync -ach build www@main:/srv/www/ppsspp.org/$1 --delete-after --out-format='%n' | grep --line-buffered -v '/$' | tee "$CHANGED"

# Only www goes through Cloudflare's cache (dev is not cached).
# The token and zone id live outside the repo, see AGENTS.md.
CF_CONFIG=~/.config/ppsspp-site/cloudflare.env
if [ "$1" == "prod" ] ; then
  if [ -f "$CF_CONFIG" ] ; then
    (set -a; . "$CF_CONFIG"; python3 util/cf_purge.py www.ppsspp.org < "$CHANGED")
  else
    echo "No $CF_CONFIG, skipping Cloudflare purge"
  fi
fi
rm -f "$CHANGED"
