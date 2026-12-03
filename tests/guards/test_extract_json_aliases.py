"""JSON envelopes should accept the same alias keys already used for XML."""
import json
import unittest
from schema_data_forge.generator import extract_document
from schema_data_forge.models import SchemaKind


class ExtractJsonAliasTests(unittest.TestCase):
    def test_instance_alias(self):
        doc = extract_document('{"instance": {"n": 2}}', SchemaKind.JSON_SCHEMA)
        self.assertEqual(json.loads(doc), {"n": 2})

    def test_sample_alias(self):
        doc = extract_document('{"sample": {"n": 3}}', SchemaKind.JSON_SCHEMA)
        self.assertEqual(json.loads(doc), {"n": 3})


if __name__ == "__main__":
    unittest.main()
