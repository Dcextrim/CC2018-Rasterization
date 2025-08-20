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

# Cargar los 4 modelos OBJ con texturas
models = []
model_names = ["Plataforma (BowserStadium1)", "ChainChomp", "Darunai", "KoopaTroopa"]
model_paths = [
    "obj/Plataforma/BowserStadium1.obj",
    "obj/ChainChomp/ChainChomp.obj", 
    "obj/Darunai/Darunai.obj",
    "obj/KoopaTroopa/Koopa.obj"
]

try:
    for i, ruta_archivo in enumerate(model_paths):
        lector = OBJReader(ruta_archivo)
        
        # Crear modelo y cargar vertices del archivo OBJ con soporte para texturas
        model = Model()
        model.load_with_textures(lector)
        model.vertexShader = vertexShaderWithTexture  # Usar el shader existente
        
        # Configurar el modelo 
        model.translation = [width/2, height/2, 0.0]
        model.rotation = [0.0, 0.0, 0.0]
        
        # Escala personalizada para cada modelo (ajustada para que se vean bien)
        if i == 0:  # Plataforma (BowserStadium1)
            model.scale = [15.0, 15.0, 15.0]  # Muy grande porque es muy pequeña
        elif i == 1:  # ChainChomp
            model.scale = [20.0, 20.0, 20.0]  # Muy grande porque es muy pequeño
        elif i == 2:  # Darunai
            model.scale = [5.0, 5.0, 5.0]    # Se ve bien con esta escala
        elif i == 3:  # KoopaTroopa
            model.scale = [25.0, 25.0, 25.0]  # Muy grande porque es muy pequeño
        
        models.append(model)
        print(f"✓ Modelo {i+1} cargado: {model_names[i]} (escala: {model.scale[0]}x)")
    
    # Inicializar con el primer modelo
    current_model_index = 0
    model = models[current_model_index]
    rend.models = [model]  # Solo mostrar el modelo actual
    
except Exception as e:
    print(f"Error cargando los modelos: {e}")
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
current_model_index = 0

def change_model(new_index):
    """Cambia al modelo especificado"""
    global current_model_index, model
    if 0 <= new_index < len(models):
        current_model_index = new_index
        model = models[current_model_index]
        rend.models = [model]  # Actualizar el renderer con el nuevo modelo
        
        # Aplicar la configuración de la toma actual al nuevo modelo
        apply_shot_configuration(current_shot)
        
        print(f"Modelo actual: {model_names[current_model_index]}")

def apply_shot_configuration(shot_num):
    """Aplica la configuración de una toma específica"""
    global current_shot
    if shot_num in shots:
        current_shot = shot_num
        shot_config = shots[shot_num]
        
        # Aplicar transformaciones del modelo
        model.translation = shot_config['translation'].copy()
        model.rotation = shot_config['rotation'].copy() 
        
        # Escala específica según el modelo actual
        if current_model_index == 0:  # Plataforma
            model.scale = [45.0, 45.0, 45.0]
        elif current_model_index == 1:  # ChainChomp
            model.scale = [5.0, 5.0, 5.0]
        elif current_model_index == 2:  # Darunai
            model.scale = shot_config['scale'].copy()  # Usar escala original (1.0)
        elif current_model_index == 3:  # KoopaTroopa
            model.scale = [45.0, 45.0, 45.0]
        
        print(f"Toma actual: {shot_config['name']}")
        print(f"Descripción: {shot_config['description']}")
        print(f"Escala aplicada: {model.scale[0]}x")

# Configurar modo de renderizado
rend.primitiveType = TRIANGLES_TEXTURED

print("=== PHOTOSHOOT - LAB 3: CAMERAS & TEXTURES ===")
print("Controles:")
print("1-4: Cambiar entre las diferentes tomas")
print("Q/W/E/T: Cambiar entre modelos (Q=Plataforma, W=ChainChomp, E=Darunai, T=KoopaTroopa)")
print("ESC: Salir")
print("R: Activar/desactivar rotación automática")
print()
print(f"Modelo actual: {model_names[current_model_index]}")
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
            
            # Controles para cambiar entre modelos
            elif event.key == pygame.K_q:
                change_model(0)  # Plataforma
            elif event.key == pygame.K_w:
                change_model(1)  # ChainChomp
            elif event.key == pygame.K_e:
                change_model(2)  # Darunai
            elif event.key == pygame.K_t:
                change_model(3)  # KoopaTroopa
            
            elif event.key == pygame.K_r:
                auto_rotate = not auto_rotate
                print(f"Rotación automática: {'ON' if auto_rotate else 'OFF'}")
    
    # Rotación automática si está activada
    if auto_rotate:
        model.rotation[1] += rotation_speed * deltaTime  # Rotación en Y
    
    # Renderizar escena
    rend.glClear()
    rend.glRender()
    
    pygame.display.flip()

pygame.quit()
