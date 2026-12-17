import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from explorador_arquivos.core import explore, validate, DEMO
from explorador_arquivos.grafico import grafico_svg
from explorador_arquivos.web import PAGE
from explorador_arquivos.server import Handler
from http.server import ThreadingHTTPServer

ROOT = os.path.join(os.path.dirname(__file__), "..")

class Core(unittest.TestCase):
    def test_demo_deterministic(self):
        self.assertEqual(explore(DEMO), explore(DEMO))
        r = explore(DEMO)
        self.assertEqual(r["total"], 8)
        self.assertEqual(r["alerts"], 1)
        self.assertGreater(r["links"], 5)
    def test_hub_and_orphan(self):
        r = explore(DEMO)
        self.assertGreaterEqual(r["items"][0]["degree"], 4)
        self.assertEqual(r["items"][-1]["degree"], 0)
        self.assertIn("brass key", r["items"][-1]["title"])
    def test_shared_attribute_links(self):
        r = explore([{"title": "A", "people": ["Rosa"]},
                     {"title": "B", "people": ["Rosa"]},
                     {"title": "C", "people": ["Zé"]}])
        self.assertEqual(r["links"], 1)
        self.assertEqual(r["alerts"], 1)
    def test_languages(self):
        self.assertIn("conexões", explore(DEMO, "pt")["items"][0]["detail"])
        self.assertIn("conexiones", explore(DEMO, "es")["items"][0]["detail"])
        self.assertIn("isolado", explore(DEMO, "pt")["items"][-1]["detail"])
    def test_validation(self):
        with self.assertRaises(ValueError):
            validate([])
        with self.assertRaises(ValueError):
            validate([{"tags": []}])
        self.assertEqual(len(validate({"items": DEMO})), 8)
    def test_chart_deterministic(self):
        s = grafico_svg()
        self.assertEqual(s, grafico_svg())
        self.assertIn("<svg", s)
        self.assertIn("brass key", s)

class I18n(unittest.TestCase):
    def test_dict_keys_equal(self):
        m = re.search(r"const I18N = (\{.*?\});\nlet lang", PAGE, re.S)
        self.assertIsNotNone(m)
        d = json.loads(m.group(1))
        self.assertEqual(sorted(d["pt"]), sorted(d["en"]))
        self.assertEqual(sorted(d["es"]), sorted(d["en"]))
        for lang in d.values():
            self.assertTrue(all(lang.values()))
    def test_selector_and_default(self):
        for frag in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                     "localStorage.getItem('ara1318-lang') || 'en'",
                     "localStorage.setItem('ara1318-lang'", '<html lang="en">'):
            self.assertIn(frag, PAGE)
    def test_readmes_link(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            s = open(os.path.join(ROOT, f), encoding="utf-8").read()
            self.assertIn("README.pt-BR.md", s)
            self.assertIn("README.es.md", s)
            self.assertIn("assets/demo.gif", s)

class Api(unittest.TestCase):
    def test_http(self):
        srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{srv.server_address[1]}"
        try:
            health = json.load(urllib.request.urlopen(base + "/api/health"))
            self.assertEqual(health, {"ok": True, "agente": "ara1318", "porta": 13180})
            demo = json.load(urllib.request.urlopen(base + "/api/demo?lang=es"))
            self.assertEqual(demo["total"], 8)
            req = urllib.request.Request(base + "/api/explore",
                data=json.dumps(DEMO[:3]).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            self.assertEqual(json.load(urllib.request.urlopen(req))["total"], 3)
            home = urllib.request.urlopen(base + "/").read().decode()
            self.assertIn("Personal Archive Explorer", home)
        finally:
            srv.shutdown()

if __name__ == "__main__":
    unittest.main()
