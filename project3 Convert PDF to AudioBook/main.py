import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.play import play
import pdfplumber

text_arr = []

current_path = os.path.dirname(__file__)
with pdfplumber.open(current_path + "\\pain_management.pdf") as pdf:
    chrs = pdf.chars
    for dic in chrs:
        text_arr.append(dic['text'])
pdf_text = ''.join(text_arr)

load_dotenv()

elevenlabs = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY"),
)

audio = elevenlabs.text_to_speech.convert(
    text=pdf_text,
    voice_id="JBFqnCBsd6RMkjVDRZzb",  # "George" - browse voices at elevenlabs.io/app/voice-library
    model_id="eleven_v4",
    output_format="mp3_44100_128",
)

play(audio)
