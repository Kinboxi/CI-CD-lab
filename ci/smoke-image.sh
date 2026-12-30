#!/usr/bin/env bash
set -euo pipefail
image=${1:?pass an image tag or digest}
cid=$(docker run -d -p 127.0.0.1::8000 "$image")
trap 'docker rm -f "$cid" >/dev/null' EXIT
address=$(docker port "$cid" 8000/tcp)
for attempt in $(seq 1 30); do
  if curl -fsS --max-time 2 "http://$address/healthz" > /tmp/course-smoke-"$cid".json; then
    python3 - /tmp/course-smoke-"$cid".json <<'PY'
import json
import sys
with open(sys.argv[1]) as stream:
    assert json.load(stream)["status"] == "ok"
PY
    exit 0
  fi
  sleep 1
done
docker logs "$cid"
exit 1
