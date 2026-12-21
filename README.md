# Tarjumaa Mujahid

A clean, independent Windows desktop translation project. This repository is separate from the legacy `OFFLINE-TARJUMAA` repository.

## Target
- Windows 10 and Windows 11, x64.
- Offline operation after installation.
- Somali ↔ English.
- Somali ↔ Arabic.
- Simple desktop interface with low resource overhead.

## Product goal
The product goal is to translate supported languages into natural Somali offline, with Somali-English and Somali-Arabic as priority directions. “Any language” remains a goal until each language is verified against the selected model and test set.

## Project status
This is the clean project foundation. The desktop shell and automated checks are being established before a model is selected and bundled. Translation is not yet enabled in this initial foundation. Do not distribute this foundation as a finished translator.

## Development
Python 3.11 is the initial development target. The interface uses Python's built-in Tkinter to avoid a heavy UI framework.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python app.py
```

## Offline and model policy
The final installer must contain the complete approved model, tokenizer, runtime, and dependencies. The app must never silently call a cloud API. Model quality, license compatibility, RAM use, and clean-machine offline installation must be tested before release.

## Repository separation
The previous `Zuldaan60/OFFLINE-TARJUMAA` project is legacy and is not the source of releases for this repository.
