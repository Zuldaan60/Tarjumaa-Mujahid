# Model selection and known limits

Research date: 2026-12-21

## Selected evaluation candidate: AfriNLLB 481M

Model: AfriNLP/AfriNLLB-12enc-4dec-iterative-481m-ft
Model card: https://huggingface.co/AfriNLP/AfriNLLB-12enc-4dec-iterative-481m-ft

The model card lists Somali and Arabic (MSA) in its supported language coverage and provides a CTranslate2 build recommended by the authors for production inference. The published model is 481 million parameters. The repository declares CC BY-NC 4.0. The app and model must remain free and non-commercial unless separate rights are obtained.

## Language routing

The application uses NLLB language IDs: som_Latn, eng_Latn, and arb_Arab. Somali-English and English-Arabic are translated through the local model. Somali-Arabic is routed through English as a pivot. This is an initial route, not proof of direct Somali-Arabic quality. Native-speaker testing is required for every direction.

## Runtime and hardware strategy

- CTranslate2 CPU inference with int8 compute type.
- No dedicated GPU requirement.
- Thread count capped at two to reduce CPU contention.
- Model loads on first translation to reduce idle memory use.
- The full model is bundled in the Windows installer, so install size will be large.
- RAM use and speed have not yet been measured on representative low-spec Windows laptops. Do not claim compatibility with every laptop until measured.

## Release gate

Before public use, verify all six directions, Somali output quality, peak memory, CPU load, latency, and install/launch/translation with network disabled on clean Windows 10 and Windows 11 x64 systems.

## Alternative

TranslatePsy AfriSLM 0.8B has Apache 2.0 model weights and lists Somali among its 19 African languages, but Arabic is not in that language list. It is a future candidate for Somali-English quality comparison, not the only model for all required directions.

Sources:
- https://huggingface.co/AfriNLP/AfriNLLB-12enc-4dec-iterative-481m-ft
- https://qvac.tether.io/models/translatepsy
