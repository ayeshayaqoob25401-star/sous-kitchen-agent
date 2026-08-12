

from groq import Groq
from dotenv import load_dotenv
import os
import base64

# Load API key
load_dotenv()

# Create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")


# Image to analyze
image_path = "food,jpg.jpeg"

# Convert image to Base64
base64_image = encode_image(image_path)

# Ask Sous to understand the image
response = client.chat.completions.create(
    model="qwen/qwen3.6-27b",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        "You are Sous, a helpful kitchen assistant. "
                        "Look at this image and identify the food or ingredients "
                        "you can see. Then give useful cooking suggestions."
                    ),
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{base64_image}"
                    },
                },
            ],
        }
    ],
)

print("\n🖼️ Sous's image analysis:")
print(response.choices[0].message.content)