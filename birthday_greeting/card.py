import pygame
import time
pygame.init()
WIDTH=500
HEIGHT=500
screen=pygame.display.set_mode((WIDTH,HEIGHT))
image1=pygame.image.load("/Users/mugdhagoel/Desktop/mugdha_jet_learn projects/pro_game_developer/birthday_greeting/images/backgroundone.jpg")
image2=pygame.image.load("/Users/mugdhagoel/Desktop/mugdha_jet_learn projects/pro_game_developer/birthday_greeting/images/backgroundtwo.jpg")
image3=pygame.image.load("/Users/mugdhagoel/Desktop/mugdha_jet_learn projects/pro_game_developer/birthday_greeting/images/backgroundthree.jpg")
image1=pygame.transform.scale(image1,(WIDTH,HEIGHT))
image2=pygame.transform.scale(image2,(WIDTH,HEIGHT))
image3=pygame.transform.scale(image3,(WIDTH,HEIGHT))
font=pygame.font.SysFont("comic sans",34)
text=font.render("happy birthday",True,"black")
text2=font.render("have a great day!!",True,"purple")
run=True
while run:
    screen.blit(image1,(0,0))
    screen.blit(text,((WIDTH/2)-text.get_width()/2,HEIGHT/2))
    pygame.display.update()
    time.sleep(2)
    screen.blit(image2,(0,0))
    screen.blit(text2,((WIDTH/2)-text.get_width()/2,HEIGHT/2))
    pygame.display.update()
    time.sleep(2)
    screen.blit(image3,(0,0))
    pygame.display.update()
    time.sleep(2)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    
pygame.quit()