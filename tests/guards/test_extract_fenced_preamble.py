"""LLM output often wraps the envelope in prose plus markdown fences."""
import json
import unittest
from schema_data_forge.generator import extract_document
from schema_data_forge.models import SchemaKind


class ExtractFencedPreambleTests(unittest.TestCase):
    def test_prose_then_fenced_json_envelope(self):
        raw = 'Sure, here you go:\n```json\n{"data": {"sku": "A-1"}}\n```\n'
        doc = extract_document(raw, SchemaKind.JSON_SCHEMA)
        self.assertEqual(json.loads(doc), {"sku": "A-1"})


if __name__ == "__main__":
    unittest.main()
