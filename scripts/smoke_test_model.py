"""Run real local inference checks against the bundled model."""
from tarjumaa.engine import TranslationEngine

CASES = [
    ("Salaan. Sidee tahay maanta?", "Somali", "English"),
    ("Good morning. How are you today?", "English", "Somali"),
    ("صباح الخير، كيف حالك اليوم؟", "Arabic", "English"),
    ("Good morning. How are you today?", "English", "Arabic"),
    ("Salaan. Sidee tahay maanta?", "Somali", "Arabic"),
    ("صباح الخير، كيف حالك اليوم؟", "Arabic", "Somali"),
]

def main():
    engine = TranslationEngine(threads=2)
    for source_text, source, target in CASES:
        output = engine.translate(source_text, source, target)
        if not output.strip():
            raise RuntimeError(f"Empty output for {source} -> {target}")
        print(f"{source} -> {target}: {output}")
    print("All six local inference smoke tests returned output.")

if __name__ == "__main__":
    main()
