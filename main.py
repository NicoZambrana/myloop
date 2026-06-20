from pydub import AudioSegment
import numpy as np
from audio_player import AudioPlayer
FILE_PATH = r"C:\Users\pupi1\Music\VGM\chill\1-40. Olympus Coliseum.mp3"

def load_audio(filepath):
    audio = AudioSegment.from_mp3(filepath)
    samples = np.array(audio.get_array_of_samples())

    #if stereo, reshape to 2D array
    if audio.channels==2:
        samples = samples.reshape((-1,2))
    # Convertir a float32
    samples = samples.astype(np.float32)

    # Normalizar
    samples /= 32768.0
    return samples, audio.frame_rate

def main():
    print("Loading audio...")
    samples, samplerate = load_audio(FILE_PATH)
    player = AudioPlayer(samples,samplerate)
    while True:
        command = input("\nplay | pause | resume | stop | exit\n>")
        if command == "play":
            player.play()
        elif command == "pause":
            player.pause()
        elif command == "resume":
            player.resume()
        elif command == "stop":
            player.stop()
        elif command == "exit":
            player.close()
            break

if __name__ == "__main__":
    main()