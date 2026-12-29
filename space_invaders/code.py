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
def restart():
    rect1=pygame.Rect(100,HEIGHT/2,SPACESHIP_WIDTH,SPACESHIP_HEIGHT)
    rect2=pygame.Rect(840,HEIGHT/2,SPACESHIP_WIDTH,SPACESHIP_HEIGHT)
    run=True
    while run:
        screen.blit(bg,(0,0))
        screen.blit(spaceship1,(rect1.x,rect1.y))
        screen.blit(spaceship2,(rect2.x,rect2.y))
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run=False
        pygame.display.update()
restart()
pygame.quit()