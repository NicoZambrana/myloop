from pydub import AudioSegment
import pygame

pygame.mixer.init()
audio = AudioSegment.from_mp3("C:\\Users\\pupi1\\Music\\VGM\\chill\\1-40. Olympus Coliseum.mp3")
audio.export("C:\\Users\\pupi1\\Music\\VGM\\chill\\1-40. Olympus Coliseum.wav", format="wav")
pygame.mixer.music.load("C:\\Users\\pupi1\\Music\\VGM\\chill\\1-40. Olympus Coliseum.wav")
pygame.mixer.music.play()
input("Press Enter to stop playback...")