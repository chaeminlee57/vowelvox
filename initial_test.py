import numpy as np
import sounddevice as sd

SAMPLE_RATE = 44100
duration = 2.0 # 2 seconds

t = np.linspace(0, duration, int(SAMPLE_RATE * duration))
wave = np.sin(2 * np.pi * 440 * t)

sd.play(wave.astype(np.float32), SAMPLE_RATE)
sd.wait()