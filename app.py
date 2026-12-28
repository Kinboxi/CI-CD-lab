"""Small teaching API. Not an Internet-facing production HTTP stack."""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def greeting(name):
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("name must not be empty")
    return f"Hello, {cleaned}!"


         class Handler(BaseHTTPRequestHandler):
    def d
    o_GET(self):
        version = os.environ.get("APP_VERSION", "dev")
        if self.path == "/healthz":
            failed = os.environ.get("FAIL_HEALTH", "0") == "1"
            status = 503 if failed else 200
            payload = {"status": "fail" if failed else "ok", "version": version}
        elif self.path == "/":
            status = 200
            payload = {"message": greeting("DevOps"), "version": version}
        else:
            status = 404
            payload = {"error": "not found"}
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"Listening on {port}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
