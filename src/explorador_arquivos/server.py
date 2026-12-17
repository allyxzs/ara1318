import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from .core import explore, DEMO
from .web import PAGE

PORTA = 13180

def _lang(qs):
    v = parse_qs(qs).get("lang", ["en"])[0]
    return v if v in ("pt", "es") else "en"

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _json(self, code, body):
        data = json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/":
            data = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        elif u.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1318", "porta": PORTA})
        elif u.path == "/api/demo":
            self._json(200, explore(DEMO, _lang(u.query)))
        else:
            self._json(404, {"ok": False, "error": "not found"})

    def do_POST(self):
        u = urlparse(self.path)
        if u.path != "/api/explore":
            return self._json(404, {"ok": False, "error": "not found"})
        try:
            n = int(self.headers.get("Content-Length", 0))
            if n > 1_000_000:
                raise ValueError("body too large")
            body = json.loads(self.rfile.read(n) or b"null")
            self._json(200, explore(body, _lang(u.query)))
        except Exception as e:
            self._json(400, {"ok": False, "error": str(e)})

def serve(porta=PORTA):
    srv = ThreadingHTTPServer(("127.0.0.1", porta), Handler)
    print(f"ARA 1318 · Personal Archive Explorer at http://127.0.0.1:{porta} (local only)")
    srv.serve_forever()
