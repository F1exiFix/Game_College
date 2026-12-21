import random
from Settings import *
import Assets, Player, Enemies

sound_dir = path.join(path.dirname(__file__), "assets/sounds")
font = pygame.font.Font(None, 20)
prev_time = pygame.time.get_ticks()

def lvl_1():
	global prev_time,pre_count
	Player.params()
	pygame.mixer.music.pause()
	pygame.mixer.music.load(path.join(sound_dir,"music_lvl_0.ogg"))
	pygame.mixer.music.play(-1, 0.0)
	count = 0
	running = True
	while running:

		if count + 1 >= 30:
			count = 0
		count += 1

		Player.level_time += 1
		if Player.level_time % 10 == 0 and Player.level_time_bar_width >= 0:
				Player.level_time_bar_width -= 2
	
		rect_player = pygame.Rect(Player.x,Player.y,32,32)

		screen.blit(Assets.image_screen_lvl_1,(WIDTH - 27,HEIGHT - 27))
		pygame.draw.rect(screen, (147,174,41), (WIDTH + 23,HEIGHT - 18,Player.level_time_bar_width,8))
		text = font.render("x "+str(Player.hp),True, (234,222,233))
		screen.blit(text, [WIDTH + screenX + 27, HEIGHT + 56])

		if len(Player.enemies) < 25 and Player.level_time <= 2445 and Player.booster_enemies_stop == 0:
			cur_time = pygame.time.get_ticks()
			if cur_time - prev_time > 1000:
				prev_time = cur_time
				enemiesLocation = [[WIDTH + 192,HEIGHT,random.randint(0,5),random.randint(4,5)],
									[WIDTH + 224,HEIGHT,random.randint(0,5),random.randint(4,5)],
									[WIDTH + 256,HEIGHT,random.randint(0,5),random.randint(4,5)],
									[WIDTH + 288,HEIGHT,random.randint(0,5),random.randint(4,5)],
									[WIDTH + 480,HEIGHT + 192,random.randint(0,5),random.randint(4,5)],
									[WIDTH + 480,HEIGHT + 224,random.randint(0,5),random.randint(4,5)],
									[WIDTH + 480,HEIGHT + 256,random.randint(0,5),random.randint(4,5)],
									[WIDTH + 480,HEIGHT + 288,random.randint(0,5),random.randint(4,5)],
									[WIDTH + 192,HEIGHT + 480,random.randint(0,5),random.randint(4,5)],
									[WIDTH + 224,HEIGHT + 480,random.randint(0,5),random.randint(4,5)],
									[WIDTH + 256,HEIGHT + 480,random.randint(0,5),random.randint(4,5)],
									[WIDTH + 288,HEIGHT + 480,random.randint(0,5),random.randint(4,5)],
									[WIDTH,HEIGHT + 192,random.randint(0,5),random.randint(4,5)],
									[WIDTH,HEIGHT + 224,random.randint(0,5),random.randint(4,5)],
									[WIDTH,HEIGHT + 256,random.randint(0,5),random.randint(4,5)],
									[WIDTH,HEIGHT + 288,random.randint(0,5),random.randint(4,5)]
									]
				if random.randint(0,1) == 0:
					enemyIndex = random.randint(0,15)
					if enemiesLocation[enemyIndex] in Player.enemies:
						enemyIndex = random.randint(0,15)
					else:
						Player.enemies.append(enemiesLocation[enemyIndex])
				else:
					enemyIndex = random.randint(0,15)
					enemyIndex2 = random.randint(0,15)
					if enemiesLocation[enemyIndex] in Player.enemies:
						enemyIndex = random.randint(0,15)
					else:
						Player.enemies.append(enemiesLocation[enemyIndex])
					if enemiesLocation[enemyIndex2] in Player.enemies:
						enemyIndex2 = random.randint(0,15)
					else:
						Player.enemies.append(enemiesLocation[enemyIndex2])					

		Player.deleted_enemies = Player.enemies
		Player.boosterz(rect_player,Player.deleted_enemies)
		for index, elem in enumerate(Player.enemies):
			if Player.booster_enemies_stop == 0:
				Enemies.chase(elem)
			enemy = pygame.Rect(elem[0],elem[1],32,32)
			if elem[3] == 5:
				Enemies.mushroom(screen,count,enemy)
			else:
				Enemies.butterfly(screen,count,enemy)
			for index2, elem2 in enumerate(Player.enemies):
				if index is not index2:	
					enemy2 = pygame.Rect(elem2[0],elem2[1],32,32)
					if enemy.colliderect(enemy2):
						Enemies.collision(elem,elem2)

			if enemy.colliderect(rect_player):
				Assets.sound_death.play()
				Player.achievement_2 = 0
				Player.hp -= 1
				Player.params()
	
			Player.collidebullet(enemy,elem,rect_player)
		Player.enemies = Player.deleted_enemies

		Player.bulletz()
		Player.controls()
		Player.animation(count)

		if Player.level_time >= 2445 and Player.enemies == []:
			screen.blit(Assets.image_object_arrow_up_0, [WIDTH + 249, HEIGHT + 16])
			if Player.x >= WIDTH + 192 and Player.x <= WIDTH + 320 and Player.y >= HEIGHT + 32 and Player.y <= HEIGHT + 34:
				Player.params()
				import Win
				Win.win()
				running = False
                        
		if Player.hp <= 0:
			screen.fill([0,0,0])
			Player.hp = 10
			Player.achievement_0 = 0
			Player.achievement_1 = 1
			Player.achievement_2 = 1
			import Lose
			Lose.lose()
			running = False
			

		for event in pygame.event.get():
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_ESCAPE:
					screen.fill([0,0,0])
					Player.hp = 3
					Player.achievement_0 = 0
					Player.achievement_1 = 1
					Player.achievement_2 = 1
					import Menu
					Menu.menu()
					running = False
					
		clock.tick(60)
		pygame.display.flip()
pygame.key.set_repeat(1,1)
