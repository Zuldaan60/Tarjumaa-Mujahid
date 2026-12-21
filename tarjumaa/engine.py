"""Offline translation engine boundary.

The model adapter is intentionally not guessed or copied from the legacy app.
A vetted local model will be integrated here after license, runtime, language
coverage, and resource tests pass.
"""


class ModelNotInstalledError(RuntimeError):
    """Raised when the approved offline model is not bundled."""


class TranslationEngine:
    def __init__(self, model_dir=None):
        self.model_dir = model_dir

    def translate(self, text: str, source: str, target: str) -> str:
        if not text.strip():
            return ""
        raise ModelNotInstalledError(
            "The offline translation model has not yet been integrated."
        )
