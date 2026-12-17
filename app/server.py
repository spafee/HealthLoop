"""Local-only HTTP demo with synthetic health values."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
from app.domain import compare, InvalidObservation
from app.fixtures import OBSERVATIONS, TASKS, REFERRALS

STATIC = Path(__file__).resolve().parent / "static"
class Handler(BaseHTTPRequestHandler):
    def send_data(self, status, body, content_type="application/json; charset=utf-8"):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(body)
    def send_json(self, status, obj):
        self.send_data(status, json.dumps(obj).encode("utf-8"))
    def do_GET(self):
        path = urlparse(self.path).path
        routes = {
            "/api/health": {"ok": True, "synthetic": True},
            "/api/demo/observations": {"synthetic": True, "data": OBSERVATIONS},
            "/api/demo/tasks": {"synthetic": True, "data": TASKS},
            "/api/demo/referrals": {"synthetic": True, "data": REFERRALS},
        }
        if path in routes:
            return self.send_json(200, routes[path])
        static = {"/": ("index.html", "text/html; charset=utf-8"), "/app.js": ("app.js", "text/javascript; charset=utf-8"), "/style.css": ("style.css", "text/css; charset=utf-8")}
        if path not in static:
            return self.send_json(404, {"error": "not_found"})
        name, mime = static[path]
        return self.send_data(200, (STATIC / name).read_bytes(), mime)
    def do_POST(self):
        if urlparse(self.path).path != "/api/demo/compare":
            return self.send_json(404, {"error": "not_found"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 2048:
                raise ValueError("invalid request size")
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict) or set(data) != {"code"} or not isinstance(data["code"], str):
                raise ValueError("expected {code: string}")
            points = compare(OBSERVATIONS, data["code"])
        except (ValueError, InvalidObservation) as exc:
            return self.send_json(400, {"error": str(exc)})
        return self.send_json(200, {"synthetic": True, "points": points})
    def log_message(self, fmt, *args):
        pass

def main():
    server = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    print("Synthetic HealthLoop demo: http://127.0.0.1:8765")
    server.serve_forever()
if __name__ == "__main__":
    main()
