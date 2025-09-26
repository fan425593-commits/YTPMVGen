import os
import tempfile
import shutil
import numpy as np

# Try to use pythonnet + NAudio on Windows; otherwise fall back to librosa + pydub
try:
    import clr  # pythonnet
    _PYTHONNET = True
except Exception:
    _PYTHONNET = False

# Fallback libs
import librosa
import soundfile as sf
from pydub import AudioSegment

class AudioBackend:
    def __init__(self):
        self.naudio_loaded = False
        self.naudio = None
        if _PYTHONNET:
            try:
                # Try to load NAudio.dll from libs/ if present
                lib_path = os.path.join(os.getcwd(), "libs", "NAudio.dll")
                if os.path.exists(lib_path):
                    clr.AddReference(lib_path)
                    import NAudio
                    self.naudio = NAudio
                    self.naudio_loaded = True
            except Exception:
                self.naudio_loaded = False

    def preview_pitch(self, file_path, semitones):
        """
        Create a temporary pitch-shifted audio file and return its path.
        Uses NAudio if available, otherwise uses librosa+pydub.
        """
        if self.naudio_loaded:
            # Placeholder: NAudio path would go here for advanced usage.
            raise NotImplementedError("NAudio preview not implemented in scaffold. Place NAudio logic here.")
        else:
            y, sr = librosa.load(file_path, sr=None, mono=True)
            y_shifted = librosa.effects.pitch_shift(y, sr, n_steps=semitones)
            tmp = tempfile.mktemp(suffix=".wav")
            sf.write(tmp, y_shifted, sr)
            return tmp

    def process_and_export(self, input_file, semitones, out_path):
        """
        Process an audio file (pitch shift and optionally other effects) and export to out_path.
        """
        if self.naudio_loaded:
            # Placeholder: if using NAudio you'd implement processing with WaveStreams etc.
            raise NotImplementedError("NAudio processing not implemented in scaffold.")
        else:
            y, sr = librosa.load(input_file, sr=None, mono=True)
            y_shifted = librosa.effects.pitch_shift(y, sr, n_steps=semitones)
            # Normalize and write
            maxv = max(1e-9, max(abs(y_shifted.max()), abs(y_shifted.min())))
            y_shifted = y_shifted / maxv * 0.95
            sf.write(out_path, y_shifted, sr)

    def load_as_pydub(self, file_path):
        return AudioSegment.from_file(file_path)