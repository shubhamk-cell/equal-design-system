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
# The data bundle installed equal-ds plugins download once a day (ds-data/latest.json + a zip). Built from this
# checkout by the plugin's make_bundle.py; skipped if the plugin isn't next to this repository.
PLUGIN="${EQUAL_DS_PLUGIN:-../equal-ds-plugin}"
if [ -f "$PLUGIN/skills/equal-ds/scripts/make_bundle.py" ]; then
  python3 "$PLUGIN/skills/equal-ds/scripts/make_bundle.py" --repo . --out _site/ds-data
else
  echo "note: $PLUGIN not found; deploying without the plugin data bundle" >&2
fi
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
cp -R _site "$STAGE/equal-design-system"
cd "$STAGE/equal-design-system"
npx --yes vercel@69.0.0 link --yes --project equal-design-system
npx --yes vercel@69.0.0 deploy --prod --yes
