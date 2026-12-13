#!/usr/bin/env bash
# Pokemon Family Emerald - release push. Paste into your WSL (Fedora) terminal.
# Before you start: download emerald-setup-scripts.zip from the project into your Windows Downloads folder.
# It rebuilds everything on a fresh branch called full-build (master is not touched), saves a copy of the
# scripts kit in the repo (family-emerald-kit/), commits, tags the commit with the version in
# emerald-setup/VERSION (e.g. v1.0), and pushes the branch and the tag.
set -euo pipefail
ZIP=$(ls -t /mnt/c/Users/*/Downloads/emerald-setup-scripts*.zip | head -1)   # newest copy in Downloads
cd ~/decomps/pokeemerald-expansion
rm -rf ~/emerald-setup && unzip -q "$ZIP" -d ~
VER=$(tr -d '[:space:]' < ~/emerald-setup/VERSION)
TAG="v$VER"
ROM="pokemon-family-emerald-$TAG.gba"
# A version tag is never moved: if this version is already on GitHub, stop before changing anything.
if git ls-remote --exit-code --tags origin "refs/tags/$TAG" >/dev/null 2>&1; then
  echo "$TAG is already on GitHub. Bump emerald-setup/VERSION (e.g. 1.0.1) for a new release."; exit 1
fi
git stash -u || true                       # parks any stray edits safely (git stash pop brings them back)
git checkout master && git pull
git checkout -B full-build                 # fresh branch from clean master
bash ~/emerald-setup/run-all.sh            # applies every change in order (release-1.0.py last)
make release -j$(nproc)                    # builds pokeemerald-release.gba (no debug screens)
rm -rf family-emerald-kit && cp -r ~/emerald-setup family-emerald-kit   # the scripts that made this build
git add -A
git commit -q -m "Pokemon Family Emerald $TAG" -m "Built by family-emerald-kit/run-all.sh. See family-emerald-kit/CHANGELOG.md."
git tag -f -a "$TAG" -m "Pokemon Family Emerald $TAG"
git push -u origin full-build --force-with-lease
git push origin "$TAG"
cp pokeemerald-release.gba "$(dirname "$ZIP")/$ROM"
echo "Done. Tagged $TAG on GitHub. The ROM is in your Downloads folder as $ROM"
