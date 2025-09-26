from pydub import AudioSegment
import os

class Mixer:
    def __init__(self, audio_backend):
        self.audio_backend = audio_backend

    def mix_files(self, paths, volumes=None):
        """
        Mix multiple audio files together using pydub.
        Returns a pydub.AudioSegment in memory.
        """
        if not paths:
            raise ValueError("No files to mix")
        base = AudioSegment.silent(duration=0)
        tracks = []
        for p in paths:
            seg = AudioSegment.from_file(p)
            tracks.append(seg)
            if len(seg) > len(base):
                base = AudioSegment.silent(duration=len(seg))
        mixed = base
        for i, t in enumerate(tracks):
            vol = volumes[i] if volumes and i < len(volumes) else 0
            mixed = mixed.overlay(t + vol)
        return mixed

    def export_audiosegment(self, segment, out_path, format=None):
        """
        Export a pydub AudioSegment to disk.
        """
        if format is None:
            _, ext = os.path.splitext(out_path)
            format = ext.replace(".", "") or "wav"
        segment.export(out_path, format=format)