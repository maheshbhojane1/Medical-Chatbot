# Step 1 - Create api 

# Step 2 - Create client and send request
from deepgram import DeepgramClient
import os
from dotenv import load_dotenv

load_dotenv()

text = 'Hi my name is AI with Mahesh, who are you? i am very happy'
api_key = os.environ.get('DEEPGRAM_API_KEY')
deepgram = DeepgramClient(api_key=api_key)

audio = deepgram.speak.v1.audio.generate(
    text= text,
    model='aura-2-thalia-en',
    encoding='mp3',
)


# Step 3 - Save audio
from pathlib import Path

audio_file = 'test-output.mp3'
audio_path = Path(__file__).with_name(audio_file)
with audio_path.open('wb') as file:
    for chunk in audio:
        file.write(chunk)


# Step 4 - Play audio
import platform
import subprocess

system_name = platform.system()

if system_name == "Darwin":  # macOS
    subprocess.run(['afplay', str(audio_path)])
elif system_name == "Windows":  # Capital 'W'
    os.startfile(str(audio_path))
else:  # Linux
    subprocess.run(['xdg-open', str(audio_path)])
