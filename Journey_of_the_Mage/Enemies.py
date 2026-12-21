import Assets
from Settings import *
import Player

time_summon_previous = pygame.time.get_ticks()
time_bullet_previous = pygame.time.get_ticks()

def boss_params():
	global boss_x,boss_y,boss_bullets,boss_bullets_deleted,boss_hp,boss_hp_bar_width
	boss_x = WIDTH + screenX // 2 - 16
	boss_y = HEIGHT + screenY // 2 - 16 - 160

	boss_bullets = []
	boss_bullets_deleted = []

	boss_hp = 512
	boss_hp_bar_width = 512

def mushroom(screen,count,enemy):
	screen.blit(Assets.image_enemy_mushroom[count // 15], (enemy))

def butterfly(screen,count,enemy):
	screen.blit(Assets.image_enemy_butterfly[count // 15], (enemy))

def goblin(screen,count,enemy):
	screen.blit(Assets.image_enemy_goblin[count // 15], (enemy))

def ogre(screen,count,enemy):
	screen.blit(Assets.image_enemy_ogre[count // 15], (enemy))

def demon(screen,count,enemy):
	screen.blit(Assets.image_enemy_imp[count // 15], (enemy))

def boss(screen,count):
	screen.blit(Assets.image_boss[count // 15], (boss_x,boss_y))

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

def boss_chase():
	global boss_x
	if boss_x < Player.x:
		boss_x += 1
	if boss_x > Player.x:
		boss_x -= 1

def boss_attack(rect_player):
	global boss_bullets,boss_bullets_deleted,time_bullet_previous,time_summon_previous
	time_bullet_current = pygame.time.get_ticks()
	if time_bullet_current - time_bullet_previous > 600:
		time_bullet_previous = time_bullet_current
		boss_bullets.append([boss_x + 16,boss_y + 48])
	
	boss_bullets_deleted = boss_bullets
	for boss_bullet in boss_bullets:
		boss_bullet[1] += 3
		Player.screen.blit(Assets.image_boss_bullet, pygame.Rect(boss_bullet[0],boss_bullet[1],8,8))
		if rect_player.colliderect(pygame.Rect(boss_bullet[0],boss_bullet[1],8,8)):
			Assets.sound_death.play()
			boss_bullets = []
			boss_bullets_deleted = []
			Player.achievement_2 = 0
			Player.hp -= 1
			Player.params()
		if boss_bullet[1] >= Player.HEIGHT + Player.screenY - 10:
			boss_bullets_deleted.remove(boss_bullet)
	boss_bullets = boss_bullets_deleted

	time_summon_current = pygame.time.get_ticks()
	if time_summon_current - time_summon_previous > 8000:
		time_summon_previous = time_summon_current
		Player.enemies.append([boss_x + 32,boss_y,6,4])
		Player.enemies.append([boss_x - 32,boss_y,6,4])
		Player.enemies.append([boss_x,boss_y - 32,6,4])
		Player.enemies.append([boss_x,boss_y + 32,6,4])