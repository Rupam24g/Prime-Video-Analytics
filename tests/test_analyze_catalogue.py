import tempfile
import unittest
from pathlib import Path
import pandas as pd
from src.analyze_catalogue import analyze

class CatalogueAnalysisTests(unittest.TestCase):
    def test_missingness_is_reported_before_unknown_fill(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            source = root / "catalogue.csv"
            output = root / "out"
            pd.DataFrame([
                {"synthetic_id":"S1","title":"A","content_type":"Movie","release_year":2020,"genre":"Drama","language":None,"runtime_minutes_or_seasons":100},
                {"synthetic_id":"S2","title":"B","content_type":"TV Show","release_year":2021,"genre":"Comedy","language":"Hindi","runtime_minutes_or_seasons":2},
            ]).to_csv(source, index=False)
            result = analyze(source, output)
            quality = pd.read_csv(output / "data_quality.csv").set_index("column")
            language = pd.read_csv(output / "language.csv").set_index("language")
            self.assertEqual(int(quality.loc["language", "missing_count"]), 1)
            self.assertAlmostEqual(float(quality.loc["language", "missing_pct"]), 50.0)
            self.assertEqual(int(language.loc["Unknown", "title_count"]), 1)
            self.assertEqual(result["missing_language"], 1)

if __name__ == "__main__":
    unittest.main()
