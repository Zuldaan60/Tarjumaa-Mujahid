import unittest
from unittest.mock import patch
from tarjumaa.engine import LANGUAGE_CODES, TranslationEngine

class EngineTests(unittest.TestCase):
    def test_language_codes(self):
        self.assertEqual(LANGUAGE_CODES["Somali"], "som_Latn")
        self.assertEqual(LANGUAGE_CODES["English"], "eng_Latn")
        self.assertEqual(LANGUAGE_CODES["Arabic"], "arb_Arab")

    def test_empty_text_does_not_load_model(self):
        engine = TranslationEngine(model_dir="missing")
        self.assertEqual(engine.translate("  ", "Somali", "English"), "")
        self.assertIsNone(engine._translator)

    def test_same_language_returns_original(self):
        engine = TranslationEngine(model_dir="missing")
        self.assertEqual(engine.translate("Salaan", "Somali", "Somali"), "Salaan")

    def test_somali_arabic_uses_english_pivot(self):
        engine = TranslationEngine(model_dir="missing")
        engine._translator, engine._sp = object(), object()
        with patch.object(engine, "_translate_once", side_effect=["Hello", "مرحبا"]) as call:
            self.assertEqual(engine.translate("Salaan", "Somali", "Arabic"), "مرحبا")
        self.assertEqual(call.call_count, 2)
        self.assertEqual(call.call_args_list[0].args, ("Salaan", "som_Latn", "eng_Latn"))
        self.assertEqual(call.call_args_list[1].args, ("Hello", "eng_Latn", "arb_Arab"))

if __name__ == "__main__":
    unittest.main()
