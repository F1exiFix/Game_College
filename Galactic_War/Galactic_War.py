import pygame
import os
import time
import random
import background
from os import path

pygame.init()

previous_time = pygame.time.get_ticks()
prev_time = pygame.time.get_ticks()

# Настройка экрана
xmax = 480
ymax = 640
screen = pygame.display.set_mode([xmax, ymax])
screen.fill([0,0,0])
pygame.display.set_caption("Galagtic War")
clock = pygame.time.Clock()

pygame.key.set_repeat(100, 50) # Задержка нажатий

img_dir = path.join(path.dirname(__file__), "images") # Путь к файлам

# Загрузка изображений
alien = pygame.image.load(path.join(img_dir, ("alien.png"))).convert()
alien.set_colorkey((0,0,0))
#==================================================#  
ship =  pygame.image.load(path.join(img_dir, ("Player.png"))).convert()
ship.set_colorkey((0,0,0))
#==================================================#  
Player_laser = pygame.image.load(path.join(img_dir, ("Player_laser.png"))).convert()
Player_laser.set_colorkey((0,0,0))
#==================================================#                                   
Enemy_lvl_red =  pygame.image.load(path.join(img_dir, ("Enemy_lvl.png"))).convert()
Enemy_lvl_red.set_colorkey((0,0,0))
#==================================================#                                   
Enemy_lvl_zoloto =  pygame.image.load(path.join(img_dir, ("enemy_lvl_zoloto.png"))).convert()
Enemy_lvl_zoloto.set_colorkey((0,0,0))
#==================================================#
Enemy_lvl_blue =  pygame.image.load(path.join(img_dir, ("enemy_lvl_blue.png"))).convert()
Enemy_lvl_blue.set_colorkey((0,0,0))
#==================================================#
Enemy_lvl_green =  pygame.image.load(path.join(img_dir, ("enemy_lvl_green.png"))).convert()
Enemy_lvl_green.set_colorkey((0,0,0))
#==================================================#
Enemy_lvl_laser_red =  pygame.image.load(path.join(img_dir,  ("Enemy_1_lvl_laser.jpg"))).convert()
Enemy_lvl_laser_red.set_colorkey((0,0,0))
#==================================================#
bym =  pygame.image.load(path.join(img_dir,  ("bym.png"))).convert()
bym.set_colorkey((0,0,0))
background.bg()
# ==================================================#

# Параметры игрока
x = 222
y = 590
lives = 15
step = 4

livesm = 2
sh = []
scores = 0

# Численность врагов и метеоров
mg = 1 # Зелёный корабль
mb = 1 # Синий корабль
mz = 1 # Золотой корабль
m = 2 # Красный корабль
n = 2 # Метеор

#Метеор
ex = []
ey = []
speedy = []

#Красный корабль
mx = []
my = []
speedmy = []

#Золотой корабль
mzx = []
mzy = []
speedmzy = []

#Синий корабль
mbx = []
mby = []
speedmby = []

#Синий корабль
mgx = []
mgy = []
speedmgy = []

bullets = []
delBullets = []

for j in range(mg):
    mgx += [random.randint(0, xmax - 60)]
    mgy += [random.randint(-100,-40)]
    speedmgy += [1]

for j in range(mb):
    mbx += [random.randint(0, xmax - 60)]
    mby += [random.randint(-100,-40)]
    speedmby += [1]

for j in range(mz):
    mzx += [random.randint(0, xmax - 60)]
    mzy += [random.randint(-100,-40)]
    speedmzy += [1]
    
for j in range(m):
    mx += [random.randint(0, xmax - 60)]
    my += [random.randint(-100,-40)]
    speedmy += [random.randint(2,4)]
    
for j in range(n):
    ex += [random.randint(0, xmax - 60)]
    ey += [random.randint(-100,-40)]
    speedy += [random.randint(2,4)]
# ==================================================#

font = pygame.font.Font(None, 30) # Параметры шрифта

# Начало основного цикла
running = True
while running:
    
    # Отрисовка фона
    screen.fill([0,0,0])
    background.bgg()
    
    # Отрисовка игрока
    rect_player = pygame.Rect(x,y,33,36)
    screen.blit(ship,rect_player)

    # Астероиды ========================================#
    for j in range(n):
        ey[j] += speedy[j]
        enemym = pygame.Rect(ex[j],ey[j],22,16)
        screen.blit(alien,enemym)
        if ey[j] >= ymax:
            speedy[j] = random.randint(2,4)
            ey[j] = random.randint(-100,-40)
            ey[j] += speedy[j]
        if rect_player.colliderect(enemym):
            ex[j] = random.randint(0,620)
            ey[j] = random.randint(-100,-40)
            speedy[j] = random.randint(2,4)
            lives -= 1
            scores -= 20
    
    # Красный корабль ==================================#
    for k in range(m):
        my[k] += speedmy[k]
        enemy = pygame.Rect(mx[k],my[k],22,16)
        screen.blit(Enemy_lvl_red,enemy)
        if my[k] >= ymax:
            speedmy[k] = random.randint(2,4)
            my[k] = random.randint(-100,-40)
            my[k] += speedy[k]
        if rect_player.colliderect(enemy):
            mx[k] = random.randint(0,600)
            my[k] = random.randint(-100,-40)
            speedmy[k] = random.randint(2,4)
            lives -= 1
            scores -= 20
        
        for shot in range(m):
            current_time = pygame.time.get_ticks()
            if current_time - previous_time > 1800:
                previous_time = current_time
                sh.append([mx[k] + 20,my[k] + 13])
                current_time = pygame.time.get_ticks()

        for index,sht in enumerate(sh):
            sht[1] += 2
            shot = pygame.Rect(sht[0],sht[1],8,8)
            screen.blit(Enemy_lvl_laser_red,shot)
            if shot.colliderect(rect_player):
                sh.remove(sht)
                lives -= 1
            if sht[0] >= ymax:
                sh.remove(sht)
            
            for q, bullet in enumerate(bullets):   
                if enemy.colliderect(pygame.Rect(bullet[0],bullet[1],8,8)):
                    delBullets.remove(bullet)
                    mx[k] = random.randint(0,430)
                    my[k] = random.randint(-100,-40)
                    speedmy[k] = random.randint(2,4)
                    scores += 10
                    screen.blit(bym,(mx[k] - 10,my[k] - 10))

        # Зелёный корабль ==================================#
        for h in range(mg):
            mgy[h] += speedmgy[h]
            enemy = pygame.Rect(mgx[h],mgy[h],22,16)
            screen.blit(Enemy_lvl_green,enemy)
            if mgy[h] >= ymax:
                speedmgy[h] = 1
                mgy[h] = random.randint(-100,-40)
                mgy[h] += speedy[h]
            if rect_player.colliderect(enemy):
                mgx[h] = random.randint(0,600)
                mgy[h] = random.randint(-100,-40)
                speedmgy[h] = 1
                lives -= 5
                scores -= 500
            if livesm <= 0:
                speedmgy[h] = 1
            
            for t, bullet in enumerate(bullets):
                if enemy.colliderect(pygame.Rect(bullet[0],bullet[1],8,8)):
                    screen.blit(bym,(mgx[h] - 5,mgy[h] - 5))
                    delBullets.remove(bullet)
                    livesm -=1
                    if livesm <= 0:
                        livesm = 2
                        mgx[h] = random.randint(0,430)
                        mgy[h] = random.randint(-150,-40)
                        scores += 25
                
        # Золотой корабль ==================================#
        for z in range(mz):
            mzy[z] += speedmzy[z]
            enemy = pygame.Rect(mzx[z],mzy[z],22,16)
            screen.blit(Enemy_lvl_zoloto,enemy)
            if mzy[z] >= ymax:
                speedmzy[z] = 1
                mzy[z] = random.randint(-100,-40)
                mzy[z] += speedy[z]
            if rect_player.colliderect(enemy):
                mzx[z] = random.randint(0,600)
                mzy[z] = random.randint(-100,-40)
                speedmzy[z] = 1
                lives -= 1
                scores -= 20

                
            for w, bullet in enumerate(bullets):
                if enemy.colliderect(pygame.Rect(bullet[0],bullet[1],8,8)):
                    delBullets.remove(bullet)
                    mzx[z] = random.randint(0,430)
                    mzy[z] = random.randint(-100,-40)
                    speedmzy[z] = 1
                    scores += 100
        # Синий корабль ==================================#
        for b in range(mb):
            mby[b] += speedmzy[b]
            enemy = pygame.Rect(mbx[b],mby[b],22,16)
            screen.blit(Enemy_lvl_blue,enemy)
            if mby[b] >= ymax:
                speedmby[b] = 1
                mby[b] = random.randint(-100,-40)
                mby[b] += speedy[b]
            if rect_player.colliderect(enemy):
                mbx[b] = random.randint(0,640)
                mby[b] = random.randint(-100,-40)
                speedmby[b] = 1
                lives -= 2
                if livesm <= 0:
                    speedmby[b] = 1
            
            for f, bullet in enumerate(bullets):
                if enemy.colliderect(pygame.Rect(bullet[0],bullet[1],8,8)):
                    screen.blit(bym,(mbx[b] - 5,mby[b] - 5))
                    delBullets.remove(bullet)
                    livesm -=1
                    if livesm <= 0:
                        livesm = 2
                        mbx[b] = random.randint(0,430)
                        mby[b] = random.randint(-150,-40)
                        scores += 25
            
                
    # Движение игрока ==================================#
    keystate = pygame.key.get_pressed()
    if keystate[pygame.K_s]:
        y += step
        if y >= 590:
            y = 590
    if keystate[pygame.K_d]:
        x += step
        if x >= 447:
            x = 447
    if keystate[pygame.K_a]:
        x -= step
        if x <= 0:
            x = 0
    if keystate[pygame.K_w]:
        y -= step
        if y <= 0:
            y = 0
    
    # Стрельба =========================================#
    if keystate[pygame.K_SPACE]:
        curr_time = pygame.time.get_ticks()
        if curr_time - prev_time > 500:
            prev_time = curr_time
            bullets.append([x + 10,y - 20])

    delBullets = bullets        
    for q, bullet in enumerate(bullets):
        bullet[1] -= 4
        screen.blit(Player_laser, (bullet[0],bullet[1],8,8))
        if bullet[1] <= 0:
            delBullets.remove(bullet)
    bullets = delBullets
    
    # Отображение жизней, очков #!!!
    text = font.render("HP: "+str(lives),True, (0,0,255))
    screen.blit(text, [0, 0])
    scorestext = font.render("SCORES: "+str(scores),True, (0,0,255))
    screen.blit(scorestext, [0, 20])
    
    # Смерть
    if lives <= 0:
        import Menu_Galactic_War
        Menu_Galactic_War.pygame()
        running = False

    # Конец основного цикла
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()
    clock.tick(60)
pygame.quit()
