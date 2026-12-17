import json
from pathlib import Path
from copy import deepcopy
import unittest

from package_openai_plugin import mcp_submission_schema, schema_errors, server_errors


CORE_SCHEMA = {
    "$defs": {
        "streamableHttpServer": {
            "type": "object",
            "properties": {"type": {"const": "streamable-http"}, "url": {"type": "string"}},
            "required": ["type", "url"],
            "additionalProperties": False,
        }
    },
    "$ref": "#/$defs/streamableHttpServer",
}
MANIFEST = Path(__file__).resolve().parents[1] / "openai-plugin" / "mcp.json"
DCR = json.loads(MANIFEST.read_text())["mcpServers"]["bfl"]["extensions"]


class SubmissionValidationTests(unittest.TestCase):
    def setUp(self):
        self.server = {"type": "streamable-http", "url": "https://mcp.bfl.ai/"}
        self.schema = mcp_submission_schema(CORE_SCHEMA)

    def test_approved_oauth_extension_is_valid(self):
        self.server["extensions"] = DCR
        self.assertEqual(schema_errors(self.server, self.schema), [])

    def test_submission_requires_oauth(self):
        self.assertTrue(schema_errors(self.server, self.schema))

    def test_request_all_three_oauth_scopes(self):
        self.assertEqual(DCR["com.openai"]["auth"]["baseScopes"], ["studio", "platform", "agent"])

    def test_missing_or_wrong_endpoint_is_rejected(self):
        for field in ("authorizationUrl", "tokenUrl", "registrationUrl"):
            with self.subTest(field=field):
                self.server["extensions"] = deepcopy(DCR)
                auth = self.server["extensions"]["com.openai"]["auth"]
                del auth[field]
                self.assertTrue(schema_errors(self.server, self.schema))
                auth[field] = "https://example.com/wrong"
                self.assertTrue(schema_errors(self.server, self.schema))

    def test_does_not_modify_core_schema(self):
        self.assertNotIn("extensions", CORE_SCHEMA["$defs"]["streamableHttpServer"]["properties"])

    def test_unknown_fields_remain_invalid(self):
        self.server["extensions"] = DCR
        self.server["urll"] = self.server["url"]
        self.assertTrue(schema_errors(self.server, self.schema))

    def test_unknown_extensions_and_auth_modes_remain_invalid(self):
        for extension in [{"unknown.vendor": {}}, {"com.openai": {"auth": {"type": "none"}}}]:
            with self.subTest(extension=extension):
                self.server["extensions"] = extension
                self.assertTrue(schema_errors(self.server, self.schema))

    def test_https_endpoint_with_or_without_slash(self):
        for url in ["https://mcp.bfl.ai/", "https://mcp.bfl.ai"]:
            self.assertEqual(server_errors({"mcpServers": {"bfl": {"url": url}}}), [])

    def test_http_endpoint_remains_invalid(self):
        self.assertTrue(server_errors({"mcpServers": {"bfl": {"url": "http://mcp.bfl.ai/"}}}))


if __name__ == "__main__":
    unittest.main()
