import pygame
import time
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
    pygame.display.update()
pygame.quit()