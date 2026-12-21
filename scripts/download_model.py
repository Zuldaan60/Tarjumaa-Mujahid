"""Download the AfriNLLB CTranslate2 model during the build."""
from pathlib import Path
from huggingface_hub import hf_hub_download, snapshot_download

REPO = "AfriNLP/AfriNLLB-12enc-4dec-iterative-481m-ft"
BASE_REPO = "facebook/nllb-200-distilled-600M"
DEST = Path("models/afrinllb")

def main():
    DEST.mkdir(parents=True, exist_ok=True)
    snapshot_download(repo_id=REPO, allow_patterns=["ct2/*"], local_dir=str(DEST))
    model_dir = DEST / "ct2"
    model_dir.mkdir(parents=True, exist_ok=True)
    spm_file = model_dir / "sentencepiece.bpe.model"
    if not spm_file.exists():
        hf_hub_download(repo_id=BASE_REPO, filename="sentencepiece.bpe.model", local_dir=str(model_dir))
    if not (model_dir / "model.bin").exists():
        raise RuntimeError("AfriNLLB CTranslate2 model.bin was not downloaded.")
    if not spm_file.exists():
        raise RuntimeError("SentencePiece tokenizer was not downloaded.")
    print(f"Model ready: {model_dir}")

if __name__ == "__main__":
    main()
