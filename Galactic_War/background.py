import pygame, random

WHITE = [255,255,255]
xmax = 480
ymax = 640
screen = pygame.display.set_mode([xmax,ymax])
n = 80
x = [ ]
y = [ ]
dy = [ ]
def bg():
        global x,y,dy,font,text
        for j in range(n):
                x += [random.randint(0,xmax)]
                y += [random.randint(0,ymax)]
                dy += [random.randint(5,15)]
        font = pygame.font.Font(None,10)
        text = font.render(".",True,(WHITE))
def bgg():
	for j in range(n):
		y[j] = y[j]+dy[j]
		screen.blit(text,[x[j],y[j]])
		if y[j] >= ymax:
			y[j] = 0
			x[j] = random.randint(0,xmax)
