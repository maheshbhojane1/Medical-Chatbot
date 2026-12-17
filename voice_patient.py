import logging 
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO
import imageio_ffmpeg
AudioSegment.converter = imageio_ffmpeg.get_ffmpeg_exe()


logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def record_audio(file_path, timeout=20, phrase_time_limit=None):
    """
    simplified function to record audio from the microphone and save it as a MP3 file.

    Args:
    file_path (str): Path to save the recorded audio file.
    timeout (int): Maximum time to wait for a phrase to start (in seconds).
    phrase_time_lfimit (int): Maximum time for the phrase to be recorded (in seconds)
    
    """


    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        logging.info("Adjusting for ambient noise...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        logging.info('Start speaking now...')

        # Record audio
        audio_data = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
        logging.info("Recording compete.")

        # Convert Recorded audio to MP3 file
        wav_data = audio_data.get_wav_data()
        audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
        audio_segment.export(file_path, format='mp3', bitrate= '128k')


        logging.info(f'Audio saved to {file_path}')

audio_filepath = 'patient_voice_test.mp3'
if __name__ == "__main__":
    record_audio(audio_filepath, timeout=20, phrase_time_limit=10)
# record_audio(audio_filepath, timeout=20, phrase_time_limit=10)

    
# Convert audio to text

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def transcribe_patient_voice(audio_filepath: str) -> str:
    """Transcribe an audio file using Groq Whisper."""
    groq_api_key = os.environ.get("GROQ_API_KEY")
    client = Groq(api_key=groq_api_key)

    with open(audio_filepath, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            file=audio_file,
            model=os.environ.get("WHISPER_MODEL", "whisper-large-v3"),
        )

    return transcription.text


if __name__ == "__main__":
    test_audio = "patient_voice_test.mp3"
    record_audio(test_audio, timeout=20, phrase_time_limit=10)
    print(transcribe_patient_voice(test_audio))
