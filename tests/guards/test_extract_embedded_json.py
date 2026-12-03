"""A trailing sentence after the JSON envelope should not fail extraction."""
import json
import unittest
from schema_data_forge.generator import extract_document
from schema_data_forge.models import SchemaKind


class ExtractEmbeddedJsonTests(unittest.TestCase):
    def test_envelope_followed_by_prose(self):
        raw = '{"data": {"ok": true}} Hope this helps!'
        doc = extract_document(raw, SchemaKind.JSON_SCHEMA)
        self.assertEqual(json.loads(doc), {"ok": True})


if __name__ == "__main__":
    unittest.main()
