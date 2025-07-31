"""
Photoshoot Script Simplificado - Lab 3: Cameras & Textures
Versión que funciona con el sistema de renderizado existente
"""

import pygame
import math
from gl import *
from model import *
from shaders import *
from BMP_Writer import GenerateBMP
from lectorobj import OBJReader
from MathLib import *

# Configuración de pantalla
width = 960
height = 540

# Inicializar Pygame
pygame.init()
screen = pygame.display.set_mode((width, height), pygame.SCALED)
pygame.display.set_caption("Photoshoot - Lab 3: Cameras & Textures")
clock = pygame.time.Clock()

# Crear renderer
rend = Renderer(screen)

# Cargar modelo OBJ con texturas
ruta_archivo = "obj/Darunai.obj"
try:
    lector = OBJReader(ruta_archivo)
    
    # Crear modelo y cargar vertices del archivo OBJ con soporte para texturas
    model = Model()
    model.load_with_textures(lector)
    model.vertexShader = vertexShaderWithTexture  # Usar el shader existente
    
    # Configurar el modelo 
    model.translation = [width/2, height/2, 0.0]
    model.rotation = [0.0, 0.0, 0.0]
    model.scale = [1.0, 1.0, 1.0]  # Escala mínima de 1.0 para vista muy lejana
    
    rend.models.append(model)
    
except Exception as e:
    print(f"Error cargando el modelo: {e}")
    pygame.quit()
    exit()

# Configuraciones para las 4 tomas
shots = {
    1: {  # Medium Shot
        'name': 'Medium Shot',
        'translation': [width/2, height/2, 0.0],
        'rotation': [0.0, 180.0, 0.0],  # Rotado 180° para ver de frente
        'scale': [1.0, 1.0, 1.0],  # Escala mínima para vista muy lejana
        'description': 'Vista frontal estándar del modelo'
    },
    2: {  # Low Angle
        'name': 'Low Angle', 
        'translation': [width/2, height*0.7, 0.0],  # Más abajo en pantalla
        'rotation': [-15.0, 180.0, 0.0],  # Rotado hacia arriba + 180° para ver de frente
        'scale': [1.0, 1.0, 1.0],  # Escala mínima
        'description': 'Vista desde abajo hacia arriba (ángulo bajo)'
    },
    3: {  # High Angle
        'name': 'High Angle',
        'translation': [width/2, height*0.3, 0.0],  # Más arriba en pantalla
        'rotation': [15.0, 180.0, 0.0],  # Rotado hacia abajo + 180° para ver de frente
        'scale': [1.0, 1.0, 1.0],  # Escala mínima
        'description': 'Vista desde arriba hacia abajo (ángulo alto)'
    },
    4: {  # Dutch Angle
        'name': 'Dutch Angle',
        'translation': [width*0.6, height*0.4, 0.0],  # Descentrado
        'rotation': [0.0, 180.0, 25.0],  # Rotado en Z para efecto dutch + 180° para ver de frente
        'scale': [1.0, 1.0, 1.0],  # Escala mínima
        'description': 'Vista inclinada (dutch angle)'
    }
}

current_shot = 1

def apply_shot_configuration(shot_num):
    """Aplica la configuración de una toma específica"""
    global current_shot
    if shot_num in shots:
        current_shot = shot_num
        shot_config = shots[shot_num]
        
        # Aplicar transformaciones del modelo
        model.translation = shot_config['translation'].copy()
        model.rotation = shot_config['rotation'].copy() 
        model.scale = shot_config['scale'].copy()
        
        print(f"Toma actual: {shot_config['name']}")
        print(f"Descripción: {shot_config['description']}")

# Configurar modo de renderizado
rend.primitiveType = TRIANGLES_TEXTURED

print("=== PHOTOSHOOT - LAB 3: CAMERAS & TEXTURES ===")
print("Controles:")
print("1-4: Cambiar entre las diferentes tomas")
print("ESC: Salir")
print("ENTER: Guardar imagen actual")
print("R: Activar/desactivar rotación automática")
print()

# Aplicar toma inicial
apply_shot_configuration(1)

# Variables de control
auto_rotate = True
rotation_speed = 30.0

# Loop principal
isRunning = True
while isRunning:
    deltaTime = clock.tick(60) / 1000.0
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRunning = False
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                isRunning = False
            
            elif event.key == pygame.K_1:
                apply_shot_configuration(1)
            elif event.key == pygame.K_2:
                apply_shot_configuration(2)
            elif event.key == pygame.K_3:
                apply_shot_configuration(3)
            elif event.key == pygame.K_4:
                apply_shot_configuration(4)
            
            elif event.key == pygame.K_r:
                auto_rotate = not auto_rotate
                print(f"Rotación automática: {'ON' if auto_rotate else 'OFF'}")
            
            elif event.key == pygame.K_RETURN:
                # Guardar imagen actual
                shot_info = shots[current_shot]
                filename = f"shot_{current_shot}_{shot_info['name'].replace(' ', '_').lower()}.bmp"
                GenerateBMP(filename, width, height, 3, rend.frameBuffer)
                print(f"Imagen guardada: {filename}")
    
    # Rotación automática si está activada
    if auto_rotate:
        model.rotation[1] += rotation_speed * deltaTime  # Rotación en Y
    
    # Renderizar escena
    rend.glClear()
    rend.glRender()
    
    pygame.display.flip()

# Generar las 4 imágenes finales automáticamente
print("\nGenerando las 4 tomas finales...")

# Desactivar rotación automática para las capturas finales
auto_rotate = False

for shot_num in range(1, 5):
    apply_shot_configuration(shot_num)
    
    # Aplicar una rotación específica para cada toma para mejor visualización
    if shot_num == 1:  # Medium shot
        model.rotation[1] = 180.0  # Rotado 180° para ver de frente
    elif shot_num == 2:  # Low angle
        model.rotation[1] = 225.0  # 180° + 45° para ver de frente con ángulo
    elif shot_num == 3:  # High angle  
        model.rotation[1] = 150.0  # 180° - 30° para ver de frente con ángulo
    elif shot_num == 4:  # Dutch angle
        model.rotation[1] = 195.0  # 180° + 15° para ver de frente con ángulo
    
    # Renderizar
    rend.glClear()
    rend.glRender()
    
    # Guardar imagen
    shot_info = shots[shot_num]
    filename = f"final_shot_{shot_num}_{shot_info['name'].replace(' ', '_').lower()}.bmp"
    GenerateBMP(filename, width, height, 3, rend.frameBuffer)
    print(f"✓ {filename} - {shot_info['name']}")

print("\n¡Photoshoot completado!")
print("Se han generado 4 imágenes con las diferentes tomas:")
print("1. final_shot_1_medium_shot.bmp")
print("2. final_shot_2_low_angle.bmp") 
print("3. final_shot_3_high_angle.bmp")
print("4. final_shot_4_dutch_angle.bmp")

pygame.quit()
