import pygame
from os import path
pygame.mixer.init()

# Пути к файлам
sounds_dir = path.join(path.dirname(__file__), 'assets/sounds')
images_dir = path.join(path.dirname(__file__), "assets/images")

# Изображения игрока
image_player_left = [pygame.image.load(path.join(images_dir, "player_left_0.png")), pygame.image.load(path.join(images_dir, "player_left_1.png"))]
image_player_right = [pygame.image.load(path.join(images_dir, "player_right_0.png")), pygame.image.load(path.join(images_dir, "player_right_1.png"))]
image_player_back = [pygame.image.load(path.join(images_dir, "player_back_0.png")), pygame.image.load(path.join(images_dir, "player_back_1.png"))]
image_player_forward = [pygame.image.load(path.join(images_dir, "player_forward_0.png")), pygame.image.load(path.join(images_dir, "player_forward_1.png"))]
image_player_bullet = pygame.image.load(path.join(images_dir, "player_bullet.png"))

# Изображения босса
image_boss = [pygame.image.load(path.join(images_dir, "boss_0.png")), pygame.image.load(path.join(images_dir, "boss_1.png"))]
image_boss_bullet = pygame.image.load(path.join(images_dir, "boss_bullet.png"))
image_boss_message = pygame.image.load(path.join(images_dir, "boss_message.png"))

# Изображения врагов
image_enemy_mushroom = [pygame.image.load(path.join(images_dir, "enemy_mushroom_0.png")), pygame.image.load(path.join(images_dir, "enemy_mushroom_1.png"))]
image_enemy_butterfly = [pygame.image.load(path.join(images_dir, "enemy_butterfly_0.png")), pygame.image.load(path.join(images_dir, "enemy_butterfly_1.png"))]
image_enemy_goblin = [pygame.image.load(path.join(images_dir, "enemy_goblin_0.png")), pygame.image.load(path.join(images_dir, "enemy_goblin_1.png"))]
image_enemy_ogre = [pygame.image.load(path.join(images_dir, "enemy_ogre_0.png")), pygame.image.load(path.join(images_dir, "enemy_ogre_1.png"))]
image_enemy_imp = [pygame.image.load(path.join(images_dir, "enemy_imp_0.png")), pygame.image.load(path.join(images_dir, "enemy_imp_1.png"))]

# Изображения усилителей
image_booster_coffee = pygame.image.load(path.join(images_dir, "booster_coffee.png"))
image_booster_hp = pygame.image.load(path.join(images_dir, "booster_hp.png"))
image_booster_star = pygame.image.load(path.join(images_dir, "booster_star.png"))
image_booster_skull = pygame.image.load(path.join(images_dir, "booster_skull.png"))
image_booster_clock = pygame.image.load(path.join(images_dir, "booster_clock.png"))
image_booster_arrow = pygame.image.load(path.join(images_dir, "booster_arrow.png"))

# Изображения объектов
image_object_bridge = pygame.image.load(path.join(images_dir, "object_bridge.png"))
image_object_cup = pygame.image.load(path.join(images_dir, "object_cup.png"))
image_object_arrow_up_0 = pygame.image.load(path.join(images_dir, "object_arrow_up_0.png"))
image_object_arrow_up_1 = pygame.image.load(path.join(images_dir, "object_arrow_up_1.png"))
image_object_arrow_down = pygame.image.load(path.join(images_dir, "object_arrow_down.png"))

# Изображения интерфейсов
image_screen_splash_0 = pygame.image.load(path.join(images_dir, "screen_splash_0.png"))
image_screen_splash_1 = pygame.image.load(path.join(images_dir, "screen_splash_1.png"))
image_screen_menu_0000 = pygame.image.load(path.join(images_dir, "screen_menu_0000.png"))
image_screen_menu_0001 = pygame.image.load(path.join(images_dir, "screen_menu_0001.png"))
image_screen_menu_0010 = pygame.image.load(path.join(images_dir, "screen_menu_0010.png"))
image_screen_menu_0100 = pygame.image.load(path.join(images_dir, "screen_menu_0100.png"))
image_screen_menu_1000 = pygame.image.load(path.join(images_dir, "screen_menu_1000.png"))
image_screen_help = pygame.image.load(path.join(images_dir, "screen_help.png"))
image_screen_lvl_1 = pygame.image.load(path.join(images_dir, "screen_lvl_0.png"))
image_screen_lvl_2 = pygame.image.load(path.join(images_dir, "screen_lvl_1.png"))
image_screen_lvl_3 = pygame.image.load(path.join(images_dir, "screen_lvl_2.png"))
image_screen_lose = pygame.image.load(path.join(images_dir, "screen_lose.png"))
image_screen_victory = pygame.image.load(path.join(images_dir, "screen_victory.png"))

# Музыка
music_lvl_0 = pygame.mixer.Sound(path.join(sounds_dir, "music_lvl_0.ogg"))
music_lvl_1 = pygame.mixer.Sound(path.join(sounds_dir, "music_lvl_1.ogg"))
music_lvl_2 = pygame.mixer.Sound(path.join(sounds_dir, "music_lvl_2.ogg"))
music_lvl_2_after_boss = pygame.mixer.Sound(path.join(sounds_dir, "music_lvl_2_after_boss.ogg"))

# Звкуи
sound_apply = pygame.mixer.Sound(path.join(sounds_dir, "sound_apply.ogg"))
sound_boss_laugh = pygame.mixer.Sound(path.join(sounds_dir, "sound_boss_laugh.ogg"))
sound_death = pygame.mixer.Sound(path.join(sounds_dir, "sound_death.ogg"))
sound_hit = pygame.mixer.Sound(path.join(sounds_dir, "sound_hit.ogg"))
sound_shot = pygame.mixer.Sound(path.join(sounds_dir, "sound_shot.ogg"))
sound_splash_screen = pygame.mixer.Sound(path.join(sounds_dir, "sound_splash_screen.ogg"))
sound_use_booster = pygame.mixer.Sound(path.join(sounds_dir, "sound_use_booster.ogg"))
sound_win = pygame.mixer.Sound(path.join(sounds_dir, "sound_win.ogg"))