import pygame
from gl import *
from model import *
from shaders import *
from BMP_Writer import GenerateBMP
from lectorobj import OBJReader
from coordinate_manager import CoordinateManager
from model_positions import apply_model_positions

"""
CONTROLES:
- Flechas: Mover el modelo activo (arriba, abajo, izquierda, derecha)
- W/S: Escalar el modelo activo (aumentar/disminuir)
- A/D: Rotar en Z
- Q/E: Rotar en X
- Z/C: Rotar en Y
- 0: Multi-Shader (cada modelo con shader diferente)
- 1/2/3/4/5/6/7/8/9: Cambiar tipo (puntos/líneas/triángulos/triángulos sólidos/triángulos con textura/firefly shader/hologram shader/dissolve shader/ascii shader)
- 0: Modo multi-shader (cada modelo con shader diferente)
- B: Alternar imagen de fondo
- TAB: Cambiar entre modelo 1, 2, 3 y 4 (ciclo)
- P: Mostrar coordenadas del modelo activo
- R: Resetear modelo activo a posición inicial
- G: Guardar coordenadas actuales en archivos de configuración
"""


width = 960
height = 540 

screen = pygame.display.set_mode((width, height), pygame.SCALED)
clock = pygame.time.Clock()

rend = Renderer(screen)

# Cargar imagen de fondo
rend.loadBackgroundImage("Fondo/fondo2.jpg")

# Variable para controlar si la imagen de fondo está activa
background_enabled = True

# Variable para tiempo acumulado
time_accumulator = 0.0

# Cargar primer modelo OBJ con texturas (Star)
ruta_archivo1 = "obj/Star/star.obj"
lector1 = OBJReader(ruta_archivo1)

# Crear primer modelo
Model1 = Model()
Model1.load_with_textures(lector1)
Model1.vertexShader = vertexShaderWithTexture

# Cargar segundo modelo OBJ con texturas (ChainChomp)
ruta_archivo2 = "obj/ChainChomp/ChainChomp.obj"
lector2 = OBJReader(ruta_archivo2)

# Crear segundo modelo
Model2 = Model()
Model2.load_with_textures(lector2)
Model2.vertexShader = vertexShaderWithTexture

# Cargar tercer modelo OBJ con texturas (FlyGuy)
ruta_archivo3 = "obj/FlyGuy/FlyGuy.obj"
lector3 = OBJReader(ruta_archivo3)

# Crear tercer modelo
Model3 = Model()
Model3.load_with_textures(lector3)
Model3.vertexShader = vertexShaderWithTexture

# Cargar cuarto modelo OBJ con texturas (KoopaTroopa)
ruta_archivo4 = "obj/KoopaTroopa/Koopa.obj"
lector4 = OBJReader(ruta_archivo4)

# Crear cuarto modelo
Model4 = Model()
Model4.load_with_textures(lector4)
Model4.vertexShader = vertexShaderWithTexture

# Centrar y escalar todos los modelos automáticamente
Model1.centerAndScale(width, height)
Model2.centerAndScale(width, height)
Model3.centerAndScale(width, height)
Model4.centerAndScale(width, height)

# Aplicar las posiciones predefinidas desde el archivo de configuración
apply_model_positions(Model1, Model2, Model3, Model4)

# Agregar todos los modelos al renderer
rend.models.append(Model1)
rend.models.append(Model2)
rend.models.append(Model3)
rend.models.append(Model4)

# Inicializar el sistema de coordenadas
coord_manager = CoordinateManager()
coord_manager.register_model(Model1, "Star", "Model1")
coord_manager.register_model(Model2, "ChainChomp", "Model2")
coord_manager.register_model(Model3, "FlyGuy", "Model3")
coord_manager.register_model(Model4, "KoopaTroopa", "Model4")

# Variable para controlar qué modelo está activo para los controles
active_model = 0  # 0 para Model1, 1 para Model2, 2 para Model3, 3 para Model4

print("=== MODELOS CARGADOS ===")
print("Modelo 1: Star")
print("Modelo 2: ChainChomp")
print("Modelo 3: FlyGuy")
print("Modelo 4: KoopaTroopa")
print("Modelo activo: Star (Modelo 1)")
print("Usa TAB para cambiar entre modelos")
print("Usa P para ver coordenadas, G para guardarlas, R para resetear")
print("========================")

# Mostrar coordenadas iniciales
coord_manager.print_all_coordinates()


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
            if event.key == pygame.K_0: #Si apacho la tecla 0 - modo multi-shader
                rend.primitiveType = TRIANGLES_MULTI_SHADER
                print("Modo Multi-Shader activado: Cada modelo con shader diferente")
                print("Star = Firefly | ChainChomp = Hologram | FlyGuy = Dissolve | KoopaTroopa = ASCII")
            elif event.key == pygame.K_1: #Si apacho la tecla 1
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
                active_model = (active_model + 1) % 4  # Cicla entre 0, 1, 2, 3
                model_names = ["Star (Modelo 1)", "ChainChomp (Modelo 2)", "FlyGuy (Modelo 3)", "KoopaTroopa (Modelo 4)"]
                print(f"Modelo activo: {model_names[active_model]}")
            elif event.key == pygame.K_p: #Si apacho la tecla P - mostrar coordenadas
                model_ids = ["Model1", "Model2", "Model3", "Model4"]
                model_id = model_ids[active_model]
                coord_manager.print_model_coordinates(model_id)
            elif event.key == pygame.K_g: #Si apacho la tecla G - guardar coordenadas
                coord_manager.save_all_configs()
            elif event.key == pygame.K_r: #Si apacho la tecla R - resetear modelo
                model_ids = ["Model1", "Model2", "Model3", "Model4"]
                model_id = model_ids[active_model]
                coord_manager.reset_model_to_initial(model_id)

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