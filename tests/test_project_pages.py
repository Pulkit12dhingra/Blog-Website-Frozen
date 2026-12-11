import unittest
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]


class ProjectPagesPathTests(unittest.TestCase):
    def test_relative_assets_stay_inside_repository_path(self):
        deployed_root = "https://pulkit12dhingra.github.io/Blog-Website-Frozen/"
        html = (ROOT / "index.html").read_text()
        self.assertIn('src="static/script.js"', html)
        self.assertIn('href="static/style.css"', html)
        self.assertEqual(urljoin(deployed_root, "static/script.js"), deployed_root + "static/script.js")
        self.assertEqual(urljoin(deployed_root, "static/style.css"), deployed_root + "static/style.css")

    def test_dynamic_navigation_uses_document_relative_paths(self):
        script = (ROOT / "static" / "script.js").read_text()
        self.assertIn("fetch(page)", script)
        self.assertNotIn("fetch(`/${page}`)", script)
        deployed_root = "https://pulkit12dhingra.github.io/Blog-Website-Frozen/"
        self.assertEqual(urljoin(deployed_root, "home"), deployed_root + "home")

    def test_article_links_are_repository_relative(self):
        articles = (ROOT / "articles").read_text()
        self.assertIn('href="./article/Sample"', articles)
        self.assertNotIn('href="/article/Sample"', articles)


if __name__ == "__main__":
    unittest.main()
