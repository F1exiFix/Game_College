import sys
import Assets
from Settings import *
from pygame import font

font = pygame.font.SysFont('Courier New',18)

def help():

	info = open("info.txt", "r", encoding="utf-8")
	lines = info.readlines()
	info.close()

	x = WIDTH
	y = HEIGHT
	
	screen.blit(Assets.image_screen_help, [x, y])

	for i in range(len(lines)):
		line = lines[i]
		lineLength = len(line) - 1
		line = line[0:lineLength]
		text = font.render(line, 1, [234,222,233])
		screen.blit(text, [x, y])
		y += 22

	running = True
	while running:
		pygame.display.flip()
		for event in pygame.event.get():
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_ESCAPE:
					screen.fill([0,0,0])
					running = False