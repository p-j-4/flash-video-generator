import asyncio
import edge_tts
import os

VOICES = {
    "female_us": "en-US-AriaNeural",
    "male_us": "en-US-GuyNeural",
    "female_uk": "en-GB-SoniaNeural",
    "male_uk": "en-GB-RyanNeural",
    "female_au": "en-AU-NatashaNeural",
}

DEFAULT_VOICE = VOICES["female_us"]


async def _generate_audio_async(text: str, output_path: str, voice: str):
    tts = edge_tts.Communicate(text, voice=voice)
    await tts.save(output_path)


def generate_audio(text: str, scene_index: int, output_dir: str = "temp", voice: str = DEFAULT_VOICE) -> str:
    filepath = os.path.join(output_dir, f"scene_{scene_index}.mp3")
    print(f"  🔊 Generating audio for scene {scene_index + 1}...")
    asyncio.run(_generate_audio_async(text, filepath, voice))
    print(f"  ✅ Saved: {filepath}")
    return filepath


def get_audio_duration(filepath: str) -> float:
    from moviepy.editor import AudioFileClip
    clip = AudioFileClip(filepath)
    duration = clip.duration
    clip.close()
    return duration


if __name__ == "__main__":
    path = generate_audio(
        "Welcome to this video about the solar system. Today we explore the planets.",
        0
    )
    print(f"Audio saved: {path}")
    print(f"Duration: {get_audio_duration(path):.1f} seconds")