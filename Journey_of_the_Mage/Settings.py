import pygame
from os import path
pygame.init()

pygame.display.set_caption("Journey of the Mage")
screenX = 512
screenY = 512
screen = pygame.display.set_mode((0,0),pygame.FULLSCREEN)
screenWH = pygame.display.Info()
WIDTH = (screenWH.current_w - screenX) // 2
HEIGHT = (screenWH.current_h - screenY) // 2
FPS = 60
clock = pygame.time.Clock()