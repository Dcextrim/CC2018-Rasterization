import pygame
from gl import *
from model import *
from shaders import *
from BMP_Writer import GenerateBMP
from lectorobj import OBJReader

"""
CONTROLES:
- Flechas: Mover el modelo activo (arriba, abajo, izquierda, derecha)
- W/S: Escalar el modelo activo (aumentar/disminuir)
- A/D: Rotar en Z
- Q/E: Rotar en X
- Z/C: Rotar en Y
- 1/2/3/4/5/6/7/8/9: Cambiar tipo (puntos/líneas/triángulos/triángulos sólidos/triángulos con textura/firefly shader/hologram shader/dissolve shader/ascii shader)
- B: Alternar imagen de fondo
- TAB: Cambiar entre modelo 1 y modelo 2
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

# Cargar primer modelo OBJ con texturas (Plataforma)
ruta_archivo1 = "obj/Plataforma/BowserStadium1.obj"
lector1 = OBJReader(ruta_archivo1)

# Crear primer modelo
Model1 = Model()
Model1.load_with_textures(lector1)
Model1.vertexShader = vertexShaderWithTexture

# Centrar y escalar el primer modelo automáticamente
Model1.centerAndScale(width, height)
# Posicionar el primer modelo en el centro-izquierda
Model1.translation[0] = -4.0
Model1.translation[1] = 0.0

# Cargar segundo modelo OBJ con texturas (ChainChomp)
ruta_archivo2 = "obj/ChainChomp/ChainChomp.obj"
lector2 = OBJReader(ruta_archivo2)

# Crear segundo modelo
Model2 = Model()
Model2.load_with_textures(lector2)
Model2.vertexShader = vertexShaderWithTexture

# Centrar y escalar el segundo modelo automáticamente
Model2.centerAndScale(width, height)
# Posicionar el segundo modelo en el centro-derecha y más arriba
Model2.translation[0] = 4.0
Model2.translation[1] = 2.0
# Hacer el segundo modelo mucho más pequeño para que se vea claramente
Model2.scale = [s * 0.3 for s in Model2.scale]

# Agregar ambos modelos al renderer
rend.models.append(Model1)
rend.models.append(Model2)

# Variable para controlar qué modelo está activo para los controles
active_model = 0  # 0 para Model1, 1 para Model2

print("=== MODELOS CARGADOS ===")
print("Modelo 1: Plataforma (BowserStadium1)")
print("Modelo 2: ChainChomp")
print("Modelo activo: Plataforma (Modelo 1)")
print("Usa TAB para cambiar entre modelos")
print("========================")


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
            elif event.key == pygame.K_TAB: #Si apacho la tecla TAB - cambiar modelo activo
                active_model = 1 - active_model  # Alterna entre 0 y 1
                if active_model == 0:
                    print("Modelo activo: Plataforma (Modelo 1)")
                else:
                    print("Modelo activo: ChainChomp (Modelo 2)")

    keys = pygame.key.get_pressed()
    
    # Seleccionar el modelo activo
    current_model = rend.models[active_model]
    
    if keys[pygame.K_RIGHT]: #Si presiono la flecha derecha
        current_model.translation[0] += 10 * deltaTime #mover el modelo a la derecha
    if keys[pygame.K_LEFT]: #Si presiono la flecha izquierda
        current_model.translation[0] -= 10 * deltaTime #mover el modelo a la izquierda
    if keys[pygame.K_UP]: #Si presiono la flecha arriba
        current_model.translation[1] += 10 * deltaTime #mover el modelo hacia arriba
    if keys[pygame.K_DOWN]: #Si presiono la flecha abajo
        current_model.translation[1] -= 10 * deltaTime #mover el modelo hacia abajo

    if keys[pygame.K_d]: 
        current_model.rotation[2] += 20 * deltaTime #rotar el modelo en Z (roll)
    if keys[pygame.K_a]: 
        current_model.rotation[2] -= 20 * deltaTime #rotar el modelo en Z (roll) hacia la izquierda
    
    # Rotación en X (pitch)
    if keys[pygame.K_q]: 
        current_model.rotation[0] += 20 * deltaTime #rotar el modelo en X hacia arriba
    if keys[pygame.K_e]: 
        current_model.rotation[0] -= 20 * deltaTime #rotar el modelo en X hacia abajo
    
    # Rotación en Y (yaw)
    if keys[pygame.K_z]: 
        current_model.rotation[1] += 20 * deltaTime #rotar el modelo en Y hacia la derecha
    if keys[pygame.K_c]: 
        current_model.rotation[1] -= 20 * deltaTime #rotar el modelo en Y hacia la izquierda
    
    if keys[pygame.K_w]: 
        current_model.scale = [(i + deltaTime) for i in current_model.scale] #aumentar el modelo
    if keys[pygame.K_s]:
        current_model.scale = [(i - deltaTime) for i in current_model.scale] #disminuir el modelo

    rend.glClear()
    rend.glRender() 
    pygame.display.flip()

# Generar BMP al final
GenerateBMP("output.bmp", width, height, 3, rend.frameBuffer)
pygame.quit()