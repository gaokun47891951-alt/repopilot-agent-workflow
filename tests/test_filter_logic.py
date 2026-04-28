import unittest

from repopilot import build_query, normalize_filters


class FilterLogicTests(unittest.TestCase):
    def test_normalizes_spacing_and_case(self):
        self.assertEqual(normalize_filters([" Bug ", "UI"]), ["bug", "ui"])

    def test_empty_filters_are_safe(self):
        self.assertEqual(normalize_filters([]), [])
        self.assertEqual(build_query([]), "status:any")

    def test_ignores_blank_items(self):
        self.assertEqual(build_query(["backend", " ", "API"]), "tag:backend AND tag:api")


if __name__ == "__main__":
    unittest.main()
