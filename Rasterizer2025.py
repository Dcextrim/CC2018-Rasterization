import pygame

from gl import Renderer

from BMP_Writer import GenerateBMP


width = 960
height = 540 

screen = pygame.display.set_mode((width, height), pygame.SCALED)
clock = pygame.time.Clock()

rend = Renderer(screen)

poligono1 = [(165, 380), (185, 360), (180, 330), (207, 345), (233, 330), (230, 360), (250, 380), (220, 385), (205, 410), (193, 383)]
poligono2 = [(321, 335), (288, 286), (339, 251), (374, 302)]
poligono3 = [(377, 249), (411, 197), (436, 249)]
poligono4 = [(413, 177), (448, 159), (502, 88), (553, 53), (535, 36), (676, 37), (660, 52), (750, 145), (761, 179), (672, 192), (659, 214), (615, 214), (632, 230), (580, 230), (597, 215), (552, 214), (517, 144), (466, 180)]
pologono5 = [(682, 175), (708, 120), (735, 148), (739, 170)]



isRunning = True
while isRunning:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRunning = False


    


    rend.glClear()

    
    rend.glFillPolygon(poligono1, (1, 0, 0))
    rend.glPolygon(poligono1)

    rend.glFillPolygon(poligono2, (0, 1, 0))
    rend.glPolygon(poligono2)

    rend.glFillPolygon(poligono3, (0, 0, 1))
    rend.glPolygon(poligono3)

    rend.glFillPolygon(poligono4, (1, 1, 0))
    rend.glPolygon(poligono4)

    rend.glFillPolygon(pologono5, (0,0,0))
    rend.glPolygon(pologono5)



    pygame.display.flip()
    clock.tick(60)

GenerateBMP("output.bmp", width, height, 3, rend.frameBuffer)
pygame.quit()