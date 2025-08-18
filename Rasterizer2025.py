import pygame
from gl import *
from model import *
from shaders import *
from BMP_Writer import GenerateBMP
from lectorobj import OBJReader

"""
CONTROLES:
- Flechas: Mover el modelo (arriba, abajo, izquierda, derecha)
- W/S: Escalar el modelo (aumentar/disminuir)
- A/D: Rotar en Z
- Q/E: Rotar en X
- Z/C: Rotar en Y
- 1/2/3/4/5/6/7/8/9: Cambiar tipo (puntos/líneas/triángulos/triángulos sólidos/triángulos con textura/firefly shader/hologram shader/dissolve shader/ascii shader)
- B: Alternar imagen de fondo
"""


width = 960
height = 540 

screen = pygame.display.set_mode((width, height), pygame.SCALED)
clock = pygame.time.Clock()

rend = Renderer(screen)

# Cargar imagen de fondo
rend.loadBackgroundImage("Fondo/fondo.jpg")

# Variable para controlar si la imagen de fondo está activa
background_enabled = True

# Variable para tiempo acumulado
time_accumulator = 0.0

# Cargar modelo OBJ con texturas
ruta_archivo = "obj/Plataforma/BowserStadium1.obj"
lector = OBJReader(ruta_archivo)

# Crear modelo y cargar vertices del archivo OBJ con soporte para texturas
Model = Model()
Model.load_with_textures(lector)
Model.vertexShader = vertexShaderWithTexture


# Centrar y escalar el modelo automáticamente
Model.centerAndScale(width, height)


rend.models.append(Model)


isRunning = True
while isRunning:

    deltaTime = clock.tick(60)/1000.0
    
    # Actualizar tiempo acumulado para shaders
    time_accumulator += deltaTime
    rend.time = time_accumulator

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRunning = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1: #Si apacho la tecla 1
                rend.primitiveType = POINTS
            elif event.key == pygame.K_2: #Si apacho la tecla 2
                rend.primitiveType = LINES
            elif event.key == pygame.K_3: #Si apacho la tecla 3
                rend.primitiveType = TRIANGLES
            elif event.key == pygame.K_4: #Si apacho la tecla 4
                rend.primitiveType = TRIANGLES_SOLID
            elif event.key == pygame.K_5: #Si apacho la tecla 5
                rend.primitiveType = TRIANGLES_TEXTURED
            elif event.key == pygame.K_6: #Si apacho la tecla 6
                rend.primitiveType = TRIANGLES_FIREFLY
            elif event.key == pygame.K_7: #Si apacho la tecla 7
                rend.primitiveType = TRIANGLES_HOLOGRAM
            elif event.key == pygame.K_8: #Si apacho la tecla 8
                rend.primitiveType = TRIANGLES_DISSOLVE
            elif event.key == pygame.K_9: #Si apacho la tecla 9
                rend.primitiveType = TRIANGLES_ASCII
            elif event.key == pygame.K_b: #Si apacho la tecla B - alternar fondo
                background_enabled = not background_enabled
                if background_enabled:
                    rend.loadBackgroundImage("Fondo/fondo.jpg")
                    print("Imagen de fondo activada")
                else:
                    rend.backgroundImage = None
                    rend.backgroundPixels = None
                    print("Imagen de fondo desactivada")

    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]: #Si presiono la flecha derecha
        Model.translation[0] += 10 * deltaTime #mover el modelo a la derecha
    if keys[pygame.K_LEFT]: #Si presiono la flecha izquierda
        Model.translation[0] -= 10 * deltaTime #mover el modelo a la izquierda
    if keys[pygame.K_UP]: #Si presiono la flecha arriba
        Model.translation[1] += 10 * deltaTime #mover el modelo hacia
    if keys[pygame.K_DOWN]: #Si presiono la flecha abajo
        Model.translation[1] -= 10 * deltaTime #mover el modelo hacia abajo


    if keys[pygame.K_d]: 
        Model.rotation[2] += 20 * deltaTime #rotar el modelo en Z (roll)
    if keys[pygame.K_a]: 
        Model.rotation[2] -= 20 * deltaTime #rotar el modelo en Z (roll) hacia la izquierda
    
    # Rotación en X (pitch)
    if keys[pygame.K_q]: 
        Model.rotation[0] += 20 * deltaTime #rotar el modelo en X hacia arriba
    if keys[pygame.K_e]: 
        Model.rotation[0] -= 20 * deltaTime #rotar el modelo en X hacia abajo
    
    # Rotación en Y (yaw)
    if keys[pygame.K_z]: 
        Model.rotation[1] += 20 * deltaTime #rotar el modelo en Y hacia la derecha
    if keys[pygame.K_c]: 
        Model.rotation[1] -= 20 * deltaTime #rotar el modelo en Y hacia la izquierda
    
    if keys[pygame.K_w]: 
        Model.scale = [(i + deltaTime) for i in Model.scale] #aumentar el modelo
    if keys[pygame.K_s]:
        Model.scale = [(i - deltaTime) for i in Model.scale] #disminuir el modelo

    rend.glClear()
    rend.glRender() 
    pygame.display.flip()

# Generar BMP al final
GenerateBMP("output.bmp", width, height, 3, rend.frameBuffer)
pygame.quit()