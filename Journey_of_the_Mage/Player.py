import random
import Assets, Enemies
from Settings import *

previous_time = pygame.time.get_ticks()

rect_left = pygame.Rect(WIDTH,HEIGHT + 192,32,128)
rect_right = pygame.Rect(WIDTH + screenX - 32,HEIGHT + 192,32,128)
rect_up = pygame.Rect(WIDTH + 192,HEIGHT,128,32)
rect_down = pygame.Rect(WIDTH + 192,HEIGHT + screenY - 32,128,32)
hp = 3
achievement_0 = 0
achievement_1 = 1
achievement_2 = 1

def params():
	global x,y,hp,speed,left,right,back,forward,inventory,bullets,deleted_bullets,bullet_step,bullet_delay,boosters,booster_time_player_speed,booster_time_bullet_three,booster_time_bullet_speed,booster_time_enemies_stop,booster_player_speed,booster_bullet_three,booster_bullet_speed,booster_kill_all,booster_enemies_stop,level_time,level_time_bar_width,enemies,deleted_enemies
	
	x = WIDTH + screenX // 2 - 16
	y = HEIGHT + screenY // 2 - 16
	left = right = back = forward = False
	inventory = 0
	speed = 2

	bullets = []
	deleted_bullets = []
	bullet_step = 3
	bullet_delay = 550

	boosters = []
	booster_time_player_speed = 0
	booster_time_bullet_three = 0
	booster_time_bullet_speed = 0
	booster_time_enemies_stop = 0
	booster_player_speed = 0
	booster_bullet_three = 0
	booster_bullet_speed = 0
	booster_kill_all = 0
	booster_enemies_stop = 0

	level_time = 0
	level_time_bar_width = 489

	enemies = []
	deleted_enemies = []

def animation(count):
	global x,y,left,forward,right,back
	if left:
		screen.blit(Assets.image_player_left[count // 15], (x,y))
	elif right:
		screen.blit(Assets.image_player_right[count // 15], (x,y))
	elif back:
		screen.blit(Assets.image_player_back[count // 15], (x,y))
	elif forward:
		screen.blit(Assets.image_player_forward[count // 15], (x,y))
	else:
		screen.blit(Assets.image_player_forward[count // 15], (x,y))

def controls():
	global x,y,left,right,forward,back,keystate,deleted_bullets,bullets,previous_time

	keystate = pygame.key.get_pressed()

	if keystate[pygame.K_a] == keystate[pygame.K_d] == keystate[pygame.K_w] == keystate[pygame.K_s] == keystate[pygame.K_LEFT] == keystate[pygame.K_RIGHT] == keystate[pygame.K_UP] == keystate[pygame.K_DOWN] == False: 
		left = right = back = forward = False

	if keystate[pygame.K_a] and x > WIDTH + 32:
		left = True; right = back = forward = False
		x -= speed

	if keystate[pygame.K_d] and x < WIDTH + screenX - 64:
		right = True; left = back = forward = False
		x += speed

	if keystate[pygame.K_w] and y > HEIGHT + 32:
		back = True; left = right = forward = False
		y -= speed
		
	if keystate[pygame.K_s] and y < HEIGHT + screenY - 64:
		forward = True; left = right = back = False
		y += speed

	if keystate[pygame.K_UP] and keystate[pygame.K_LEFT] == keystate[pygame.K_RIGHT] == keystate[pygame.K_DOWN] == False:
		back = True; left = right = forward = False
		current_time = pygame.time.get_ticks()
		if current_time - previous_time > bullet_delay:
			previous_time = current_time
			Assets.sound_hit.play()
			if booster_bullet_three == 0:
				bullets.append([x + 12,y - 16,0])
			else:
				bullets.append([x + 34,y ,0])
				bullets.append([x + 12,y - 16,0])
				bullets.append([x - 10,y,0])
			
	if keystate[pygame.K_DOWN] and keystate[pygame.K_LEFT] == keystate[pygame.K_RIGHT] == keystate[pygame.K_UP] == False:
		forward = True; left = right = back = False
		current_time = pygame.time.get_ticks()
		if current_time - previous_time > bullet_delay:
			previous_time = current_time
			Assets.sound_hit.play()
			if booster_bullet_three == 0:
				bullets.append([x + 12,y + 32,1])
			else:
				bullets.append([x + 34,y + 16 ,1])
				bullets.append([x + 12,y + 32,1])
				bullets.append([x - 10,y + 16,1])

	if keystate[pygame.K_LEFT] and keystate[pygame.K_RIGHT] == keystate[pygame.K_DOWN] == keystate[pygame.K_UP] == False:
		left = True; right = back = forward = False
		current_time = pygame.time.get_ticks()
		if current_time - previous_time > bullet_delay:
			previous_time = current_time
			Assets.sound_hit.play()
			if booster_bullet_three == 0:
				bullets.append([x - 16,y + 12,3])
			else:
				bullets.append([x,y + 34,3])
				bullets.append([x - 16,y + 12,3])
				bullets.append([x,y - 10,3])
	
	if keystate[pygame.K_RIGHT] and keystate[pygame.K_LEFT] == keystate[pygame.K_DOWN] == keystate[pygame.K_UP] == False:
		right = True; left = back = forward = False
		current_time = pygame.time.get_ticks()
		if current_time - previous_time > bullet_delay:
			previous_time = current_time
			Assets.sound_hit.play()
			if booster_bullet_three == 0:
				bullets.append([x + 32,y + 12,4])
			else:
				bullets.append([x + 16,y + 34,4])
				bullets.append([x + 32,y + 12,4])
				bullets.append([x + 16,y - 10,4])

def bulletz():
	global bullets, deleted_bullets, bullet
	deleted_bullets = bullets
	for bullet in bullets:
		if bullet[2] == 0:
			bullet[1] -= bullet_step
		if bullet[2] == 1:
			bullet[1] += bullet_step
		if bullet[2] == 3:
			bullet[0] -= bullet_step
		if bullet[2] == 4:
			bullet[0] += bullet_step
		screen.blit(Assets.image_player_bullet, pygame.Rect(bullet[0],bullet[1],8,8))
		if bullet[1] <= HEIGHT + 2 or bullet[1] >= HEIGHT + screenY - 10 or bullet[0] <= WIDTH + 2 or bullet[0] >= WIDTH + screenX - 10:
			deleted_bullets.remove(bullet)
	bullets = deleted_bullets

def collidebullet(enemy,elem,rect_player):
	global bullets,deleted_bullets,bullet,boosters
	for bullet in bullets:
		if enemy.colliderect(pygame.Rect(bullet[0],bullet[1],8,8)):
			deleted_bullets.remove(bullet)
			Assets.sound_shot.play()
			if elem[3] <= 2 and elem[3] != 0:
				elem[3] -= 1
			if elem[3] == 0 or elem[3] == 3 or elem[3] == 4 or elem[3] == 5:
				deleted_enemies.remove(elem)
				chance = random.randint(0,5)
				if chance == random.randint(0,5):
					boosters.append(elem)
	return enemy,elem

def collideboss(rect_boss):
	global bullets,deleted_bullets,bullet
	for bullet in bullets:
		if rect_boss.colliderect(pygame.Rect(bullet[0],bullet[1],8,8)):
			Assets.sound_shot.play()
			Enemies.boss_hp -= 16
			Enemies.boss_hp_bar_width -= 16
			deleted_bullets.remove(bullet)
			if Enemies.boss_hp - 16 < 0:
				Assets.sound_splash_screen.play() 

def boosterz(rect_player,deleted_enemies):
	global boosters,hp,speed,booster_player_speed,booster_time_player_speed,booster_time_bullet_three,booster_bullet_three,booster_enemies_stop,booster_time_enemies_stop,inventory,bullet_delay,booster_bullet_speed,booster_time_bullet_speed,booster_kill_all,achievement_1
	for booster in boosters:
		if booster[2] == 0:
			screen.blit(Assets.image_booster_hp,(booster[0],booster[1],18,18))
		if booster[2] == 1:
			screen.blit(Assets.image_booster_coffee,(booster[0],booster[1],18,18))
		if booster[2] == 2:
			screen.blit(Assets.image_booster_star,(booster[0],booster[1],18,18))
		if booster[2] == 3:
			screen.blit(Assets.image_booster_skull,(booster[0],booster[1],18,18))
		if booster[2] == 4:
			screen.blit(Assets.image_booster_clock,(booster[0],booster[1],18,18))
		if booster[2] == 5:
			screen.blit(Assets.image_booster_arrow,(booster[0],booster[1],18,18))
		rect_booster = pygame.Rect(booster[0],booster[1],18,18)

		if rect_booster.colliderect(rect_player) and keystate[pygame.K_SPACE] == False:
			if booster[2] == 0:
				hp += 1
				boosters.remove(booster)
			if booster[2] == 1 and inventory == 0:
				inventory = 1
				boosters.remove(booster)
			if booster[2] == 2 and inventory == 0:
				inventory = 2
				boosters.remove(booster)
			if booster[2] == 3 and inventory == 0:
				inventory = 3
				boosters.remove(booster)
			if booster[2] == 4 and inventory == 0:
				inventory = 4
				boosters.remove(booster)
			if booster[2] == 5 and inventory == 0:
				inventory = 5
				boosters.remove(booster)
				
		if rect_booster.colliderect(rect_up):
			booster[1] += 1
		if rect_booster.colliderect(rect_down):
			booster[1] -= 1
		if rect_booster.colliderect(rect_left):
			booster[0] += 1
		if rect_booster.colliderect(rect_right):
			booster[0] -= 1

	if inventory == 1:
		screen.blit(Assets.image_booster_coffee,(WIDTH + 527,HEIGHT + 10,18,18))
		if keystate[pygame.K_SPACE] and booster_enemies_stop == booster_bullet_three == booster_bullet_speed == 0:
			Assets.sound_use_booster.play()
			achievement_1 = 0
			booster_player_speed = 1
			booster_time_player_speed = 0
			inventory = 0

	if inventory == 2:
		screen.blit(Assets.image_booster_star,(WIDTH + 530,HEIGHT + 13,18,18))
		if keystate[pygame.K_SPACE] and booster_player_speed == booster_enemies_stop == booster_bullet_speed == 0:
			Assets.sound_use_booster.play()
			achievement_1 = 0
			booster_bullet_three = 1
			booster_time_bullet_three = 0
			inventory = 0

	if inventory == 3:
		screen.blit(Assets.image_booster_skull,(WIDTH + 530,HEIGHT + 14,18,18))
		if keystate[pygame.K_SPACE]:
			Assets.sound_use_booster.play()
			achievement_1 = 0
			booster_kill_all = 1
			inventory = 0

	if inventory == 4:
		screen.blit(Assets.image_booster_clock,(WIDTH + 530,HEIGHT + 11,18,18))
		if keystate[pygame.K_SPACE] and booster_player_speed == booster_bullet_three == booster_bullet_speed == 0:
			Assets.sound_use_booster.play()
			achievement_1 = 0
			booster_enemies_stop = 1
			booster_time_enemies_stop = 0
			inventory = 0
	
	if inventory == 5:
		screen.blit(Assets.image_booster_arrow,(WIDTH + 530,HEIGHT + 15,18,18))
		if keystate[pygame.K_SPACE] and booster_player_speed == booster_bullet_three == booster_enemies_stop == 0:
			Assets.sound_use_booster.play()
			achievement_1 = 0
			booster_time_bullet_speed = 0
			booster_bullet_speed = 1
			inventory = 0

	if booster_player_speed == 1:
		speed = 3
		booster_time_player_speed += 1
		if booster_time_player_speed >= 500:
			booster_player_speed = 0
			speed = 2
			booster_time_player_speed = 0
	
	if booster_bullet_three == 1:
		booster_time_bullet_three += 1
		if booster_time_bullet_three >= 400:
			booster_bullet_three = 0
			booster_time_bullet_three = 0
	
	if booster_kill_all == 1:
		deleted_enemies.clear()
		booster_kill_all = 0

	if booster_enemies_stop == 1:
		booster_time_enemies_stop += 1
		if booster_time_enemies_stop >= 400:
			booster_time_enemies_stop = 0
			booster_enemies_stop = 0
	
	if booster_bullet_speed == 1:
		booster_time_bullet_speed += 1
		bullet_delay = 350
		if booster_time_bullet_speed >= 400:
			booster_time_bullet_speed = 0
			booster_bullet_speed = 0
			bullet_delay = 550
	return deleted_enemies