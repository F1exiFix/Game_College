import Assets
from Settings import *

sounds_dir = path.join(path.dirname(__file__), 'assets/sounds')
#-------------------------------------------------------------------------#
def menu():
	
	image_menu = Assets.image_screen_menu_000
	pygame.mixer.music.pause()
	pygame.mixer.music.load(path.join(sounds_dir, "music_menu.MP3"))
	pygame.mixer.music.play(-5, 0.0)
	point = 0
	running = True
#-------------------------------------------------------------------------#
	while running:
		for event in pygame.event.get():
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_UP and point == 0:
					point += 1
					Assets.sound_apply.play()
					
				elif event.key == pygame.K_DOWN and point == 0:
					point += 1
					Assets.sound_apply.play()
					
				elif event.key == pygame.K_UP and point > 0:
					if point != 1:
						point -= 1
						Assets.sound_apply.play()
					
				elif event.key == pygame.K_DOWN and point > 0:
					if point != 4:
						point += 1
						Assets.sound_apply.play()
				#---------------------------------------------#
				if event.key == pygame.K_SPACE and point == 1:
					Assets.sound_use_booster.play()
					import Lvl_1
					Lvl_1.lvl_1()
					running = False
				    
				elif event.key == pygame.K_SPACE and point == 2:
					Assets.sound_use_booster.play()
					import Help
					Help.help()
					break
				elif event.key == pygame.K_SPACE and point == 3:
					running = False
#-------------------------------------------------------------------------#
		if point == 1:
			image_menu = Assets.image_screen_menu_100
		elif point == 2:
			image_menu = Assets.image_screen_menu_010
		elif point == 3:
			image_menu = Assets.image_screen_menu_001
		screen.blit(image_menu,(WIDTH,HEIGHT))
		pygame.display.flip()
		clock.tick(FPS)
		pygame.key.set_repeat(0,0)
#-------------------------------------------------------------------------#
	pygame.quit()
