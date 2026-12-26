import pygame
WIDTH=500
HEIGHT=500
pygame.init()
screen=pygame.display.set_mode((WIDTH,HEIGHT))
bgimage=pygame.image.load("/Users/mugdhagoel/Desktop/mugdha_jet_learn projects/pro_game_developer/characters_and_key_events/images/background.png")
rocket=pygame.image.load("/Users/mugdhagoel/Desktop/mugdha_jet_learn projects/pro_game_developer/characters_and_key_events/images/character.png")
rect=pygame.Rect(WIDTH/2,HEIGHT/2,100,250)
rocket=pygame.transform.scale(rocket,(100,250))
run=True
while run:
    screen.blit(bgimage,(0,0))
    screen.blit(rocket,(rect.x,rect.y))
    pygame.display.update()
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_UP:
               rect.y-=15
    key_pressed=pygame.key.get_pressed()
    if key_pressed[pygame.K_DOWN]:
        rect.y+=1
    if key_pressed[pygame.K_UP]:
            rect.y-=1
    if key_pressed[pygame.K_LEFT]:
        rect.x-=1
    if key_pressed[pygame.K_RIGHT]:
            rect.x+=1
pygame.quit()