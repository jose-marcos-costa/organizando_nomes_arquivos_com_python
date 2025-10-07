
from pygame import mixer
import os

mixer.init()
mixer.music.load("song.mp3")
mixer.music.set_volume(0.7)

while True:
    print("Aperte 'p' para pausar e 'r' para reiniciar a música.")
    print("Aperte 'e' para sair do programa.\n")
    key = input('Opção: ')

    if key == 'p':
        mixer.music.pause()

    elif key == 'r':
        mixer.music.play()

    elif key == 'e':
        mixer.music.stop()
        break




