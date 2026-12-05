"""Negative controls for the publication field-page screens."""

import unittest

import fitz

from verify_editorial_controls import field_issues, repeated_images


class EditorialControlsTests(unittest.TestCase):
    def test_field_language_passes(self):
        with fitz.open() as proof:
            field = proof.new_page()
            field.insert_text((50, 80), "Choose a fresh-water source. Boil for 1 minute.")
            self.assertEqual(list(field_issues(field)), [])

    def test_visible_credits_and_citations_fail(self):
        with fitz.open() as proof:
            field = proof.new_page()
            field.insert_text((50, 80), "Photograph by Artist [1].")
            field.insert_text((50, 105), "A note (Smith, 2012).")
            self.assertEqual(len(list(field_issues(field))), 3)

    def test_link_on_unmarked_text_fails(self):
        with fitz.open() as proof:
            field = proof.new_page()
            field.insert_text((50, 80), "Boil")
            field.insert_link({
                "kind": fitz.LINK_URI,
                "from": fitz.Rect(48, 62, 93, 82),
                "uri": "https://example.invalid",
            })
            field = proof.reload_page(field)
            self.assertEqual(list(field_issues(field)), ["HF01 outbound annotation"])

    def test_duplicate_image_identity_fails(self):
        photographs = [{"digest": b"a"}, {"digest": b"b"}, {"digest": b"a"}]
        self.assertEqual(repeated_images(photographs), {"61"})
        self.assertEqual(repeated_images(photographs[:2]), set())


if __name__ == "__main__":
    unittest.main()
