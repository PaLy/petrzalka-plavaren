import unittest

from scraper import extract_count


class ExtractCountTests(unittest.TestCase):
    def test_accepts_slovak_person_forms(self):
        for count, form in ((1, "osoba"), (2, "osoby"), (5, "osôb")):
            with self.subTest(count=count, form=form):
                self.assertEqual(
                    extract_count(f"Plaváreň: {count} {form}", "Plaváreň"),
                    count,
                )

    def test_extracts_sauna_count(self):
        self.assertEqual(
            extract_count("Saunový svet: 2 osoby", "Saunový svet"),
            2,
        )

    def test_returns_none_when_count_or_person_form_is_missing(self):
        self.assertIsNone(extract_count("Plaváreň: closed", "Plaváreň"))
        self.assertIsNone(extract_count("Plaváreň: 2 visitors", "Plaváreň"))


if __name__ == "__main__":
    unittest.main()
