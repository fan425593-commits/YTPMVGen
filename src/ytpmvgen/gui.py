import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox
from .file_browser import FileBrowser
from .audio_backend import AudioBackend
from .mixer import Mixer
from .visuals import Visuals
from .utils import run_in_thread

class YTPMVGenApp:
    def __init__(self, master):
        self.master = master
        self.frame = tk.Frame(master, padx=8, pady=8)
        self.frame.pack(fill=tk.BOTH, expand=True)

        # File browsers
        self.sources_browser = FileBrowser(self.frame, "Video Sources", filetypes=[("Video files", "*.mp4;*.mov;*.avi")])
        self.sources_browser.pack(fill=tk.BOTH, pady=4)

        self.audio_browser = FileBrowser(self.frame, "Audio Files", filetypes=[("Audio files", "*.mp3;*.wav;*.flac")])
        self.audio_browser.pack(fill=tk.BOTH, pady=4)

        # Pitch helper
        self.pitch_frame = tk.LabelFrame(self.frame, text="Pitch Helper (semitones)")
        self.pitch_frame.pack(fill=tk.X, pady=6)
        self.pitch_var = tk.DoubleVar(value=0.0)
        self.pitch_scale = tk.Scale(self.pitch_frame, from_=-12, to=12, orient=tk.HORIZONTAL, resolution=0.1, variable=self.pitch_var)
        self.pitch_scale.pack(fill=tk.X, padx=8)
        self.pitch_preview_btn = tk.Button(self.pitch_frame, text="Preview Pitch", command=self.on_preview_pitch)
        self.pitch_preview_btn.pack(pady=4)

        # Mixer controls
        self.mix_frame = tk.LabelFrame(self.frame, text="Mixer")
        self.mix_frame.pack(fill=tk.X, pady=6)
        self.mix_btn = tk.Button(self.mix_frame, text="Mix Selected Audio", command=self.on_mix)
        self.mix_btn.pack(side=tk.LEFT, padx=4, pady=6)
        self.export_mix_btn = tk.Button(self.mix_frame, text="Export Mix", command=self.on_export_mix)
        self.export_mix_btn.pack(side=tk.LEFT, padx=4, pady=6)

        # Generate visuals & audio
        self.generate_frame = tk.LabelFrame(self.frame, text="Generate")
        self.generate_frame.pack(fill=tk.X, pady=6)
        self.gen_visual_btn = tk.Button(self.generate_frame, text="Generate Visuals (quick)", command=self.on_generate_visuals)
        self.gen_visual_btn.pack(side=tk.LEFT, padx=4, pady=6)
        self.gen_audio_btn = tk.Button(self.generate_frame, text="Generate Audio", command=self.on_generate_audio)
        self.gen_audio_btn.pack(side=tk.LEFT, padx=4, pady=6)

        # Backends
        self.audio_backend = AudioBackend()
        self.mixer = Mixer(self.audio_backend)
        self.visuals = Visuals()

    def selected_audio_paths(self):
        return self.audio_browser.get_selected_files()

    def selected_video_paths(self):
        return self.sources_browser.get_selected_files()

    def on_preview_pitch(self):
        sel = self.selected_audio_paths()
        if not sel:
            messagebox.showinfo("No audio selected", "Please select an audio file to preview pitch.")
            return
        path = sel[0]
        semitone = self.pitch_var.get()
        def job():
            try:
                tmp = self.audio_backend.preview_pitch(path, semitone)
                # Play preview using default player
                if os.name == "nt":
                    os.startfile(tmp)
                else:
                    # cross-platform fallback
                    import subprocess
                    subprocess.run(["xdg-open", tmp])
            except Exception as e:
                messagebox.showerror("Pitch preview failed", str(e))
        run_in_thread(job)

    def on_mix(self):
        sel = self.selected_audio_paths()
        if len(sel) < 2:
            messagebox.showinfo("Select audio", "Select at least two audio files to mix.")
            return
        def job():
            try:
                mixed = self.mixer.mix_files(sel[:2])  # simple demo: mix first two
                messagebox.showinfo("Mix complete", f"Created mix in-memory. Use Export Mix to write to disk.")
                self._last_mix = mixed
            except Exception as e:
                messagebox.showerror("Mix failed", str(e))
        run_in_thread(job)

    def on_export_mix(self):
        if not hasattr(self, "_last_mix") or self._last_mix is None:
            messagebox.showinfo("Nothing to export", "Create a mix first.")
            return
        out = filedialog.asksaveasfilename(defaultextension=".wav", filetypes=[("WAV file", "*.wav")])
        if not out:
            return
        def job():
            try:
                self.mixer.export_audiosegment(self._last_mix, out)
                messagebox.showinfo("Exported", f"Exported mix to {out}")
            except Exception as e:
                messagebox.showerror("Export failed", str(e))
        run_in_thread(job)

    def on_generate_visuals(self):
        videos = self.selected_video_paths()
        if not videos:
            messagebox.showinfo("No video", "Select one or more video clips to generate visuals.")
            return
        out = filedialog.asksaveasfilename(defaultextension=".mp4", filetypes=[("MP4", "*.mp4")])
        if not out:
            return
        def job():
            try:
                self.visuals.quick_compose(videos, out)
                messagebox.showinfo("Done", f"Visuals exported to {out}")
            except Exception as e:
                messagebox.showerror("Generation failed", str(e))
        run_in_thread(job)

    def on_generate_audio(self):
        sel = self.selected_audio_paths()
        if not sel:
            messagebox.showinfo("No audio", "Select an audio file to generate/process.")
            return
        out = filedialog.asksaveasfilename(defaultextension=".wav", filetypes=[("WAV", "*.wav")])
        if not out:
            return
        semitone = self.pitch_var.get()
        def job():
            try:
                self.audio_backend.process_and_export(sel[0], semitone, out)
                messagebox.showinfo("Done", f"Audio exported to {out}")
            except Exception as e:
                messagebox.showerror("Audio generation failed", str(e))
        run_in_thread(job)