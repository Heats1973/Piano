import pygame
from pygame import mixer

def load_sounds(keys):
    sounds = {}
    for key, filename in keys.items():
        sounds[key] = pygame.mixer.Sound(f"assets/sounds{filename}")
    return sounds
