import sounddevice as sd
import numpy as np
import speech_recognition as sr

recognizer = sr.Recognizer()

def get_voice_input(prompt="Speak now..."):
    print(prompt)
    duration = 5
    samplerate = 16000
    print(f"🎤 Listening for {duration} seconds...")

    recording = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()

    audio_data = sr.AudioData(recording.tobytes(), samplerate, 2)

    try:
        text = recognizer.recognize_whisper(audio_data, model="base")
        print(f"🗣 You said: {text}")
        return text
    except Exception as e:
        print(f"⚠️ Error: {e}")
        return ""

if __name__ == "__main__":
    get_voice_input()


#pip install soundfile
# pip install openai-whisper

