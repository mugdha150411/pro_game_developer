import pygame
import time
pygame.init()
WIDTH=500
HEIGHT=500
image1=pygame.image.load("/Users/mugdhagoel/Desktop/mugdha_jet_learn projects/pro_game_developer/bulb_on_and_off/images/off.jpg")
image2=pygame.image.load("/Users/mugdhagoel/Desktop/mugdha_jet_learn projects/pro_game_developer/bulb_on_and_off/images/on.jpg")
image1=pygame.transform.scale(image1,(WIDTH,HEIGHT))
image2=pygame.transform.scale(image2,(WIDTH,HEIGHT))
run=True
while run:
    screen.blit(image1,(0,0))
    screen.blit(text,((WIDTH/2)-text.get_width()/2,HEIGHT/2))
    pygame.display.update()
    time.sleep(3)
    screen.blit(image2,(0,0))
    screen.blit(text2,((WIDTH/2)-text.get_width()/2,HEIGHT/2))
    pygame.display.update()
    time.sleep(3)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    
pygame.quit()