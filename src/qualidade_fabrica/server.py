import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, demo, DEMO_INPUT
from .web import PAGINA
PORTA = 12300

def make_server(porta=PORTA):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def _send(self, code, ctype, body):
            b = body.encode("utf-8"); self.send_response(code)
            self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(b))); self.end_headers()
            self.wfile.write(b)
        def do_GET(self):
            if self.path == "/": self._send(200, "text/html; charset=utf-8", PAGINA)
            elif self.path == "/api/health": self._send(200, "application/json", json.dumps({"ok": True, "agente": "ara1230", "porta": porta}))
            elif self.path == "/api/demo": self._send(200, "application/json", json.dumps({"input": DEMO_INPUT, "result": demo()}))
            else: self._send(404, "application/json", json.dumps({"error": "not found"}))
        def do_POST(self):
            if self.path != "/api/analyze": return self._send(404, "application/json", json.dumps({"error": "not found"}))
            try:
                n = int(self.headers.get("Content-Length", 0))
                if n > 1_000_000: raise ValueError("payload too large")
                data = json.loads(self.rfile.read(n) or b"{}")
                self._send(200, "application/json", json.dumps(analyze(data)))
            except Exception as e:
                self._send(400, "application/json", json.dumps({"error": str(e)}))
    return ThreadingHTTPServer(("127.0.0.1", porta), H)

def serve(porta=PORTA):
    print(f"ARA 1230 at http://127.0.0.1:{porta}")
    make_server(porta).serve_forever()
