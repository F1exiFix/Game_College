import random
from Settings import *
import Assets, Player, Enemies

prev_time = pygame.time.get_ticks()
font = pygame.font.Font(None, 20)
sound_dir = path.join(path.dirname(__file__), "assets/sounds")

def lvl_3():
	global prev_time,pre_count
	Player.params()
	Enemies.boss_params()
	pygame.mixer.music.pause()
	pygame.mixer.music.load(path.join(sound_dir,"music_lvl_2.ogg"))
	pygame.mixer.music.play(-1, 0.0)
	Assets.sound_boss_laugh.play()
	cup_take = False
	count = 0
	pre_count = 0
	running = True
	while running:
		
		pre_count += 1

		if count + 1 >= 30:
			count = 0
		count += 1
	
		rect_player = pygame.Rect(Player.x,Player.y,32,32)

		screen.blit(Assets.image_screen_lvl_3,(WIDTH - 27,HEIGHT - 27))
		pygame.draw.rect(screen, (188,51,74), (WIDTH, HEIGHT - 18,Enemies.boss_hp_bar_width,8))
		text = font.render("x "+str(Player.hp),True, (234,222,233))
		screen.blit(text, [WIDTH + screenX + 27, HEIGHT + 56])

		if pre_count > 250:
			Player.deleted_enemies = Player.enemies
			for index, elem in enumerate(Player.enemies):
				Enemies.chase(elem)
				enemy = pygame.Rect(elem[0],elem[1],32,32)
				Enemies.demon(screen,count,enemy)
				for index2, elem2 in enumerate(Player.enemies):
					if index is not index2:	
						enemy2 = pygame.Rect(elem2[0],elem2[1],32,32)
						if enemy.colliderect(enemy2):
							Enemies.collision(elem,elem2)
		
				if enemy.colliderect(rect_player):
					Assets.sound_death.play()
					Player.achievement_2 = 0
					Player.hp -= 1
					Enemies.boss_bullets = []
					Enemies.boss_bullets_deleted = []
					Player.params()
		
				Player.collidebullet(enemy,elem,rect_player)
			Player.enemies = Player.deleted_enemies
		Player.boosterz(rect_player,Player.deleted_enemies)

		if Enemies.boss_hp > 0:
			rect_boss = pygame.Rect(Enemies.boss_x,Enemies.boss_y,32,32)
			rect_fence = pygame.Rect(WIDTH + 32,HEIGHT + 160,448,32)
			Player.collideboss(rect_boss)
			Enemies.boss(screen,count)
			Enemies.boss_chase()
			if pre_count > 200:
				Enemies.boss_attack(rect_player)
			if rect_player.colliderect(rect_fence):
				Assets.sound_death.play()
				Player.achievement_2 = 0
				Player.hp -= 1
				Enemies.boss_bullets = []
				Enemies.boss_bullets_deleted = []
				Player.params()
		if Enemies.boss_hp <= 0:
			rect_fence = pygame.Rect(WIDTH + 32,HEIGHT + 160,184,32)
			rect_fence_right = pygame.Rect(WIDTH + 296,HEIGHT + 160,184,32)
			if rect_player.colliderect(rect_fence) or rect_player.colliderect(rect_fence_right):
				Assets.sound_death.play()
				Player.achievement_2 = 0
				Player.hp -= 1
				Enemies.boss_bullets = []
				Enemies.boss_bullets_deleted = []
				Player.params()

		if Enemies.boss_hp <= 0 and Player.enemies == [] and cup_take == False:
			screen.blit(Assets.image_object_bridge,[WIDTH + 224,HEIGHT + 160])
			if cup_take == False:
				screen.blit(Assets.image_object_cup,(Enemies.boss_x,Enemies.boss_y))
				
			if rect_player.colliderect(pygame.Rect(Enemies.boss_x,Enemies.boss_y,32,32)):
				cup_take = True
				Assets.sound_apply.play()
				pygame.mixer.music.pause()
				pygame.mixer.music.load(path.join(sound_dir,"music_lvl_2_after_boss.ogg"))
				pygame.mixer.music.play(-1, 0.0)
			
		if cup_take:
			screen.blit(Assets.image_object_bridge,[WIDTH + 224,HEIGHT + 160])
			screen.blit(Assets.image_object_cup,(Player.x + 3,Player.y - 26))
			screen.blit(Assets.image_object_arrow_down, [WIDTH + 249, HEIGHT + screenY - 32])

		if Player.x >= WIDTH + 192 and Player.x <= WIDTH + 320 and Player.y + 32 <= HEIGHT + 480 and Player.y + 32 >= HEIGHT + 478 and cup_take:
			screen.fill([0,0,0])
			Player.hp = 3
			import Win
			Win.win()
			running = False
		if pre_count > 150:
			Player.bulletz()
			Player.controls()
		else:
			screen.blit(Assets.image_boss_message,(Enemies.boss_x - 16,Enemies.boss_y - 64))
			Player.back = True

		Player.animation(count)

		if Player.hp <= 0:
			screen.fill([0,0,0])
			Player.hp = 3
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