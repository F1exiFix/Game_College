import sys
import Assets,Player
from Settings import *
from pygame import font
import pickle

font = pygame.font.SysFont('Courier New',25)
font0 = pygame.font.SysFont('Courier New',14)

def achievements():

	file_achievements = open("achievements.pkl", "rb")
	Acheieve_list = pickle.load(file_achievements)
	file_achievements.close()

	if Acheieve_list[0] == 1:
		Color1 = [242,188,82]
	else:
		Color1 = [234,222,233]
	
	if Acheieve_list[1] == 1:
		Color2 = [242,188,82]
	else:
		Color2 = [234,222,233]
	
	if Acheieve_list[2] == 1:
		Color3 = [242,188,82]
	else:
		Color3 = [234,222,233]
	
	running = True
	while running:
		screen.fill([0,0,0])
		
		text = font.render("Пройти игру", 1, Color1)
		text1 = font.render("Ни разу не использовать бонусы", 1, Color2)
		text2 = font.render("Ни разу не получить урон", 1, Color3)
		text0 = font0.render("Нажми |Backspace| чтобы стереть прогресс", 1, [234,222,233])
		screen.blit(text, [WIDTH, HEIGHT + 183])
		screen.blit(text1, [WIDTH, HEIGHT + 35 + 183])
		screen.blit(text2, [WIDTH, HEIGHT + 70 + 183])
		screen.blit(text0, [WIDTH + 64, HEIGHT + 512 - 25])

		for event in pygame.event.get():
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_ESCAPE:
					screen.fill([0,0,0])
					running = False
				elif event.key == pygame.K_BACKSPACE:
					Acheieve_list = [0,0,0]
					achievements_file = open("achievements.pkl", "wb")
					pickle.dump(Acheieve_list,achievements_file)
					achievements_file.close()
					running = False
		pygame.display.flip()