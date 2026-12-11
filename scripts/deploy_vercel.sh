#!/bin/sh
# Build the website and publish it to Vercel as a public site. Only the built _site folder is uploaded.
# Needs a Vercel sign-in on this machine (npx vercel login). Run from anywhere: sh scripts/deploy_vercel.sh
#
# The upload is made from a copy outside this git repository: Vercel reads the commit author from a repository it
# finds and refuses the deployment when that author is not a member of the Vercel account.
set -e
cd "$(dirname "$0")/.."
python3 scripts/check_sync.py
python3 scripts/build_site.py
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
cp -R _site "$STAGE/equal-design-system"
cd "$STAGE/equal-design-system"
npx --yes vercel@69.0.0 link --yes --project equal-design-system
npx --yes vercel@69.0.0 deploy --prod --yes
