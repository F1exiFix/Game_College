import Assets
from Settings import *
import Player
import pickle

def win():
	pygame.mixer.music.pause()
	count = 0
	Assets.sound_win.play()

	running = True
	while running:
		clock.tick(FPS)
		count += 1
		screen.blit(Assets.image_screen_victory,(WIDTH,HEIGHT))

		pygame.display.flip()
		if count >= 200:
			import Menu
			Menu.menu()
			running = False
