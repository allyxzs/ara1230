import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from qualidade_fabrica.core import analyze, analyze_process, demo, grafico_svg
from qualidade_fabrica.web import I18N, PAGINA
from qualidade_fabrica.server import make_server

class Core(unittest.TestCase):
    def test_ppm_and_fpy(self):
        r = analyze_process({"name":"x","inspected":10000,"defects":25,"reworked":10,"overdueActions":0,"targetPpm":3000})
        self.assertEqual(r["ppm"], 2500.0); self.assertEqual(r["firstPassYieldPct"], 99.75); self.assertEqual(r["status"], "green")
    def test_red_status_and_actions(self):
        r = analyze_process({"name":"x","inspected":1000,"defects":50,"reworked":40,"overdueActions":2,"targetPpm":3000})
        self.assertEqual(r["status"], "red"); self.assertTrue(r["actions"])
    def test_invalid_rejected(self):
        with self.assertRaises(ValueError): analyze_process({"inspected":10,"defects":11,"reworked":0,"overdueActions":0,"targetPpm":1})
    def test_demo_summary(self):
        d = demo(); self.assertEqual(len(d["processes"]), 4); self.assertEqual(d["metrics"][3], 3)
        self.assertIn(d["summary"]["worstProcess"], [p["name"] for p in d["processes"]])
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg()); self.assertIn("<svg", grafico_svg())

class I18n(unittest.TestCase):
    def test_key_parity(self):
        self.assertEqual(sorted(I18N["pt"]), sorted(I18N["en"])); self.assertEqual(sorted(I18N["es"]), sorted(I18N["en"]))
    def test_selector_localstorage_default_en(self):
        for s in ('data-lang="pt"', 'data-lang="es"', "localStorage.getItem", '||"en"', "document.documentElement.lang"):
            self.assertIn(s, PAGINA)
    def test_readmes(self):
        root = os.path.join(os.path.dirname(__file__), "..")
        en = open(os.path.join(root, "README.md"), encoding="utf-8").read()
        self.assertIn("README.pt-BR.md", en); self.assertIn("README.es.md", en)
        for f in ("README.pt-BR.md", "README.es.md"):
            self.assertGreater(len(open(os.path.join(root, f), encoding="utf-8").read()), 800)

class Server(unittest.TestCase):
    def test_endpoints(self):
        srv = make_server(0); port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True); t.start()
        try:
            h = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health"))
            self.assertTrue(h["ok"]); self.assertEqual(h["agente"], "ara1230")
            d = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo"))
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/analyze", data=json.dumps(d["input"]).encode(), headers={"Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(req)); self.assertEqual(len(r["metrics"]), 4)
            page = urllib.request.urlopen(f"http://127.0.0.1:{port}/").read().decode()
            self.assertIn("Gestor de Qualidade de Fábrica", page)
        finally: srv.shutdown()

if __name__ == "__main__": unittest.main()
