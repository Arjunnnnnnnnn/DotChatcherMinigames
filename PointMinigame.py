import pygame

pygame.init()
w,h=1000,600
a=pygame.display.set_mode((w,h))
bg=pygame.transform.scale(pygame.image.load('pic.png'),(w,h))
font_size=64
txt=pygame.font.SysFont('Consolas', font_size)
enemies=[(450,100),(300,150),(350,250),(500,350),(400,450),(700,500),(800,200),(491, 538), (87, 219),  (329, 522), (426, 112), (783, 162),(540, 167), (851, 402), (535, 34),  (818, 558), (317, 254),(709, 464), (472, 327), (714, 262), (966, 246), (391, 445),(860, 283), (803, 438), (555, 210), (969, 211), (563, 208),(519, 544), (551, 335), (43, 28),   (748, 317), (896, 561),(651, 545), (231, 116), (724, 256), (34, 497),  (660, 334)]
step=0.5
x=500
y=300
win=False
run=True
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    a.blit(bg,(0,0))

    p1=pygame.draw.circle(a, (0,0,0), (x,y), 20, 10)
    
    keys=pygame.key.get_pressed()
    if keys[pygame.K_UP]:    
        y-=step
    if keys[pygame.K_DOWN]:  
        y+=step
    if keys[pygame.K_RIGHT]: 
        x+=step
    if keys[pygame.K_LEFT]:  
        x-=step

    bounce=False
    if x<0:
        x=0
        bounce=True
    if x>1000:
        x=1000
        bounce=True
    if y<0:
        y=0
        bounce=True
    if y>575:
        y=575
        bounce=True

    for i in enemies[:]:
        e=pygame.draw.circle(a, (255,0,0), i, 10, 0)
        if p1.colliderect(e):
            enemies.remove(i)
    

    msg=txt.render('COLLECT ALL THE RED POINTS', True, (0,0,0))
    a.blit(msg, (50,0))

    if not enemies:
        win=True

    if win:
        winner=txt.render('YOU WIN!', True, (0,0,0))
        a.blit(winner, (350,250))
    
    pygame.display.flip()