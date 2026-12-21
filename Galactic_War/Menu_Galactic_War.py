import pygame, sys, random, ZASTAVKA, time
import pickle
from pygame.color import THECOLORS
from pygame import font
pygame.init()

ZASTAVKA.zastavka1()

pygame.display.set_caption("Galactic_War")
screen = pygame.display.set_mode([400, 600])
background = pygame.Surface(screen.get_size())
top=[60,210,360,510]; left=100; width=200; height=80
menu_text=["Play", "Help","Exit"]
color = THECOLORS["blue"]
font = pygame.font.Font(None, 40)
line_width = 0
running=True
while running:
    background.fill([0,0,0])
    background = pygame.image.load('zastavka_menu.jpg').convert()
    for i in range(0,3):#рисуем пункты меню
        pygame.draw.rect(background, color, [left, top[i], width, height], line_width)
        text = font.render(menu_text[i],1, THECOLORS ["white"])
        background.blit(text, [left+50, top[i]+30] )
    text = font.render("Menu",1, THECOLORS ["blue"])
    background.blit(text, [150,10] )
    screen.blit(background, (0, 0))
    pygame.display.flip()
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            (x,y)=pygame.mouse.get_pos()#координаты курсора мыши
            for i in range (0,4):
                if x>left and x<left+width and y>top[i] and y<top[i]+height:
                    #break
                    if i==1:
                        import HELP
                        HELP.myhelp() #помощь
                        break
                    if i==2:
                        running = False #выход
                        break
                    if i==0: 
                        import Galactic_War #игра
                        Galactic_War.pygame()
                        break
