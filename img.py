from google import genai
from google.genai import types
from PIL import Image
from gemini_api_key import API_KEY
import json

def build_prompt(json_path="prompt.json"):
    with open(json_path, "r") as f:
        data = json.load(f)
    prompt = data
    return prompt

prompt = build_prompt()

def adjsutments(json_path="instructions.json"):
    with open(json_path, "r") as f:
        data = json.load(f)
    prompt = data
    return prompt

prompt = build_prompt()
adjustment = adjsutments()
print(adjustment, "\nChange the camera lense to be 100mm, here is the json that needs to be adjusted:", prompt)

"""
client = genai.Client(api_key=API_KEY)

prompt = (
    "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"
)

response = client.models.generate_content(
    model="gemini-2.5-flash-image",
    contents=[prompt],
)
for part in response.parts:
    if part.text is not None:
        print(part.text)
    elif part.inline_data is not None:
        image = part.as_image()
        image.save("generated_image.png")
"""