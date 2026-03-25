import os
from moviepy.editor import VideoFileClip, AudioFileClip, ImageClip, concatenate_videoclips
import numpy as np


def assemble_video(scenes: list, output_path: str = "output/video.mp4") -> str:
    clips = []

    for i, scene in enumerate(scenes):
        print(f"  🎬 Assembling scene {i + 1}/{len(scenes)}...")

        audio = AudioFileClip(scene['audio_path'])
        duration = audio.duration

        # If video clip failed (None), use a black image as fallback
        if scene['video_path'] is None or not os.path.exists(scene['video_path']):
            print(f"  ⚠️ No video for scene {i+1}, using fallback black frame...")
            fallback = np.zeros((512, 512, 3), dtype=np.uint8)
            video_clip = ImageClip(fallback).set_duration(duration).set_audio(audio)
        else:
            video_clip = VideoFileClip(scene['video_path']).set_audio(audio)
            video_clip = video_clip.set_duration(duration)

        clips.append(video_clip)

    print("  ⚙️  Rendering final video...")
    final_video = concatenate_videoclips(clips, method="compose")

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    final_video.write_videofile(
        output_path,
        fps=24,
        codec='libx264',
        audio_codec='aac',
        logger=None
    )

    final_video.close()
    print(f"  ✅ Video saved: {output_path}")
    return output_path