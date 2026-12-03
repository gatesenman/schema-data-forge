"""XML Schema documents with a UTF-8 BOM must still be detected as XSD."""
import unittest
from schema_data_forge.models import SchemaKind
from schema_data_forge.validation import detect_schema_kind


class DetectKindBomTests(unittest.TestCase):
    def test_utf8_bom_before_xsd(self):
        text = "\ufeff<?xml version='1.0'?><xs:schema xmlns:xs='http://www.w3.org/2001/XMLSchema'/>"
        self.assertEqual(detect_schema_kind(text), SchemaKind.XML_SCHEMA)

    def test_plain_json_schema_still_json(self):
        self.assertEqual(detect_schema_kind('{"type": "object"}'), SchemaKind.JSON_SCHEMA)


if __name__ == "__main__":
    unittest.main()
