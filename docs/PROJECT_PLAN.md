# Tarjumaa Mujahid Project Plan

## Non-negotiable requirements
1. Separate GitHub repository: `Zuldaan60/Tarjumaa-Mujahid`.
2. Windows 10/11 x64.
3. Offline translation at runtime, with no API keys, cloud endpoints, or network fallback.
4. Language pairs: Somali-English and Somali-Arabic in both directions.
5. Simple desktop UI.
6. Keep idle RAM and installer size as low as practical, then publish measured figures rather than unsupported promises.

## Build phases
- Phase 1: clean repository, app shell, project documentation, automated syntax and UI tests.
- Phase 2: model and runtime evaluation. Verify Somali and Arabic coverage, model license, redistribution rights, CPU support, RAM use, and translation quality.
- Phase 3: local model adapter and language-pair routing. No network code in the translation path.
- Phase 4: bundle model, tokenizer, runtime, and dependencies in a Windows installer.
- Phase 5: test install and launch on clean Windows 10 and Windows 11 x64 machines with network disabled.
- Phase 6: publish a versioned GitHub Release from this repository only.

## Release gate
A release is not ready until the installer has passed a clean-machine offline install, launch, and translation test for all required directions. A successful CI build alone is not sufficient.
