import pygame
import time
import random
pygame.init()
WIDTH=500
HEIGHT=500
screen=pygame.display.set_mode((WIDTH,HEIGHT))
run=True
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run==False
        if event.type==pygame.MOUSEMOTION:
            pos=pygame.mouse.get_pos()
            pygame.draw.circle(screen,"white",pos,5)
        if event.type==pygame.MOUSEBUTTONDOWN:
            r=random.randint(0,255)
            b=random.randint(0,255)
            g=random.randint(0,255)
            screen.fill((r,b,g))
        if event.type==pygame.MOUSEBUTTONUP:
            rect=pygame.Rect(WIDTH/2,HEIGHT/2,50,100)
            pygame.draw.rect(screen,"blue",rect)
    pygame.display.update()
pygame.quit()