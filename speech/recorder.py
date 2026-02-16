import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav

DURATION = 5
SAMPLE_RATE = 16000

def record_audio(output_file="input.wav"):
    print("🎤 Listening... Speak now.")
    recording = sd.rec(int(DURATION * SAMPLE_RATE),
                       samplerate=SAMPLE_RATE,
                       channels=1,
                       dtype='int16')
    sd.wait()
    wav.write(output_file, SAMPLE_RATE, recording)
    print("✅ Recording saved.")
    return output_file
