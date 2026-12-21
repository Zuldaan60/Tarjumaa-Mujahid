# Tarjumaa Mujahid project plan

## User requirements
1. Independent repository: Zuldaan60/Tarjumaa-Mujahid.
2. Windows 10 and Windows 11, 64-bit.
3. Translation works offline after installation. No API calls or cloud fallback.
4. Somali-English and Somali-Arabic, both directions.
5. Simple interface similar in ease of use to Lugha Desk.
6. Keep idle memory and CPU use low. Measure actual requirements rather than promise compatibility with every computer.
7. Package model, tokenizer, runtime, and dependencies inside the installer.

## Implemented foundation
- Tkinter desktop UI with dark green styling.
- CTranslate2 local inference engine.
- AfriNLLB 481M candidate model.
- int8 CPU inference with a maximum of two intra-op threads.
- Lazy model loading.
- Somali-Arabic pivot through English.
- Windows installer workflow.

## Remaining verification
- Complete CI model download and Windows installer build.
- Test all six translation directions with Somali and Arabic speakers.
- Measure peak RAM, CPU load, speed, and installer size on modest hardware.
- Install and translate on clean Windows 10 and Windows 11 machines with Wi-Fi disabled.
- Confirm model license and attribution are preserved.

## Release gate
Do not call the app production-ready until all verification items pass. A green CI build does not prove clean-machine offline operation or translation quality.
