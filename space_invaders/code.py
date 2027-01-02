import pygame
import random
pygame.init()
WIDTH=1000
HEIGHT=500
SPACESHIP_WIDTH=90
SPACESHIP_HEIGHT=60
screen=pygame.display.set_mode((WIDTH,HEIGHT))
bg=pygame.image.load("/Users/mugdhagoel/Desktop/mugdha_jet_learn projects/pro_game_developer/space_invaders/images/space.png")
bg=pygame.transform.scale(bg,(WIDTH,HEIGHT))
spaceship1=pygame.image.load("/Users/mugdhagoel/Desktop/mugdha_jet_learn projects/pro_game_developer/space_invaders/images/spaceship_red.png")
spaceship1=pygame.transform.scale(spaceship1,(SPACESHIP_WIDTH,SPACESHIP_HEIGHT))
spaceship1=pygame.transform.rotate(spaceship1,90)
spaceship2=pygame.image.load("/Users/mugdhagoel/Desktop/mugdha_jet_learn projects/pro_game_developer/space_invaders/images/spaceship_yellow.png")
spaceship2=pygame.transform.scale(spaceship2,(SPACESHIP_WIDTH,SPACESHIP_HEIGHT))
spaceship2=pygame.transform.rotate(spaceship2,-90)
font=pygame.font.SysFont("comic sans",42)
margin=pygame.Rect(WIDTH/2-5,0,10,500)
SPEED=5
MAX_BULLETS=3
def move_spaceship1(keys,rect1):
    if keys[pygame.K_a] and rect1.left>0:
        rect1.x-=SPEED
    elif keys[pygame.K_d] and rect1.right<margin.left:
        rect1.x+=SPEED
    elif keys[pygame.K_s] and rect1.bottom<HEIGHT:
        rect1.y+=SPEED
    elif keys[pygame.K_w] and rect1.top>0:
        rect1.y-=SPEED
def restart():
    health1=10
    health2=10
    rect1=pygame.Rect(100,HEIGHT/2,SPACESHIP_WIDTH,SPACESHIP_HEIGHT)
    rect2=pygame.Rect(840,HEIGHT/2,SPACESHIP_WIDTH,SPACESHIP_HEIGHT)
    bullet1=[]
    bullet2=[]
    run=True
    while run:
        text1=font.render(f"health={health1}",True,"white")
        text2=font.render(f"health={health2}",True,"white")
        screen.blit(bg,(0,0))
        pygame.draw.rect(screen,"black",margin)
        screen.blit(text1,(30,20))
        screen.blit(text2,(WIDTH-30-text2.get_width(),20))
        screen.blit(spaceship1,(rect1.x,rect1.y))
        screen.blit(spaceship2,(rect2.x,rect2.y))
        for bullet in bullet1:
            pygame.draw.rect(screen,"white",bullet)
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run=False
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_x and len(bullet1)<MAX_BULLETS:
                    bullet=pygame.Rect(rect1.right,rect1.y+rect1.height/2,10,5)
                    bullet1.append(bullet)

        keys=pygame.key.get_pressed()
        move_spaceship1(keys,rect1)
        pygame.display.update()
restart()
pygame.quit()