import pygame
from gl import *
from model import *
from shaders import *
from BMP_Writer import GenerateBMP
from lectorobj import OBJReader


width = 960
height = 540 

screen = pygame.display.set_mode((width, height), pygame.SCALED)
clock = pygame.time.Clock()

rend = Renderer(screen)

triangleModel = Model() #crear el modelo
triangleModel.vertices = [110, 70, 0, 
                           150, 160, 0, 
                           170, 80, 0] 

triangleModel.vertexShader = vertexShader #asignar el shader de vertices

rend.models.append(triangleModel)


isRunning = True
while isRunning:

    deltaTime = clock.tick(60)/1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRunning = False

        elif event.type == pygame.KEYDOWN: #Por si apacho una tecla
            if event.key == pygame.K_1: #Si apacho la tecla 1
                rend.primitiveType = POINTS
            elif event.key == pygame.K_2: #Si apacho la tecla 2
                rend.primitiveType = LINES
            elif event.key == pygame.K_3: #Si apacho la tecla 3
                rend.primitiveType = TRIANGLES

    keys = pygame.key.get_pressed() #obtener las teclas presionadas
    if keys[pygame.K_RIGHT]: #Si presiono la flecha derecha
        triangleModel.translation[0] += 10 * deltaTime #mover el modelo a la derecha
    if keys[pygame.K_LEFT]: #Si presiono la flecha izquierda
        triangleModel.translation[0] -= 10 * deltaTime #mover el modelo a la izquierda
    if keys[pygame.K_UP]: #Si presiono la flecha arriba
        triangleModel.translation[1] += 10 * deltaTime #mover el modelo hacia
    if keys[pygame.K_DOWN]: #Si presiono la flecha abajo
        triangleModel.translation[1] -= 10 * deltaTime #mover el modelo hacia abajo


    if keys[pygame.K_d]: 
        triangleModel.rotation[2] += 20 * deltaTime #rotar el modelo hacia la derecha
    if keys[pygame.K_a]: 
        triangleModel.rotation[0] -= 20 * deltaTime #rotar el modelo hacia la izquierda
    
    if keys[pygame.K_w]: 
        triangleModel.scale = [(i + deltaTime) for i in triangleModel.scale] #aumentar el modelo
    if keys[pygame.K_s]:
        triangleModel.scale = [(i - deltaTime) for i in triangleModel.scale] #disminuir el modelo

    ruta_archivo = "obj/skull.obj"  # Cambia esto por la ruta de tu archivo .obj
    lector = OBJReader(ruta_archivo)

    rend.glClear()

    rend.glRender() 


    pygame.display.flip()

#GenerateBMP("output.bmp", width, height, 3, rend.frameBuffer)
pygame.quit()