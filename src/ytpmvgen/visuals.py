from moviepy.editor import VideoFileClip, concatenate_videoclips, TextClip, CompositeVideoClip, AudioFileClip
import os

class Visuals:
    def quick_compose(self, video_paths, out_path, fps=24):
        """
        Quick composition: load selected clips, trim to first 8 seconds each (if longer),
        place short crossfades between them, and write an mp4 with a placeholder audio
        if available.
        """
        clips = []
        for p in video_paths:
            clip = VideoFileClip(p)
            # Trim each clip to at most 8 seconds for quick composition
            duration = min(8, clip.duration)
            clip = clip.subclip(0, duration)
            clips.append(clip)

        if not clips:
            raise ValueError("No video clips provided")

        # Create simple crossfade concat
        try:
            final = concatenate_videoclips(clips, method="compose", padding=-0.5)
        except Exception:
            # fallback: simple concatenate
            final = concatenate_videoclips(clips, method="chain")

        # Add a timestamp text overlay as an example visual
        txt = TextClip("YTPMVGen Preview", fontsize=40, color='white', bg_color='black')
        txt = txt.set_pos(("center", "bottom")).set_duration(final.duration)
        comp = CompositeVideoClip([final, txt])
        # If any clip has audio, retain audio of the first with fallback
        audio_clip = None
        for c in clips:
            if c.audio:
                audio_clip = c.audio
                break
        if audio_clip:
            comp = comp.set_audio(audio_clip)
        # Write file
        comp.write_videofile(out_path, fps=fps, codec="libx264", audio_codec="aac", threads=4, verbose=False, logger=None)