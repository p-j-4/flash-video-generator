import os
from PIL import Image
from diffusers import StableDiffusionPipeline
import torch

pipe = None

def load_model():
    global pipe
    if pipe is None:
        print("  📦 Loading Stable Diffusion model...")
        pipe = StableDiffusionPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=torch.float16
        )
        pipe = pipe.to("cuda")
        pipe.enable_attention_slicing()
        print("  ✅ SD Model loaded!")
    return pipe

def generate_image(prompt: str, scene_index: int, output_dir: str = "temp") -> str:
    filepath = os.path.join(output_dir, f"scene_{scene_index}.png")
    print(f"  🎨 Generating image for scene {scene_index + 1}...")

    try:
        model = load_model()
        result = model(
            prompt + ", cinematic, 4k, detailed, beautiful",
            height=512,
            width=512,
            num_inference_steps=25,
        )
        img = result.images[0]
        img = img.resize((1280, 720))
        img.save(filepath)
        print(f"  ✅ Saved: {filepath}")
        return filepath

    except Exception as e:
        print(f"  ⚠️ Image gen failed: {e}")
        img = Image.new('RGB', (1280, 720), color=(20, 20, 40))
        img.save(filepath)
        return filepath