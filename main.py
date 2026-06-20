from pydub import AudioSegment
import numpy as np
import sounddevice as sd

FILE_PATH = r"C:\Users\pupi1\Music\VGM\chill\1-40. Olympus Coliseum.mp3"

def load_audio(filepath):
    audio = AudioSegment.from_mp3(filepath)
    samples = np.array(audio.get_array_of_samples())

    #if stereo, reshape to 2D array
    if audio.channels==2:
        samples = samples.reshape((-1,2))
    return samples, audio.frame_rate

def main():
    print("Loading audio...")
    samples, samplerate = load_audio(FILE_PATH)
    print("Playing audio...")
    sd.play(samples, samplerate)
    sd.wait()
    print("Playback finished.")

    print("Starting sample segment...")
    start = 10
    end = 20
    start_sample = start*samplerate
    end_sample = end*samplerate
    segment = samples[start_sample:end_sample]
    print("Playing segment...")
    sd.play(segment, samplerate)
    sd.wait()
    print("Segment finished.")
if __name__ == "__main__":
    main()