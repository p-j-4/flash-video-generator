import os
import numpy as np
import imageio
from PIL import Image
from image_gen import generate_image

def generate_video_clip(prompt: str, scene_index: int, output_dir: str = "temp") -> str:
    filepath = os.path.join(output_dir, f"clip_{scene_index}.mp4")
    print(f"  🎬 Generating video clip for scene {scene_index + 1}...")

    try:
        # Generate image
        img_path = generate_image(prompt, scene_index, output_dir)
        img = np.array(Image.open(img_path).convert("RGB").resize((1280, 720)))

        h, w = img.shape[:2]
        frames = []
        num_frames = 24

        for i in range(num_frames):
            t = i / num_frames
            # Ken Burns zoom in effect
            scale = 1.0 + 0.08 * t
            new_w = int(w / scale)
            new_h = int(h / scale)
            x1 = (w - new_w) // 2
            y1 = (h - new_h) // 2
            cropped = img[y1:y1+new_h, x1:x1+new_w]
            frame = np.array(Image.fromarray(cropped).resize((w, h)))
            frames.append(frame)

        writer = imageio.get_writer(filepath, fps=8, quality=8)
        for frame in frames:
            writer.append_data(frame)
        writer.close()

        print(f"  ✅ Clip saved: {filepath}")
        return filepath

    except Exception as e:
        print(f"  ⚠️ Video clip failed: {e}")
        return None