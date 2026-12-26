import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import construir_cruce as cc


def map_rows(rows):
    w = {}
    doi = {}
    for row in rows:
        if row.get("w"):
            w.setdefault(row["w"], []).append({"identidad": row["id"]})
        if row.get("doi"):
            doi.setdefault(cc.norm_doi(row["doi"]), []).append({"identidad": row["id"]})
    return {"fixture": {"w": w, "doi": doi}}


class ExactCrosswalkTests(unittest.TestCase):
    def test_exact_work_id(self):
        maps = map_rows([{"id": "SRC-A", "w": "W1"}])
        ids, _ = cc.exact_matches("W1", [], maps)
        self.assertEqual(ids, {"SRC-A"})

    def test_normalized_unique_doi(self):
        maps = map_rows([{"id": "SRC-A", "doi": "10.1234/example"}])
        ids, _ = cc.exact_matches("W2", ["https://doi.org/10.1234/example"], maps)
        self.assertEqual(ids, {"SRC-A"})

    def test_conflicting_doi_is_ambiguous(self):
        maps = map_rows([{"id": "SRC-A", "doi": "10.1234/example"}, {"id": "SRC-B", "doi": "10.1234/example"}])
        ids, _ = cc.exact_matches("W2", ["10.1234/example"], maps)
        self.assertEqual(ids, {"SRC-A", "SRC-B"})

    def test_missing_identifier_does_not_match(self):
        maps = map_rows([{"id": "SRC-A", "w": "W1", "doi": "10.1234/example"}])
        ids, _ = cc.exact_matches("W2", ["10.9999/other"], maps)
        self.assertEqual(ids, set())


if __name__ == "__main__":
    unittest.main()
