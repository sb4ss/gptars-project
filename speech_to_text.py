import sounddevice as sd
import numpy as np
import whisper
import text_to_speech
import asyncio

model = whisper.load_model("medium") #tamaño del modelo -> "tiny", "small", "medium" o "large" 

samplerate = 16000
silence_threshold = 0.01
silence_duration = 2  # segundos
chunk_duration = 0.5  # tamaño de bloque

print("Habla... (se detiene con 2s de silencio)")

audio_chunks = []
silent_chunks = 0

while True:
    chunk = sd.rec(int(chunk_duration * samplerate),
                   samplerate=samplerate,
                   channels=1,
                   dtype="float32")
    sd.wait()

    chunk = np.squeeze(chunk)
    volume = np.sqrt(np.mean(chunk**2))

    audio_chunks.append(chunk)

    if volume < silence_threshold:
        silent_chunks += 1
    else:
        silent_chunks = 0

    if silent_chunks * chunk_duration >= silence_duration:
        break

audio = np.concatenate(audio_chunks)

print("Procesando...")
result = model.transcribe(audio, fp16=False)

       

print("Texto detectado:", result["text"])
asyncio.run(text_to_speech.speak(result["text"]))