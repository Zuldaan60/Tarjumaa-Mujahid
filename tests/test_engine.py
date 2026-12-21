import unittest

from tarjumaa.engine import ModelNotInstalledError, TranslationEngine


class EngineBoundaryTests(unittest.TestCase):
    def test_empty_text_returns_empty(self):
        self.assertEqual(TranslationEngine().translate("  ", "Somali", "English"), "")

    def test_missing_model_is_reported_without_network_fallback(self):
        with self.assertRaises(ModelNotInstalledError):
            TranslationEngine().translate("Salaan", "Somali", "English")


if __name__ == "__main__":
    unittest.main()
