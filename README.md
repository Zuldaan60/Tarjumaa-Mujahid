# Tarjumaa Mujahid

Tarjumaa Mujahid is a separate Windows desktop translator project. It is not built from the legacy OFFLINE-TARJUMAA repository.

## Intended features
- Windows 10 and Windows 11, 64-bit.
- Offline translation after installation. No cloud API, account, or internet connection is used for translation.
- Somali ↔ English and Somali ↔ Arabic.
- English ↔ Arabic.
- Simple dark-green desktop interface.
- CPU inference, with no dedicated GPU requirement.
- Model loads when the first translation starts to reduce idle memory use.

## Current implementation
The app uses the AfriNLLB 481M CTranslate2 model with int8 CPU inference. Somali-Arabic is routed through English. This path requires native-speaker quality testing. The app and model are packaged together by the Windows build workflow.

## Important license condition
The selected AfriNLLB model declares CC BY-NC 4.0. The bundled app is therefore intended for free, non-commercial distribution only. Commercial use requires separate permission. See LICENSES/MODEL_NOTICE.md.

## Development
Python 3.11 is used for builds. The interface uses Tkinter.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

The model must be downloaded separately for local development by running python scripts/download_model.py. This download is a setup step only. The finished installer bundles the model so translation works without internet.

## Hardware
The model is approximately 481 million parameters. The installer will be large. RAM use and performance have not yet been measured on low-spec Windows laptops. No claim of compatibility with every laptop is made until those tests pass.

## Project status
The desktop UI, local inference adapter, model downloader, and Windows installer workflow are implemented. The first complete build still needs to pass CI and a clean Windows offline installation and translation test.
