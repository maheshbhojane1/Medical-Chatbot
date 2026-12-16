# Step 1 - record audio from microphone

# dependencies: ffmpg, portaudio, pyaudio

import logging 
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO