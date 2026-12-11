#!/bin/sh
# Build the website and publish it to Vercel as a public site. Only the built _site folder is uploaded.
# Needs a Vercel sign-in on this machine (npx vercel login). Run from anywhere: sh scripts/deploy_vercel.sh
set -e
cd "$(dirname "$0")/.."
python3 scripts/check_sync.py
python3 scripts/build_site.py
cd _site
npx --yes vercel@69.0.0 link --yes --project equal-design-system
npx --yes vercel@69.0.0 deploy --prod --yes
