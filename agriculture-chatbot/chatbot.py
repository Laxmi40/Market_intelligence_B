
import os
from groq import Groq
from dotenv import load_dotenv

# Load API key
load_dotenv()

APIkey = os.getenv("GROQ_API_KEY")

if not APIkey:
    raise ValueError(
        "GROQ_API_KEY was not found. Check your .env file."
    )

# Connect to Groq
client = Groq(api_key=APIkey)

# Ask the user
x = input("YOU: ")

# Send question to AI
output = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": (
                "You are an agricultural expert. "
                "Give short, simple and practical answers."
            )
        },
        {
            "role": "user",
            "content": x
        }
    ]
)

# Display response
print(
    "AGRICULTURE AI:",
    output.choices[0].message.content
)