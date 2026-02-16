import asyncio
import edge_tts
import os

async def speak(text):
    communicate = edge_tts.Communicate(
        text,
        voice="es-ES-AlvaroNeural"  # voz masculina española
    )
    await communicate.save("response.mp3")

    os.system("start response.mp3")  # Windows




