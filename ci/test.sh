#!/bin/bash
# Wypycha galaz test, czeka na wynik i pobiera zrzuty do podanego folderu
git push -q origin HEAD:test || exit 1
sleep 15; id="$(gh run list --workflow test.yml --limit 1 --json databaseId --jq '.[0].databaseId')"
gh run watch "$id" --exit-status >/dev/null 2>&1; echo "run $id exit $?"
git fetch -qf origin shots:refs/remotes/origin/shots && rm -rf "${1:?}" && mkdir -p "$1" && git archive origin/shots | tar x -C "$1"
