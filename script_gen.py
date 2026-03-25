import ollama
import json
import re

def generate_script(user_prompt: str) -> dict:
    system_prompt = """You are a professional video script writer.
Given a topic, create a structured video script.
Return ONLY valid JSON (no markdown, no explanation, no extra text) in this exact format:
{
  "title": "video title here",
  "scenes": [
    {
      "scene_text": "narration text spoken in this scene",
      "image_prompt": "detailed visual description for image generation",
      "duration_sec": 5
    }
  ]
}
Rules:
- Create exactly 4 scenes
- Keep each scene_text under 30 words
- No special characters or apostrophes in text
- No newlines inside strings
- Return ONLY the JSON, nothing else"""

    for attempt in range(3):
        try:
            response = ollama.chat(
                model='llama3.2',
                messages=[
                    {'role': 'system', 'content': system_prompt},
                    {'role': 'user', 'content': f"Create a video about: {user_prompt}"}
                ]
            )

            raw = response['message']['content']

            clean = re.sub(r'```json|```', '', raw).strip()

            match = re.search(r'\{.*\}', clean, re.DOTALL)
            if match:
                clean = match.group()

            clean = re.sub(r',\s*}', '}', clean)   
            clean = re.sub(r',\s*]', ']', clean)   
            clean = re.sub(r'\n', ' ', clean)       
            clean = re.sub(r'\t', ' ', clean)       

            return json.loads(clean)

        except json.JSONDecodeError as e:
            print(f"  ⚠️ JSON parse failed (attempt {attempt+1}/3): {e}")
            if attempt == 2:
                print("  🔄 Using fallback script...")
                return {
                    "title": user_prompt.title(),
                    "scenes": [
                        {
                            "scene_text": f"Welcome to this video about {user_prompt}.",
                            "image_prompt": f"cinematic scene about {user_prompt}, beautiful, detailed",
                            "duration_sec": 5
                        },
                        {
                            "scene_text": f"Let us explore the fascinating world of {user_prompt}.",
                            "image_prompt": f"dramatic wide shot of {user_prompt}, cinematic lighting",
                            "duration_sec": 5
                        },
                        {
                            "scene_text": f"There is so much to discover about {user_prompt}.",
                            "image_prompt": f"close up detailed view of {user_prompt}, 4k, beautiful",
                            "duration_sec": 5
                        },
                        {
                            "scene_text": f"Thank you for watching this video about {user_prompt}.",
                            "image_prompt": f"beautiful ending scene related to {user_prompt}, cinematic",
                            "duration_sec": 5
                        }
                    ]
                }