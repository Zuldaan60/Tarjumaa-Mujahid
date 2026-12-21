"""Local-only AfriNLLB inference using CTranslate2 and SentencePiece."""
from pathlib import Path
import sys
import threading

import ctranslate2
import sentencepiece as spm

LANGUAGE_CODES = {"Somali": "som_Latn", "English": "eng_Latn", "Arabic": "arb_Arab"}

class ModelNotInstalledError(RuntimeError):
    """Raised when the bundled offline model is missing."""

class TranslationEngine:
    def __init__(self, model_dir=None, threads=2):
        if model_dir is None:
            root = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent.parent
            model_dir = root / "models" / "afrinllb" / "ct2"
        self.model_dir = Path(model_dir)
        self.threads = max(1, min(int(threads), 2))
        self._translator = None
        self._sp = None
        self._lock = threading.Lock()

    def _load(self):
        if self._translator is not None:
            return
        with self._lock:
            if self._translator is not None:
                return
            if not (self.model_dir / "model.bin").is_file():
                raise ModelNotInstalledError("Faylasha model-ka offline lama helin. Dib u rakib Tarjumaa Mujahid.")
            sp_path = self.model_dir / "sentencepiece.bpe.model"
            if not sp_path.is_file():
                raise ModelNotInstalledError("Tokenizer-ka model-ka lama helin. Dib u rakib Tarjumaa Mujahid.")
            sp = spm.SentencePieceProcessor()
            if not sp.load(str(sp_path)):
                raise ModelNotInstalledError("Tokenizer-ka lama furi karin.")
            supported = ctranslate2.get_supported_compute_types("cpu")
            compute_type = "int8" if "int8" in supported else "float32"
            translator = ctranslate2.Translator(
                str(self.model_dir), device="cpu", compute_type=compute_type,
                inter_threads=1, intra_threads=self.threads
            )
            self._sp, self._translator = sp, translator

    def _translate_once(self, text, source_code, target_code):
        pieces = self._sp.encode_as_pieces(text)
        tokens = [source_code] + pieces + ["</s>"]
        results = self._translator.translate_batch(
            [tokens], target_prefix=[[target_code]], beam_size=2,
            max_decoding_length=256
        )
        output = results[0].hypotheses[0]
        if output and output[0] == target_code:
            output = output[1:]
        return self._sp.decode_pieces(output).strip()

    def translate(self, text: str, source: str, target: str) -> str:
        text = text.strip()
        if not text:
            return ""
        if source not in LANGUAGE_CODES or target not in LANGUAGE_CODES:
            raise ValueError("Luqadda la doortay lama taageero.")
        if source == target:
            return text
        self._load()
        src, dst = LANGUAGE_CODES[source], LANGUAGE_CODES[target]
        if {source, target} == {"Somali", "Arabic"}:
            pivot = self._translate_once(text, src, LANGUAGE_CODES["English"])
            return self._translate_once(pivot, LANGUAGE_CODES["English"], dst)
        return self._translate_once(text, src, dst)
