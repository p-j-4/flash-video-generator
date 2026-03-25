import os
import shutil
from script_gen import generate_script
from video_clip_gen import generate_video_clip
from audio_gen import generate_audio
from video_gen import assemble_video

def run_video_agent(user_prompt: str, output_filename: str = None) -> str:
    print("\n🤖 AI VIDEO AGENT STARTING")
    print(f"📝 Prompt: {user_prompt}\n")

    if os.path.exists("temp"):
        shutil.rmtree("temp")
    os.makedirs("temp")
    os.makedirs("output", exist_ok=True)

    print("[1/4] 📄 Generating script with AI...")
    script = generate_script(user_prompt)
    print(f"      ✅ Script ready: '{script['title']}' ({len(script['scenes'])} scenes)\n")

    scene_files = []
    for i, scene in enumerate(script['scenes']):
        print(f"Processing scene {i+1}...")
        video_path = generate_video_clip(scene['image_prompt'], i, "temp")
        audio_path = generate_audio(scene['scene_text'], i, "temp")
        scene_files.append({
            'video_path': video_path,
            'audio_path': audio_path,
            'scene_text': scene['scene_text']
        })
        print()

    print("[4/4] 🎬 Assembling final video...")
    if not output_filename:
        safe_title = "_".join(script['title'].split()[:4]).lower()
        output_filename = f"output/{safe_title}.mp4"

    video_path = assemble_video(scene_files, output_filename)
    print(f"\n✨ VIDEO COMPLETE!")
    print(f"📁 Saved to: {video_path}")
    return video_path

if __name__ == "__main__":
    video = run_video_agent("the life cycle of a butterfly")
    print(f"\nOpen your video: {video}")