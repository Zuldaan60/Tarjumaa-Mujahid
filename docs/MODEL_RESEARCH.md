# Model Research, Initial Findings

Research date: 2026-12-21

## Candidate A: TranslatePsy-AfriSLM-0.8B
Source: https://huggingface.co/qvac/TranslatePsy-AfriSLM-0.8B

- Apache 2.0 model weights.
- Explicitly lists Somali and English among its 19 Sub-Saharan African languages.
- Intended for local/offline inference and has GGUF quantizations for llama.cpp.
- Arabic is not among its 19 listed languages. Do not advertise Somali-Arabic direct support based on this model alone.
- Best current candidate for the Somali-English core path, subject to CPU/RAM and human quality tests.

## Candidate B: AfriNLLB
Sources:
- https://huggingface.co/AfriNLP/AfriNLLB-12enc-4dec-iterative-481m-ft
- https://huggingface.co/AfriNLP/AfriNLLB-12enc-12dec-full-ft

- Model cards list Somali and Arabic (MSA) in the supported language coverage, with English pair coverage.
- CTranslate2 versions are provided and the authors recommend them for production speed.
- Published model cards show CC-BY-NC-4.0 for the listed AfriNLLB family. This is a non-commercial restriction. Do not bundle or redistribute until the intended distribution and license obligations have been reviewed.
- Somali-Arabic direct pair support is not established by the overview alone. A pivot through English might be required and must be tested.

## Candidate C: Google TranslateGemma-4B
Source: https://huggingface.co/google/translategemma-4b-it

- Official model card says 55 languages and provides a direct local inference path.
- Uses Gemma Terms of Use, not Apache 2.0.
- The official card page inspected in this review did not list Somali. Do not assume Somali support. Its 4B size also conflicts with the low-resource target unless a suitable quantized runtime passes tests.
- Not selected for the Somali core path at this stage.

## Decision
No single reviewed candidate has yet been proven to meet all requirements with an acceptable license and low hardware footprint.

Next actions:
1. Evaluate TranslatePsy-AfriSLM-0.8B for Somali-English in both directions using the GGUF/llama.cpp path.
2. Evaluate AfriNLLB for Somali-Arabic and all required directions, but keep redistribution blocked pending a license review.
3. Build a small, human-reviewed Somali test set and measure output quality, CPU latency, peak RAM, and disk size on representative low-spec Windows hardware.
4. Do not create a public installer until all required directions work locally and the model license permits the intended distribution.

## Product language
The repository owner's description says “Ku tarjum luqad walba Af Soomaali nadiif ah waliba si Offline ah.” Treat “any language” as a product goal, not a verified capability. The app must display only language pairs confirmed by the selected model and test suite.
