import base64
import os
from dotenv import load_dotenv
from groq import Groq


folder = os.path.dirname(__file__)
env_path = os.path.join(folder, '.env')
load_dotenv(env_path)


api_key = os.environ['GROQ_API_KEY']

if not api_key:
    raise ValueError("Missing api in .env")


image_path = os.path.join(folder, 'sample.jpg')
with open(image_path, 'rb') as file:
    image_data = base64.b64encode(file.read()).decode('utf-8')


client = Groq(api_key=api_key)

response = client.chat.completions.create(
    model=os.environ.get("GROQ_MODEL", "qwen/qwen3.8-27b"),
    max_completion_tokens=1000,
    messages=[
        {
            "role": "system",
            "content": "You are a helpful AI skin care and dermatology assistant."
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "What do you see in this image?"
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}"
                    },
                },
            ],
        },
    ],
)




print(response.choices[0].message.content)