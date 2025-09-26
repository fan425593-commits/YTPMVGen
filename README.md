# YTPMVGen — VS Code + Python scaffold for Windows 8.1

Overview
--------
YTPMVGen is a starter project for generating YTPMV-style videos and audio on Windows 8.1 using:
- moviepy 1.0.1 for video generation
- An optional NAudio backend accessed via pythonnet (recommended on Windows for advanced audio handling)
- A Python fallback using librosa and pydub for pitch shifting and mixing

Features (scaffold)
- Browse video sources and audio files
- Select clips (YTPMV selection UI)
- Pitch helper (preview pitch-shifted audio)
- Mixer (simple overlay/mix tracks)
- Generate visuals with moviepy (simple composition)
- Generate audio via python-based processing or NAudio if available

Requirements
------------
- Windows 8.1
- Python 3.8+ (recommended)
- Git & Visual Studio Code
- For GUI: Tkinter is included with standard Windows Python installers
- Install dependencies:
  pip install -r requirements.txt

requirements.txt includes:
- moviepy==1.0.1
- numpy
- librosa
- soundfile
- pydub
- pythonnet

Optional (NAudio via pythonnet)
-------------------------------
To use NAudio via pythonnet (recommended if you want to rely on NAudio-specific features):
1. Install pythonnet:
   pip install pythonnet
2. Get NAudio.dll (download from NuGet or build) and place it into a `libs/` folder at the project root (or any path you prefer).
3. The app will attempt to load libs/NAudio.dll automatically. If it is not found or pythonnet isn't installed, the code will fall back to the Python implementation.

Windows 8.1 Notes
-----------------
- If installing python packages that need compilation (some librosa dependencies), install Microsoft Visual C++ Build Tools.
- If using pythonnet, install a version compatible with your Python version. On Windows, pythonnet wheel or pip install should work for many Python versions; if not, see pythonnet docs.

Project layout
--------------
- .vscode/
  - launch.json
  - settings.json
- requirements.txt
- src/ytpmvgen/
  - __main__.py
  - gui.py
  - audio_backend.py
  - mixer.py
  - visuals.py
  - file_browser.py
  - utils.py

Quick start
-----------
1. Create a virtualenv and activate it:
   python -m venv .venv
   .venv\Scripts\activate
2. Install requirements:
   pip install -r requirements.txt
3. (Optional) Put NAudio.dll into `libs/` and install pythonnet.
4. Run the GUI:
   python -m ytpmvgen

What's included here
--------------------
This is a scaffold and proof-of-concept. It is intended to get you started quickly; extend and replace simple implementations with production-grade audio processing or a richer UI as needed.

License
-------
MIT-style (add your own license)