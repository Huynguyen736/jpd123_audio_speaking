import random
from gtts import gTTS
import pygame
import tempfile
import os
import time


with open("sentences.txt", "r", encoding="utf-8") as f:
    sentences = [line.strip() for line in f if line.strip()]
random.shuffle(sentences)
pygame.mixer.init()

for sentence in sentences:

    tts = gTTS(text=sentence, lang="ja")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
        temp_path = fp.name
        tts.save(temp_path)

    pygame.mixer.music.load(temp_path)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    choose = input("Press 1 to listen again, 2 to show sentence, 3 to continue: ")

    while choose != "3":
        if choose == "1":
            pygame.mixer.music.load(temp_path)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                time.sleep(0.1)
        elif choose == "2":   
            print("Sentence:", sentence)
        else:
            break
        choose = input("Press 1 to listen again, 2 to show sentence, 3 to continue: ")
print("END")