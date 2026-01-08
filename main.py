from elevenlabs.client import ElevenLabs
from elevenlabs import VoiceSettings
from elevenlabs.play import play
import json
from tkinter import Tk
from tkinter.filedialog import askopenfilename
from pypdf import PdfReader


# play(audio)

def text_to_speech_file(text, file_name):

    response = client.text_to_speech.convert(
        voice_id="pNInz6obpgDQGcFmaJgB",

        output_format="mp3_44100_128",

        text=text,

        model_id="eleven_turbo_v2_5",

        voice_settings=VoiceSettings(
            stability=0.0,
            similarity_boost=1.0,
            style=0.0,
            use_speaker_boost=True,
            speed=1.0,

        )
    )

    save_file_path = f"{file_name}.mp3"

    with open(save_file_path, "wb") as f:
        for chunk in response:
            if chunk:
                f.write(chunk)

    print(f"{save_file_path}: A new audio file was saved successfully!")

    return save_file_path

def extract_text_from_pdf(pdf_path):
    reader = PdfReader(pdf_path)
    full_text = ""
    
    for page in reader.pages:
        full_text += page.extract_text() or ""
        
    return full_text

Tk().withdraw()

file_path = askopenfilename(filetypes=[("PDF files", "*.pdf")])
extracted_data = extract_text_from_pdf(file_path)
file_name = file_path.split('/')[-1].replace(".pdf", "")
# print(file_name)
# print(extracted_data)

with open(file="sensitive_data.json") as f:
    api_key = json.load(f)["elevenlabs"]["api-key"]

client = ElevenLabs(api_key=api_key)

text_to_speech_file(extracted_data, file_name)

