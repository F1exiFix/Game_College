import Assets
from Settings import *

def lose():
	pygame.mixer.music.pause()
	count = 0
	Assets.sound_splash_screen.play()
	running = True
	while running:
		clock.tick(FPS)
		count += 1
		screen.blit(Assets.image_screen_lose,(WIDTH,HEIGHT))
		pygame.display.flip()
		if count >= 200:
			import Menu
			Menu.menu()
			running = False