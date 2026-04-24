import pygame
import math

pygame.init()
w, h = 1000, 600
a = pygame.display.set_mode((w, h))
bg = pygame.transform.scale(pygame.image.load('pic.png'), (w, h))
font_size = 38
txt = pygame.font.SysFont('Consolas', font_size)
small_txt = pygame.font.SysFont('Consolas', 30)

enemies = [(450,100),(300,150),(350,250),(500,350),(400,450),(700,500),(800,200),
           (491,538),(87,219),(329,522),(426,112),(783,162),(540,167),(851,402),
           (535,34),(818,558),(317,254),(709,464),(472,327),(714,262),(966,246),
           (391,445),(860,283),(803,438),(555,210),(969,211),(563,208),(519,544),
           (551,335),(43,28),(748,317),(896,561),(651,545),(231,116),(724,256),
           (34,497),(660,334)]

step = 6
x, y = 500.0, 300.0

ex, ey = 50.0, 50.0   
enemy_speed = 5     
lives = 3
hit_cooldown = 0      
HIT_COOLDOWN_MAX = 90  

win = False
game_over = False
run = True

clock = pygame.time.Clock()

while run:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    a.blit(bg, (0, 0))

    if not game_over and not win:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:    y -= step
        if keys[pygame.K_DOWN]:  y += step
        if keys[pygame.K_RIGHT]: x += step
        if keys[pygame.K_LEFT]:  x -= step

        x = max(0, min(1000, x))
        y = max(0, min(575, y))

        dx = x - ex
        dy = y - ey
        dist = math.hypot(dx, dy)
        if dist != 0:
            ex += (dx / dist) * enemy_speed
            ey += (dy / dist) * enemy_speed

        p1 = pygame.draw.circle(a, (0, 0, 0), (int(x), int(y)), 20, 10)

        ce = pygame.draw.circle(a, (0, 0, 255), (int(ex), int(ey)), 18, 0)

        if hit_cooldown == 0 and p1.colliderect(ce):
            lives -= 1
            hit_cooldown = HIT_COOLDOWN_MAX
            if lives <= 0:
                game_over = True

        if hit_cooldown > 0:
            hit_cooldown -= 1

        for i in enemies[:]:
            e = pygame.draw.circle(a, (255, 0, 0), i, 10, 0)
            if p1.colliderect(e):
                enemies.remove(i)

        if not enemies:
            win = True

        msg = txt.render('COLLECT ALL THE RED POINTS, AND DONT GET CAUGHT!', True, (0, 0, 0))
        a.blit(msg, (0, 0))

        for i in range(lives):
            pygame.draw.circle(a, (220, 0, 0), (920 - i * 35, 555), 12)

        lives_label = small_txt.render(f'Lives: {lives}', True, (0, 0, 0))
        a.blit(lives_label, (820, 560))

        if hit_cooldown > 0 and (hit_cooldown // 6) % 2 == 0:
            pygame.draw.circle(a, (255, 255, 255), (int(x), int(y)), 20, 10)

    if win:
        winner = txt.render('YOU WIN!', True, (0, 180, 0))
        a.blit(winner, (380, 260))

    if game_over:
        go_msg = txt.render('GAME OVER!', True, (200, 0, 0))
        a.blit(go_msg, (340, 240))
        sub = small_txt.render('Close the window to exit', True, (0, 0, 0))
        a.blit(sub, (360, 310))

    pygame.display.flip()

pygame.quit()