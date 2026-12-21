import pygame, sys
from pygame.color import THECOLORS
from pygame import font
pygame.init()

pygame.display.set_caption("Galactic_War")
def zastavka1():
    pygame.mixer.init()
    pygame.mixer.music.load("myz.mp3")
    pygame.mixer.music.play()
    font = pygame.font.Font(None, 45)
    text = font.render("Galagtic_War",True, THECOLORS ["blue"])
    screen = pygame.display.set_mode([800, 600])
    background = pygame.Surface(screen.get_size())
    background.fill([0,0,0])
    background = pygame.image.load('zastavka2.jpg').convert()
    screen.blit(background, (0, 0))
    screen.blit(text, [130, 50])
    font = pygame.font.Font(None, 25)
    text = font.render("Нажми на кнопку",True, THECOLORS ["blue"])
    screen.blit(text, [350, 550])
    pygame.display.flip()
    running=True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                running = False