"""Verifica os metadados que identificam o serviço de avaliação."""
import json
import unittest
from html.parser import HTMLParser
from pathlib import Path


class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.meta = {}
        self.canonical = []
        self.schemas = []
        self.capture = None
        self.finished = False

    def handle_starttag(self, tag, attrs):
        if self.finished:
            return
        attrs = dict(attrs)
        if tag == "title":
            self.capture = "title"
        elif tag == "meta":
            key = attrs.get("name") or attrs.get("property")
            if key:
                self.meta.setdefault(key, []).append(attrs.get("content"))
        elif tag == "link" and attrs.get("rel") == "canonical":
            self.canonical.append(attrs.get("href"))
        elif tag == "script" and attrs.get("type") == "application/ld+json":
            self.capture = "schema"

    def handle_data(self, data):
        if self.capture == "title":
            self.title += data
        elif self.capture == "schema":
            self.schemas.append(json.loads(data))

    def handle_endtag(self, tag):
        if tag == "head":
            self.finished = True
        if tag in ("title", "script"):
            self.capture = None


class SEOTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.head = Head()
        cls.head.feed((Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf-8"))

    def test_title_and_description(self):
        self.assertTrue(35 <= len(self.head.title) <= 70)
        self.assertIn("Goiânia", self.head.title)
        description, = self.head.meta["description"]
        self.assertTrue(110 <= len(description) <= 160)
        self.assertIn("ART", description)

    def test_social_metadata(self):
        self.assertEqual(self.head.meta["twitter:card"], ["summary_large_image"])
        self.assertEqual(self.head.meta["og:image"],
                         ["https://www.osvaldosantana.eng.br/img/og.png"])
        self.assertEqual(self.head.canonical, ["https://www.osvaldosantana.eng.br/"])

    def test_service_semantics(self):
        service, = self.head.schemas
        self.assertEqual(service["@type"], "Service")
        provider = service["provider"]
        self.assertEqual(provider["@type"], "Person")
        self.assertEqual(provider["jobTitle"], "Engenheiro civil")
        self.assertNotIn("address", provider)
        self.assertNotIn("address", service)
        self.assertEqual(provider["hasCredential"]["recognizedBy"]["name"], "CREA-GO")
        self.assertEqual(len(service["areaServed"]), 5)
        self.assertEqual([offer["price"] for offer in service["offers"]], [1500, 2500])
        self.assertTrue(all(offer["priceCurrency"] == "BRL" for offer in service["offers"]))


if __name__ == "__main__":
    unittest.main()
