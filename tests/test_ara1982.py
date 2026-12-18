import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from umami_explorer.core import plan, DEMO
from umami_explorer.grafico import grafico_svg
from umami_explorer.web import PAGE
from umami_explorer.server import make_server

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTests(unittest.TestCase):
    def test_demo(self):
        r = plan(DEMO)
        self.assertEqual(r["depth_level"], "deep")
        self.assertEqual(r["total_score"], 28.43)
        self.assertEqual(r["score_per_serving"], 7.11)
        self.assertEqual(r["synergy_multiplier"], 1.35)
        self.assertEqual(r["sources_used"], 7)
        self.assertEqual(r["top_source"], "tomato")
        self.assertEqual(r["warnings"], [])

    def test_synergy_needs_both_sides(self):
        only_glutamate = plan({"tomato_g": 400, "servings": 2})
        self.assertEqual(only_glutamate["synergy_multiplier"], 1.0)
        self.assertIn("add_nucleotide", only_glutamate["suggestions"])
        self.assertIn("one_note", only_glutamate["warnings"])
        with_mushroom = plan({"tomato_g": 400, "mushroom_g": 200, "servings": 2})
        self.assertGreater(with_mushroom["synergy_multiplier"], 1.0)
        self.assertGreater(with_mushroom["total_score"], only_glutamate["total_score"])

    def test_levels_and_warnings(self):
        self.assertEqual(plan({"tomato_g": 50, "servings": 4})["depth_level"], "whisper")
        heavy = plan({"soy_ml": 120, "miso_g": 100, "servings": 1})
        self.assertIn("soy_heavy", heavy["warnings"])

    def test_validation(self):
        with self.assertRaises(ValueError):
            plan({"servings": 2})
        with self.assertRaises(ValueError):
            plan({"tomato_g": -5})
        with self.assertRaises(ValueError):
            plan({"tomato_g": 100, "servings": 0})

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())


class PageTests(unittest.TestCase):
    def test_trilingual_equal_keys(self):
        m = re.search(r"var I18N=(\{.*?\});\nvar FIELDS", PAGE, re.S)
        self.assertIsNotNone(m)
        dicts = json.loads(m.group(1))
        self.assertEqual(sorted(dicts["pt"]), sorted(dicts["en"]))
        self.assertEqual(sorted(dicts["es"]), sorted(dicts["en"]))
        self.assertIn("localStorage", PAGE)
        self.assertIn('data-lang="pt"', PAGE)

    def test_readmes(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for link in ("README.pt-BR.md", "README.es.md", "assets/demo.gif", "assets/print.png"):
                self.assertIn(link, text, f"{name} missing {link}")


class ServerTests(unittest.TestCase):
    def test_health_demo_post(self):
        httpd = make_server(0)
        port = httpd.server_address[1]
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                health = json.load(r)
            self.assertEqual(health, {"ok": True, "agente": "ara1982", "porta": port})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["depth_level"], "deep")
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/umami",
                data=json.dumps({"tomato_g": 200, "mushroom_g": 100, "servings": 2}).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req) as r:
                self.assertGreater(json.load(r)["synergy_multiplier"], 1.0)
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/") as r:
                self.assertIn("Umami Flavor Explorer", r.read().decode())
        finally:
            httpd.shutdown()
            httpd.server_close()


if __name__ == "__main__":
    unittest.main()
