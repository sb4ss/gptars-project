import sounddevice as sd
import numpy as np
import whisper

# Cargar modelo
model = whisper.load_model("base")

samplerate = 16000
duration = 5  # segundos

print("Habla ahora...")
audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype="float32")
sd.wait()

audio = np.squeeze(audio)

result = model.transcribe(audio)
print("Texto detectado:", result["text"])
