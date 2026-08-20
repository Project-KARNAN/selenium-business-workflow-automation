import os
import unittest
from pathlib import Path
from unittest.mock import patch

from browser_workflow.config import Settings, parse_bool


class ParseBooleanTests(unittest.TestCase):
    def test_supported_true_value(self) -> None:
        self.assertTrue(parse_bool("YES"))

    def test_supported_false_value(self) -> None:
        self.assertFalse(parse_bool("off"))

    def test_unknown_value_fails_closed(self) -> None:
        with self.assertRaises(ValueError):
            parse_bool("sometimes")


class SettingsTests(unittest.TestCase):
    def test_safe_defaults(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings.from_env()
        self.assertTrue(settings.headless)
        self.assertEqual(settings.timeout_seconds, 15)
        self.assertEqual(settings.region, "South")
        self.assertEqual(settings.artifact_dir, Path("artifacts"))

    def test_environment_overrides(self) -> None:
        values = {
            "WORKFLOW_HEADLESS": "false",
            "WORKFLOW_TIMEOUT": "30",
            "WORKFLOW_REGION": "West",
            "WORKFLOW_ARTIFACT_DIR": "evidence",
        }
        with patch.dict(os.environ, values, clear=True):
            settings = Settings.from_env()
        self.assertFalse(settings.headless)
        self.assertEqual(settings.timeout_seconds, 30)
        self.assertEqual(settings.region, "West")
        self.assertEqual(settings.artifact_dir, Path("evidence"))

    def test_invalid_region_is_rejected(self) -> None:
        with patch.dict(os.environ, {"WORKFLOW_REGION": "Unknown"}, clear=True):
            with self.assertRaises(ValueError):
                Settings.from_env()


if __name__ == "__main__":
    unittest.main()
