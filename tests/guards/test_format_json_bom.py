"""format_document should ignore a leading UTF-8 BOM on JSON input."""
import json
import unittest
from schema_data_forge.models import SchemaKind
from schema_data_forge.validation import format_document


class FormatJsonBomTests(unittest.TestCase):
    def test_bom_json_is_pretty_printed(self):
        out = format_document('\ufeff{"a":[1,2]}', SchemaKind.JSON_SCHEMA)
        self.assertEqual(json.loads(out), {"a": [1, 2]})
        self.assertFalse(out.startswith("\ufeff"))

    def test_invalid_still_unchanged(self):
        self.assertEqual(format_document("{not json", SchemaKind.JSON_SCHEMA), "{not json")


if __name__ == "__main__":
    unittest.main()
