import sounddevice as sd
import numpy as np
import tempfile
import wave
from openai import OpenAI
import os

client = OpenAI(api_key="")

samplerate = 16000
duration = 5

# -----------------------
# GRABAR AUDIO
# -----------------------
print("Habla...")
audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1)
sd.wait()

audio = np.squeeze(audio)

# Guardar temporal WAV
with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
    with wave.open(f.name, "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(samplerate)
        wf.writeframes((audio * 32767).astype(np.int16).tobytes())

    audio_path = f.name

# -----------------------
# STT
# -----------------------
with open(audio_path, "rb") as audio_file:
    transcript = client.audio.transcriptions.create(
        model="gpt-4o-mini-transcribe",
        file=audio_file
    )

texto = transcript.text
print("Tú:", texto)

# -----------------------
# CHAT
# -----------------------
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "Eres GPTARS, un asistente futurista eficiente."},
        {"role": "user", "content": texto}
    ]
)

respuesta = response.choices[0].message.content
print("GPTARS:", respuesta)

# -----------------------
# TTS
# -----------------------
speech = client.audio.speech.create(
    model="gpt-4o-mini-tts",
    voice="alloy",
    input=respuesta
)

with open("respuesta.mp3", "wb") as f:
    f.write(speech.content)

os.system("start respuesta.mp3")
