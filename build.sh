#!/bin/sh
# Builds dist/first-agent.zip. Top folder inside the zip: first-agent/
set -e
cd "$(dirname "$0")"
rm -rf dist && mkdir -p dist/stage
mkdir dist/stage/first-agent
tar --exclude=.git --exclude=proof --exclude=dist --exclude=build.sh --exclude=web --exclude=review --exclude=.DS_Store --exclude=__pycache__ -cf - . | tar -xf - -C dist/stage/first-agent
(cd dist/stage && zip -qr ../first-agent.zip first-agent)
rm -rf dist/stage
unzip -l dist/first-agent.zip | tail -1
