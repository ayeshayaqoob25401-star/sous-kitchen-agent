import whisper
from groq import Groq
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()

# Create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Load Whisper
print("Loading Whisper...")
model = whisper.load_model("base")

# Transcribe the audio
print("Transcribing audio...")
result = model.transcribe("audio.opus.mp4")

# Get the spoken text
user_text = result["text"]

print("\n🎤 You said:")
print(user_text)

# Send the transcription to Sous
print("\n🤖 Sous is thinking...")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": (
                "You are Sous, a helpful kitchen assistant. "
                "Help users with recipes, ingredients, cooking techniques, "
                "meal planning, and food-related questions."
            )
        },
        {
            "role": "user",
            "content": user_text
        }
    ]
)

# Get Sous's answer
answer = response.choices[0].message.content

print("\n🍳 Sous:")
print(answer)