import Assets
from Settings import *
import Player

time_summon_previous = pygame.time.get_ticks()
time_bullet_previous = pygame.time.get_ticks()


def mushroom(screen,count,enemy):
	screen.blit(Assets.image_enemy_mushroom[count // 15], (enemy))

def butterfly(screen,count,enemy):
	screen.blit(Assets.image_enemy_butterfly[count // 15], (enemy))

def chase(elem):
	if elem[3] == 4:
		if elem[0] < Player.x:
			elem[0] += 2
		if elem[0] > Player.x:
			elem[0] -= 2
		if elem[1] < Player.y:
			elem[1] += 2
		if elem[1] > Player.y:
			elem[1] -= 2
	else:
		if elem[0] < Player.x:
			elem[0] += 1
		if elem[0] > Player.x:
			elem[0] -= 1
		if elem[1] < Player.y:
			elem[1] += 1
		if elem[1] > Player.y:
			elem[1] -= 1
	return elem

def collision(elem,elem2):
	if elem[0] < elem2[0]:
		elem[0] -= 1
		if elem[1] < Player.y:
			elem[1] += 1
	if elem[0] > elem2[0]:
		elem[0] += 1
		if elem[1] > Player.y:
			elem[1] -= 1
	if elem[1] < elem2[1]:
		elem[1] -= 1
		if elem[0] < Player.x:
			elem[0] += 1
	if elem[1] > elem2[1]:
		elem[1] += 1
		if elem[0] < Player.x:
			elem[0] -= 1
	return elem
