import pygame
from os import path

# Пути к файлам (глобально, они не зависят от инициализации)
sounds_dir = path.join(path.dirname(__file__), 'assets/sounds')
images_dir = path.join(path.dirname(__file__), "assets/images")

# --- БЛОК ЗВУКА (сохраняем флаг) ---
try:
    pygame.mixer.init()
    pygame.mixer.set_num_channels(32)
except pygame.error:
    print("Звуковое устройство не найдено (WSL). Звук отключен.")
    SOUND_ENABLED = False
else:
    SOUND_ENABLED = True
    # Загрузка звуков (здесь же, внутри блока else)
    music_lvl_0 = pygame.mixer.Sound(path.join(sounds_dir, "music_lvl_0.ogg"))
    music_lvl_1 = pygame.mixer.Sound(path.join(sounds_dir, "music_lvl_1.ogg"))
    music_lvl_2 = pygame.mixer.Sound(path.join(sounds_dir, "music_lvl_2.ogg"))
    music_lvl_2_after_boss = pygame.mixer.Sound(path.join(sounds_dir, "music_lvl_2_after_boss.ogg"))

    sound_apply = pygame.mixer.Sound(path.join(sounds_dir, "sound_apply.ogg"))
    sound_boss_laugh = pygame.mixer.Sound(path.join(sounds_dir, "sound_boss_laugh.ogg"))
    sound_death = pygame.mixer.Sound(path.join(sounds_dir, "sound_death.ogg"))
    sound_hit = pygame.mixer.Sound(path.join(sounds_dir, "sound_hit.ogg"))
    sound_shot = pygame.mixer.Sound(path.join(sounds_dir, "sound_shot.ogg"))
    sound_splash_screen = pygame.mixer.Sound(path.join(sounds_dir, "sound_splash_screen.ogg"))
    sound_use_booster = pygame.mixer.Sound(path.join(sounds_dir, "sound_use_booster.ogg"))
    sound_win = pygame.mixer.Sound(path.join(sounds_dir, "sound_win.ogg"))


# --- ФУНКЦИЯ ЗАГРУЗКИ ИЗОБРАЖЕНИЙ (всегда должна быть ДО вызова) ---
def load_image(name):
    fullname = path.join(images_dir, name)
    try:
        image = pygame.image.load(fullname)
        
        # Проверяем, создан ли уже дисплей (окно)
        if pygame.display.get_init():
            return image.convert_alpha() # Оптимизируем, если окно есть
        else:
            return image  # Возвращаем как есть, если окна еще нет
            
    except FileNotFoundError:
        print(f"Ошибка: не найден файл {fullname}")
        surf = pygame.Surface((50, 50))
        surf.fill((255, 0, 0))
        return surf

# --- ЗАГРУЗКА ИЗОБРАЖЕНИЙ (теперь функция определена, можно вызывать) ---
# Изображения игрока
image_player_left = [load_image("player_left_0.png"), load_image("player_left_1.png")]
image_player_right = [load_image("player_right_0.png"), load_image("player_right_1.png")]
image_player_back = [load_image("player_back_0.png"), load_image("player_back_1.png")]
image_player_forward = [load_image("player_forward_0.png"), load_image("player_forward_1.png")]
image_player_bullet = load_image("player_bullet.png")

# Изображения врагов
image_enemy_mushroom = [load_image("enemy_mushroom_0.png"), load_image("enemy_mushroom_1.png")]
image_enemy_butterfly = [load_image("enemy_butterfly_0.png"), load_image("enemy_butterfly_1.png")]

# Изображения усилителей
image_booster_hp = load_image("booster_hp.png")
image_booster_skull = load_image("booster_skull.png")

# Изображения объектов
image_object_bridge = load_image("object_bridge.png")
image_object_arrow_up_0 = load_image("object_arrow_up_0.png")

# Изображения интерфейсов
image_screen_splash_0 = load_image("screen_splash_0.png")
image_screen_splash_1 = load_image("screen_splash_1.png")
image_screen_menu_000 = load_image("screen_menu_000.png")
image_screen_menu_100 = load_image("screen_menu_100.png")
image_screen_menu_010 = load_image("screen_menu_010.png")
image_screen_menu_001 = load_image("screen_menu_001.png")
image_screen_help = load_image("screen_help.png")
image_screen_lvl_1 = load_image("screen_lvl_0.png")
image_screen_lose = load_image("screen_lose.png")
image_screen_victory = load_image("screen_victory.png")