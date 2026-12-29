import pygame
pygame.init()
WIDTH=500
HEIGHT=500
screen=pygame.display.set_mode((WIDTH,HEIGHT))
run=True
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
        if event.type==pygame.MOUSEBUTTONDOWN:
            start_pos=pygame.mouse.get_pos()
            pygame.draw.circle(screen,"white",start_pos,3)
        if event.type==pygame.MOUSEBUTTONUP:
            end_pos=pygame.mouse.get_pos()
            pygame.draw.circle(screen,"white",end_pos,3)
            pygame.draw.line(screen,"white",start_pos,end_pos,3) 
    pygame.display.update()
pygame.quit()