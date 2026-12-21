import Assets
from Settings import *
import Player
import pickle

def win():
	pygame.mixer.music.pause()
	count = 0
	Assets.sound_win.play()

	achievements_file = open("achievements.pkl", "rb")
	Acheieve_list = pickle.load(achievements_file)
	achievements_file.close()
	
	Acheieve_list[0] = 1
	if Player.achievement_1 == 1:
		Acheieve_list[1] = 1
	if Player.achievement_2 == 1:
		Acheieve_list[2] = 1

	achievements_file = open("achievements.pkl", "wb")
	pickle.dump(Acheieve_list,achievements_file)
	achievements_file.close()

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