#!/usr/bin/env bash
set -euo pipefail

tag=${1:?pass the published registry/repository:tag}
repository=${tag%:*}
refs=$(docker image inspect "$tag" --format '{{range .RepoDigests}}{{println .}}{{end}}')
ref=$(awk -v prefix="$repository@" 'index($0, prefix) == 1' <<< "$refs")
if [[ ! $ref =~ @sha256:[a-f0-9]{64}$ || $ref == *$'\n'* ]]; then
  printf 'Expected one published digest for %s\n' "$repository" >&2
  exit 1
fi
printf '%s\n' "$ref"
