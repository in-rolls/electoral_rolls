"""Offline tests require requests, scrapy and pypdf."""

import csv
import importlib
import os
import sys
import unittest
from collections import Counter, defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from pypdf import PdfWriter

ROOT = Path(__file__).parent
FIELDS = (
    "district_no,district_name,ac_no,ac_name,part_no,"
    "polling_station_name,filename"
).split(",")


def records(path):
    with path.open(encoding="utf-8", newline="") as source:
        yield from csv.DictReader(source)


class ManifestTests(unittest.TestCase):
    def test_karnataka_files(self):
        for year, total, missing in (
            (2015, 46549, 1),
            (2016, 46549, 2),
            (2017, 46549, 0),
            (2018, 48409, 1),
        ):
            path = ROOT / "karnataka" / f"karnataka_{year}.csv"
            keys = set()
            nulls = 0
            for row in records(path):
                self.assertEqual(list(row), FIELDS)
                ac, part = int(row["ac_no"]), int(row["part_no"])
                self.assertNotIn((ac, part), keys)
                keys.add((ac, part))
                if row["filename"] == "null":
                    nulls += 1
                else:
                    self.assertEqual(
                        row["filename"], f"AC{ac:03}{part:04}.pdf"
                    )
            self.assertEqual((len(keys), nulls), (total, missing))

    def test_karnataka_http_outcomes(self):
        for year in range(2015, 2019):
            module = importlib.import_module(f"karnataka.karnataka_{year}")
            with self.subTest(year=year), TemporaryDirectory() as folder:
                output = Path(folder) / "out.csv"
                scraper = module.KarnatakaScraper()
                place = {"no": "1", "name": "Sample"}
                scraper.GetDistrictList = Mock(return_value=[place])
                scraper.GetACList = Mock(return_value=[place])
                scraper.GetPSList = Mock(
                    return_value=[place, dict(place, no="2")]
                )
                scraper.session.get = Mock(
                    side_effect=[
                        Mock(status_code=404),
                        Mock(status_code=200, content=b"ok"),
                        Mock(status_code=404),
                    ]
                )
                with patch.multiple(
                    module, OUTPUT_FILE=output, PDF_FOLDER=folder + os.sep
                ):
                    scraper.Start()
                    scraper.Start()
                    self.assertEqual(scraper.session.get.call_count, 3)
                rows = list(records(output))
                self.assertEqual(list(rows[0]), FIELDS)
                self.assertEqual(
                    [r["filename"] for r in rows], ["null", "AC0010002.pdf"]
                )

    def test_bengal_exclusions(self):
        folder = ROOT / "west_bengal"
        invalid = {
            tuple(r.values()) for r in records(folder / "invalid_pdfs.csv")
        }
        self.assertEqual(len(invalid), 738)
        parts = defaultdict(dict)
        for row in records(folder / "west_bengal.csv"):
            key = row["ac_no"], row["part_no"]
            kind = row["filename"].split("/")[1]
            self.assertNotIn(kind, parts[key])
            record = tuple(row.values())
            parts[key][kind] = record not in invalid
            invalid.discard(record)
        self.assertFalse(invalid)
        counts = Counter()
        for pair in parts.values():
            self.assertEqual(set(pair), {"draft_rolls", "supplements"})
            counts[pair["draft_rolls"], pair["supplements"]] += 1
        self.assertEqual(
            counts,
            {(False, False): 261, (False, True): 216, (True, True): 76870},
        )

    def test_manipur_resume(self):
        module = importlib.import_module("manipur.2025.manipur")
        task = dict(
            filename="sample.pdf", status="pending", lang="ENG", pages=""
        )
        with TemporaryDirectory() as folder:
            writer = PdfWriter()
            writer.add_blank_page(width=72, height=72)
            writer.write(str(Path(folder) / task["filename"]))
            with patch.multiple(
                module,
                PDF_ENGLISH_DIR=folder,
                configure_logging=Mock(),
                load_dotenv=Mock(),
                make_session=Mock(),
                CaptchaSolver=Mock(),
                build_manifest=Mock(return_value=[task]),
                write_manifest=Mock(),
                download_one=Mock(side_effect=AssertionError),
                reconcile=Mock(return_value=0),
            ), patch.object(sys, "argv", ["manipur.py"]), patch.dict(
                os.environ, ANTHROPIC_API_KEY="offline"
            ):
                self.assertEqual(module.main(), 0)
                self.assertEqual((task["status"], task["pages"]), ("done", 1))
