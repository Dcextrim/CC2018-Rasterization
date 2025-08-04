#Archivo para la lista de shaders

import numpy as np # importar numpy para operaciones matematicas
import math
import random

def vertexShader(vertex, **kwargs):
    #Se lleva a cabo por vertice

    modelMatrix = kwargs["modelMatrix"] #Obtener la matriz del modelo

    vt = [vertex[0],
          vertex[1],
          vertex[2],
          1] #Agregar el 1 para que sea un vector de 4 dimensiones
    
    vt = modelMatrix @ vt #Multiplicar la matriz del modelo por el vertice

    vt = vt.tolist()[0] #Convertir el resultado a una lista

    vt = [vt[0] / vt[3], #Dividir por la cuarta componente para normalizar
            vt[1] / vt[3], 
            vt[2] / vt[3]] #Dividir por la cuarta componente para normalizar
    return vt #Devolver el vertice transformado

def vertexShaderMVP(vertex, **kwargs):
    """Vertex shader que aplica las matrices Model, View, Projection y Viewport"""
    modelMatrix = kwargs.get("modelMatrix")
    viewMatrix = kwargs.get("viewMatrix")
    projectionMatrix = kwargs.get("projectionMatrix")  
    viewportMatrix = kwargs.get("viewportMatrix")
    
    # Vector de posición homogéneo
    vt = np.array([vertex[0], vertex[1], vertex[2], 1.0])
    
    # Aplicar transformaciones en orden: Model -> View -> Projection
    if modelMatrix is not None:
        vt = modelMatrix @ vt
    
    if viewMatrix is not None:
        vt = viewMatrix @ vt
    
    if projectionMatrix is not None:
        vt = projectionMatrix @ vt
    
    # Perspectiva divide (homogeneous divide)
    if vt[3] != 0:
        vt = vt / vt[3]
    
    # Aplicar transformación de viewport
    if viewportMatrix is not None:
        vt = viewportMatrix @ vt
    
    # Convertir de vuelta a lista y devolver solo x, y, z
    result = vt.tolist()[0] if hasattr(vt, 'tolist') else vt.tolist()
    return [result[0], result[1], result[2]]

def vertexShaderWithTexture(vertex, **kwargs):
    """Vertex shader para vértices con coordenadas de textura y normales"""
    modelMatrix = kwargs["modelMatrix"]
    
    # Extraer posición (primeros 3 elementos)
    pos = [vertex[0], vertex[1], vertex[2], 1]
    
    # Transformar posición
    transformed_pos = modelMatrix @ pos
    transformed_pos = transformed_pos.tolist()[0]
    
    # Normalizar coordenadas homogéneas
    final_pos = [transformed_pos[0] / transformed_pos[3],
                 transformed_pos[1] / transformed_pos[3], 
                 transformed_pos[2] / transformed_pos[3]]
    
    # Agregar coordenadas de textura y normales sin transformar
    # Formato: [x, y, z, u, v, nx, ny, nz]
    result = final_pos + vertex[3:]  # Agregar u, v, nx, ny, nz
    
    return result

def vertexShaderWithTextureMVP(vertex, **kwargs):
    """Vertex shader para vértices con texturas usando matrices MVP"""
    modelMatrix = kwargs.get("modelMatrix")
    viewMatrix = kwargs.get("viewMatrix") 
    projectionMatrix = kwargs.get("projectionMatrix")
    viewportMatrix = kwargs.get("viewportMatrix")
    
    # Extraer posición (primeros 3 elementos) y crear vector homogéneo
    vt = np.array([vertex[0], vertex[1], vertex[2], 1.0])
    
    # Aplicar transformaciones Model -> View -> Projection
    if modelMatrix is not None:
        vt = modelMatrix @ vt
    
    if viewMatrix is not None:
        vt = viewMatrix @ vt
    
    if projectionMatrix is not None:
        vt = projectionMatrix @ vt
    
    # Perspectiva divide (homogeneous divide)
    if vt[3] != 0:
        vt = vt / vt[3]
    
    # Aplicar transformación de viewport
    if viewportMatrix is not None:
        vt = viewportMatrix @ vt
    
    # Convertir posición transformada a lista
    result = vt.tolist()[0] if hasattr(vt, 'tolist') else vt.tolist()
    final_pos = [result[0], result[1], result[2]]
    
    # Agregar coordenadas de textura y normales sin transformar
    # Formato: [x, y, z, u, v, nx, ny, nz]
    return final_pos + vertex[3:]  # Agregar u, v, nx, ny, nz

def flatShader(**kwargs):
    """
    Flat shader que calcula la iluminación usando el producto punto entre
    la normal de la superficie y la dirección de la luz.
    
    La intensidad de la luz sobre una superficie es: I = N • L
    Donde:
    I es intensidad
    N es la normal de la superficie  
    L es la dirección de la luz
    """
    A, B, C = kwargs["verts"]
    r, g, b = kwargs["pixelColor"]
    dirLight = kwargs["dirLight"]

    # Extraer las normales de cada vértice (índices 3, 4, 5)
    nA = [A[3], A[4], A[5]]
    nB = [B[3], B[4], B[5]]
    nC = [C[3], C[4], C[5]]

    # Calcular la normal promedio del triángulo
    normal = [(nA[0] + nB[0] + nC[0]) / 3,
              (nA[1] + nB[1] + nC[1]) / 3,
              (nA[2] + nB[2] + nC[2]) / 3]

    # Calcular intensidad: normal DOT -dirLight
    # Se niega dirLight para que vaya de la superficie hacia la luz
    intensity = np.dot(normal, -np.array(dirLight))
    intensity = max(0, min(1, intensity))  # Clamp entre 0 y 1

    # Aplicar la intensidad al color
    r *= intensity
    g *= intensity
    b *= intensity

    # Asegurar que los valores finales estén en rango [0, 1]
    r = max(0, min(1, r))
    g = max(0, min(1, g))
    b = max(0, min(1, b))

    return [r, g, b]

def textureShader(**kwargs):
    """
    Shader que aplica texturas usando coordenadas UV y iluminación básica
    """
    A, B, C = kwargs["verts"]
    barycentrics = kwargs.get("barycentrics", [1/3, 1/3, 1/3])
    material = kwargs.get("material", None)
    dirLight = kwargs.get("dirLight", [0, 0, -1])
    
    u, v, w = barycentrics
    
    # Interpolar coordenadas de textura usando coordenadas baricéntricas
    # Formato de vértice: [x, y, z, u, v, nx, ny, nz]
    tex_u = u * A[3] + v * B[3] + w * C[3]
    tex_v = u * A[4] + v * B[4] + w * C[4]
    
    # Verificar que las coordenadas UV estén en un rango razonable
    if abs(tex_u) > 10 or abs(tex_v) > 10:
        # Si las coordenadas UV son demasiado grandes, usar color por defecto
        texture_color = [0.8, 0.8, 0.8]
    elif material and material.diffuse_map:
        texture_color = material.get_diffuse_color(tex_u, tex_v)
    else:
        # Color por defecto si no hay textura
        texture_color = [0.8, 0.8, 0.8]
    
    # Interpolar normales
    normal_x = u * A[5] + v * B[5] + w * C[5]
    normal_y = u * A[6] + v * B[6] + w * C[6]
    normal_z = u * A[7] + v * B[7] + w * C[7]
    
    normal = [normal_x, normal_y, normal_z]
    
    # Calcular iluminación básica
    intensity = np.dot(normal, -np.array(dirLight))
    intensity = max(0.6, min(1.0, intensity))  # Ambient mínimo del 60% para texturas más brillantes
    
    # Aplicar iluminación al color de la textura
    final_color = [texture_color[i] * intensity for i in range(3)]
    
    # Clamp valores
    final_color = [max(0, min(1, c)) for c in final_color]
    
    return final_color

def fireflyShader(**kwargs):
    """
    Shader que muestra un patron de lineas usando una textura de emisión
    y variación senoidal en el tiempo.
    """
    A, B, C = kwargs["verts"]
    barycentrics = kwargs.get("barycentrics", [1/3, 1/3, 1/3])
    material = kwargs.get("material", None)
    time = kwargs.get("time", 0)
    
    u, v, w = barycentrics
    
    # Interpolación UV
    tex_u = u * A[3] + v * B[3] + w * C[3]
    tex_v = u * A[4] + v * B[4] + w * C[4]

    # Color base
    if material and material.diffuse_map:
        base_color = material.get_diffuse_color(tex_u, tex_v)
    else:
        base_color = [0.1, 0.1, 0.1]  # fondo oscuro

    # Mapa de emisión
    if material and hasattr(material, 'emission_map') and material.emission_map:
        emission_color = material.emission_map.get_color(tex_u, tex_v)
    else:
        emission_color = [1.0, 1.0, 0.3]  # color cálido por defecto

    # Parpadeo senoidal con offset aleatorio por tex coords
    flicker = math.sin(time * 5 + tex_u * 10 + tex_v * 10)
    flicker = max(0, flicker) ** 2  # Suavizar

    # Aplicar emisión al color base
    final_color = [
        min(1, base_color[0] + emission_color[0] * flicker),
        min(1, base_color[1] + emission_color[1] * flicker),
        min(1, base_color[2] + emission_color[2] * flicker)
    ]
    
    return final_color


def hologramShader(**kwargs):
    """
    Shader de holograma avanzado que simula un efecto holográfico con:
    - Líneas horizontales tipo glitch animadas
    - Distorsión visual con interferencia
    - Color azul brillante con bordes eléctricos
    - Mezcla con textura original (40% holograma, 60% textura)
    """
    A, B, C = kwargs["verts"]
    u, v, w = kwargs.get("barycentrics", [1/3, 1/3, 1/3])
    time = kwargs.get("time", 0)
    material = kwargs.get("material", None)

    # Interpolar coordenadas UV
    tex_u = u * A[3] + v * B[3] + w * C[3]
    tex_v = u * A[4] + v * B[4] + w * C[4]

    # Obtener color de textura original si existe
    if material and material.diffuse_map:
        texture_color = material.get_diffuse_color(tex_u, tex_v)
    else:
        texture_color = [0.7, 0.7, 0.7]  # Color base gris si no hay textura

    # === EFECTO DE LÍNEAS HORIZONTALES GLITCH ===
    # Líneas animadas que se mueven verticalmente
    scan_lines = (tex_v * 25 + time * 8) % 1.0
    line_pattern = int(scan_lines * 4) % 2  # Líneas más densas
    
    # Interferencia adicional con múltiples frecuencias
    interference1 = math.sin((tex_v + time * 2) * 40) * 0.15
    interference2 = math.sin((tex_v * 3 + time * 5) * 25) * 0.08
    glitch_offset = interference1 + interference2

    # === DISTORSIÓN HORIZONTAL ===
    # Simula distorsión de señal holográfica
    horizontal_distort = math.sin((tex_u + time) * 15) * 0.05
    
    # === COLORES DEL HOLOGRAMA ===
    base_intensity = 0.3 + glitch_offset + horizontal_distort
    
    # Dos tonos de azul alternantes según las líneas
    if line_pattern == 0:
        # Azul brillante eléctrico
        hologram_color = [
            0.1 + abs(glitch_offset) * 0.3,  # R: Toque de blanco en los picos
            0.4 + base_intensity,             # G: Verde-azul
            0.9 + base_intensity * 0.5        # B: Azul dominante
        ]
    else:
        # Azul más oscuro con toque cian
        hologram_color = [
            0.0,                              # R: Sin rojo
            0.6 + base_intensity,             # G: Más verde (efecto cian)
            0.8 + base_intensity * 0.3        # B: Azul intenso
        ]

    # === EFECTO DE BORDES ELÉCTRICOS ===
    # Intensificar en los bordes de las líneas de escaneo
    edge_factor = abs(scan_lines - 0.5) * 2  # 0 en el centro, 1 en los bordes
    electric_boost = edge_factor * 0.4
    
    hologram_color[1] += electric_boost  # Intensificar verde para efecto eléctrico
    hologram_color[2] += electric_boost * 0.5  # Intensificar azul

    # === PULSACIÓN GENERAL ===
    # Efecto de pulsación suave para simular energía del holograma
    pulse = (math.sin(time * 3) + 1) * 0.5  # Normalizado entre 0 y 1
    pulse_intensity = 0.8 + pulse * 0.2  # Entre 0.8 y 1.0

    # Aplicar pulsación
    hologram_color = [c * pulse_intensity for c in hologram_color]

    # === MEZCLA CON TEXTURA ORIGINAL ===
    # 40% holograma, 60% textura para mantener detalles visibles
    hologram_weight = 0.4
    texture_weight = 0.6
    
    final_color = [
        hologram_color[0] * hologram_weight + texture_color[0] * texture_weight,
        hologram_color[1] * hologram_weight + texture_color[1] * texture_weight,
        hologram_color[2] * hologram_weight + texture_color[2] * texture_weight
    ]

    # Clamp valores para asegurar rango válido [0, 1]
    final_color = [max(0, min(1, c)) for c in final_color]

    return final_color

def dissolveShader(**kwargs):
    """
    Shader de disolución que simula desintegración del objeto con:
    - Máscara de disolución usando ruido procedural
    - Parámetro threshold animado por tiempo
    - Bordes brillantes en área de disolución
    - Preservación de textura original en partes no disueltas
    - Efectos de chispas en los bordes
    """
    A, B, C = kwargs["verts"]
    u, v, w = kwargs.get("barycentrics", [1/3, 1/3, 1/3])
    time = kwargs.get("time", 0)
    material = kwargs.get("material", None)
    
    # Interpolar coordenadas UV
    tex_u = u * A[3] + v * B[3] + w * C[3]
    tex_v = u * A[4] + v * B[4] + w * C[4]
    
    # === GENERACIÓN DE RUIDO PROCEDURAL ===
    # Función de ruido basada en coordenadas UV y seno/coseno
    def noise(x, y, scale=1.0):
        # Combinar múltiples frecuencias para ruido más interesante
        n1 = math.sin(x * 12.0 * scale + y * 8.0 * scale) * 0.5
        n2 = math.sin(x * 23.0 * scale - y * 15.0 * scale) * 0.3
        n3 = math.cos(x * 17.0 * scale + y * 21.0 * scale) * 0.2
        return (n1 + n2 + n3 + 1.0) * 0.5  # Normalizar a [0, 1]
    
    # === MÁSCARA DE DISOLUCIÓN ===
    # Generar patrón de ruido con múltiples escalas
    noise_value = noise(tex_u, tex_v, 1.0) * 0.6 + noise(tex_u, tex_v, 2.5) * 0.4
    
    # Añadir variación vertical para disolución desde abajo
    vertical_bias = tex_v  # 0 en la parte inferior, 1 en la superior
    
    # Combinar ruido con sesgo vertical
    dissolve_mask = noise_value * 0.7 + vertical_bias * 0.3
    
    # === THRESHOLD ANIMADO ===
    # El threshold se anima con el tiempo para crear disolución progresiva
    base_threshold = (math.sin(time * 0.3) + 1.0) * 0.5  # Oscila entre 0 y 1 más lentamente
    # Ajustar para que la disolución sea más gradual
    threshold = base_threshold * 1.1 - 0.05  # Rango de -0.05 a 1.05
    
    # === DETECCIÓN DE BORDES ===
    # Calcular distancia al borde de disolución
    edge_distance = abs(dissolve_mask - threshold)
    edge_width = 0.15  # Ancho del borde brillante
    
    # === DESCARTAR FRAGMENTOS DISUELTOS ===
    if dissolve_mask < threshold:
        # En un rasterizador real usaríamos 'discard'
        # Aquí retornamos negro/transparente
        return [0.0, 0.0, 0.0]
    
    # === OBTENER COLOR BASE DE TEXTURA ===
    if material and material.diffuse_map:
        base_color = material.get_diffuse_color(tex_u, tex_v)
    else:
        base_color = [0.8, 0.6, 0.4]  # Color base si no hay textura
    
    # === EFECTO DE BORDE BRILLANTE ===
    edge_glow = [0.0, 0.0, 0.0]
    
    if edge_distance < edge_width:
        # Intensidad del borde (más fuerte cerca del límite)
        edge_intensity = 1.0 - (edge_distance / edge_width)
        edge_intensity = edge_intensity ** 2  # Curva más dramática
        
        # === COLORES DEL BORDE (EFECTO DE FUEGO/ENERGÍA) ===
        # Borde interior: amarillo/blanco caliente
        # Borde exterior: naranja/rojo
        inner_intensity = max(0, edge_intensity - 0.5) * 2.0
        outer_intensity = min(1, edge_intensity * 2.0)
        
        # Color interno (centro del borde) - amarillo/blanco
        inner_color = [1.0, 1.0, 0.8]  # Amarillo casi blanco
        # Color externo (bordes del borde) - naranja/rojo
        outer_color = [1.0, 0.3, 0.1]  # Naranja rojizo
        
        # Mezclar colores del borde
        edge_glow = [
            inner_color[0] * inner_intensity + outer_color[0] * outer_intensity,
            inner_color[1] * inner_intensity + outer_color[1] * outer_intensity,
            inner_color[2] * inner_intensity + outer_color[2] * outer_intensity
        ]
        
        # === EFECTO DE CHISPAS (RUIDO EN EL BORDE) ===
        # Añadir ruido aleatorio para simular chispas
        spark_noise = noise(tex_u * 50 + time * 5, tex_v * 50 - time * 3, 1.0)
        spark_intensity = edge_intensity * spark_noise
        
        if spark_intensity > 0.7:  # Solo chispas brillantes
            spark_color = [1.0, 0.8, 0.2]  # Amarillo chispeante
            edge_glow = [
                min(1.0, edge_glow[0] + spark_color[0] * spark_intensity * 0.5),
                min(1.0, edge_glow[1] + spark_color[1] * spark_intensity * 0.5),
                min(1.0, edge_glow[2] + spark_color[2] * spark_intensity * 0.5)
            ]
    
    # === COMBINAR COLORES ===
    # El borde brillante se superpone a la textura base
    final_color = [
        min(1.0, base_color[0] + edge_glow[0]),
        min(1.0, base_color[1] + edge_glow[1]),
        min(1.0, base_color[2] + edge_glow[2])
    ]
    
    # === EFECTO DE DESVANECIMIENTO CERCA DEL BORDE ===
    # Las partes muy cerca del threshold se vuelven más transparentes
    fade_distance = 0.05
    if edge_distance < fade_distance and dissolve_mask > threshold:
        fade_factor = edge_distance / fade_distance
        # Mezclar con color más oscuro para efecto de desvanecimiento
        dark_color = [c * 0.3 for c in base_color]
        final_color = [
            final_color[0] * fade_factor + dark_color[0] * (1 - fade_factor),
            final_color[1] * fade_factor + dark_color[1] * (1 - fade_factor),
            final_color[2] * fade_factor + dark_color[2] * (1 - fade_factor)
        ]
    
    # Clamp valores finales
    final_color = [max(0, min(1, c)) for c in final_color]
    
    return final_color


def asciiShader(verts, barycentrics, **kwargs):
    """
    Shader que convierte la apariencia del objeto en una representación basada en caracteres ASCII.
    
    Características:
    - Mapeo de intensidad a caracteres ASCII por densidad
    - Efecto de pixelado/cuadriculado de baja resolución
    - Simulación de texto ASCII usando valores de caracteres
    - Animación con parpadeo y efectos de glitch
    - Mezcla con textura original desaturada
    - Iluminación basada en normales
    - Soporte para materiales y texturas
    
    Args:
        verts: Lista de vértices [A, B, C] con formato [x, y, z, u, v, nx, ny, nz]
        barycentrics: Coordenadas baricéntricas [w0, w1, w2]
        **kwargs: Parámetros opcionales (material, time, dirLight, etc.)
    
    Returns:
        list: Color RGB [r, g, b] simulando caracteres ASCII
    """
    import math
    import random
    
    # Extraer parámetros
    material = kwargs.get('material', None)
    time = kwargs.get('time', 0.0)
    dirLight = kwargs.get('dirLight', [0, 0, 1])  # Luz direccional por defecto
    
    # Interpolar coordenadas UV
    u = (verts[0][3] * barycentrics[0] + 
         verts[1][3] * barycentrics[1] + 
         verts[2][3] * barycentrics[2])
    v = (verts[0][4] * barycentrics[0] + 
         verts[1][4] * barycentrics[1] + 
         verts[2][4] * barycentrics[2])
    
    # Interpolar normales
    nx = (verts[0][5] * barycentrics[0] + 
          verts[1][5] * barycentrics[1] + 
          verts[2][5] * barycentrics[2])
    ny = (verts[0][6] * barycentrics[0] + 
          verts[1][6] * barycentrics[1] + 
          verts[2][6] * barycentrics[2])
    nz = (verts[0][7] * barycentrics[0] + 
          verts[1][7] * barycentrics[1] + 
          verts[2][7] * barycentrics[2])
    
    # Normalizar el vector normal
    normal_length = math.sqrt(nx*nx + ny*ny + nz*nz)
    if normal_length > 0:
        nx /= normal_length
        ny /= normal_length
        nz /= normal_length
    
    # === CARACTERES ASCII ORDENADOS POR DENSIDAD ===
    # De menos denso (espacios) a más denso (símbolos sólidos)
    ascii_chars = [' ', '.', ':', '-', '=', '+', '*', '#', '%', '@']
    ascii_values = []
    
    # Convertir caracteres a valores de intensidad normalizados
    for char in ascii_chars:
        # Usar el valor ASCII normalizado como intensidad
        intensity = ord(char) / 255.0
        ascii_values.append(intensity)
    
    # === OBTENER COLOR BASE ===
    # Obtener color de la textura si está disponible
    if material and material.diffuse_map:
        base_color = material.get_diffuse_color(u, v)
    else:
        # Color base neutro para ASCII
        base_color = [0.8, 0.8, 0.8]
    
    # === EFECTO DE BAJA RESOLUCIÓN (PIXELADO) ===
    # Escala para el efecto cuadriculado
    ascii_scale = 16.0  # Más alto = bloques más grandes
    
    # Dividir UV en bloques grandes
    block_u = math.floor(u * ascii_scale) / ascii_scale
    block_v = math.floor(v * ascii_scale) / ascii_scale
    
    # Usar las coordenadas del bloque para cálculos uniformes dentro del bloque
    block_center_u = block_u + 0.5 / ascii_scale
    block_center_v = block_v + 0.5 / ascii_scale
    
    # === CÁLCULO DE INTENSIDAD DE LUZ ===
    # Calcular iluminación básica usando producto punto entre normal y luz
    light_intensity = max(0.0, nx * dirLight[0] + ny * dirLight[1] + nz * dirLight[2])
    
    # Añadir luz ambiental
    ambient_light = 0.3
    total_light = light_intensity * 0.7 + ambient_light
    
    # Combinar con el brillo promedio del color base
    color_brightness = (base_color[0] + base_color[1] + base_color[2]) / 3.0
    
    # Intensidad final combinando iluminación y color
    final_intensity = (total_light * 0.6 + color_brightness * 0.4)
    
    # === EFECTOS DE ANIMACIÓN ===
    # Parpadeo de caracteres
    flicker_freq = 8.0
    flicker = (math.sin(time * flicker_freq + block_u * 10.0 + block_v * 8.0) * 0.5 + 0.5)
    flicker_intensity = 0.15  # Intensidad del parpadeo
    
    # Efecto de glitch aleatorio
    glitch_seed = int((block_u * 1000 + block_v * 500 + time * 2.0) * 100) % 1000
    random.seed(glitch_seed)
    glitch_factor = 1.0
    
    # Glitch ocasional (5% de probabilidad)
    if random.random() < 0.05:
        glitch_factor = random.uniform(0.3, 1.5)
        # Alternar caracteres durante glitch
        final_intensity = random.uniform(0.0, 1.0)
    
    # Aplicar parpadeo
    final_intensity = final_intensity * (1.0 + flicker * flicker_intensity) * glitch_factor
    final_intensity = max(0.0, min(1.0, final_intensity))
    
    # === MAPEO A CARÁCTER ASCII ===
    # Mapear intensidad al índice del carácter correspondiente
    char_index = int(final_intensity * (len(ascii_chars) - 1))
    char_index = max(0, min(len(ascii_chars) - 1, char_index))
    
    # Obtener el carácter y su valor de intensidad
    selected_char = ascii_chars[char_index]
    char_intensity = ascii_values[char_index]
    
    # === SIMULACIÓN VISUAL DEL CARÁCTER ===
    # Usar el valor ASCII como base para la intensidad visual
    
    # Patrón dentro del bloque para simular la forma del carácter
    # Posición relativa dentro del bloque (0-1)
    in_block_u = (u * ascii_scale) % 1.0
    in_block_v = (v * ascii_scale) % 1.0
    
    # Crear patrones diferentes según el carácter
    char_pattern = 1.0
    
    if selected_char == ' ':
        char_pattern = 0.1  # Muy tenue
    elif selected_char == '.':
        # Punto en el centro
        center_dist = math.sqrt((in_block_u - 0.5)**2 + (in_block_v - 0.5)**2)
        char_pattern = 0.8 if center_dist < 0.15 else 0.2
    elif selected_char == ':':
        # Dos puntos verticales
        if abs(in_block_u - 0.5) < 0.1:
            if (0.2 < in_block_v < 0.35) or (0.65 < in_block_v < 0.8):
                char_pattern = 0.9
            else:
                char_pattern = 0.3
        else:
            char_pattern = 0.2
    elif selected_char == '-':
        # Línea horizontal
        if abs(in_block_v - 0.5) < 0.1:
            char_pattern = 0.9
        else:
            char_pattern = 0.3
    elif selected_char == '=':
        # Dos líneas horizontales
        if abs(in_block_v - 0.35) < 0.08 or abs(in_block_v - 0.65) < 0.08:
            char_pattern = 0.9
        else:
            char_pattern = 0.3
    elif selected_char == '+':
        # Cruz
        if abs(in_block_v - 0.5) < 0.1 or abs(in_block_u - 0.5) < 0.1:
            char_pattern = 0.9
        else:
            char_pattern = 0.4
    elif selected_char == '*':
        # Asterisco (cruz + diagonales)
        center_u = abs(in_block_u - 0.5)
        center_v = abs(in_block_v - 0.5)
        is_cross = center_v < 0.1 or center_u < 0.1
        is_diagonal = abs(center_u - center_v) < 0.1 or abs(center_u + center_v - 1.0) < 0.1
        
        if (is_cross or is_diagonal) and (center_u < 0.4 and center_v < 0.4):
            char_pattern = 0.95
        else:
            char_pattern = 0.4
    elif selected_char == '#':
        # Cuadrícula densa
        grid_u = in_block_u * 4.0
        grid_v = in_block_v * 4.0
        if (grid_u % 1.0 < 0.3) or (grid_v % 1.0 < 0.3):
            char_pattern = 0.95
        else:
            char_pattern = 0.6
    elif selected_char == '%':
        # Patrón complejo
        dot1 = math.sqrt((in_block_u - 0.2)**2 + (in_block_v - 0.2)**2) < 0.1
        dot2 = math.sqrt((in_block_u - 0.8)**2 + (in_block_v - 0.8)**2) < 0.1
        line = abs((in_block_u - in_block_v)) < 0.05
        
        if dot1 or dot2 or line:
            char_pattern = 0.95
        else:
            char_pattern = 0.5
    elif selected_char == '@':
        # Casi sólido con variación
        noise = (math.sin(in_block_u * 20.0) + math.cos(in_block_v * 15.0)) * 0.1
        char_pattern = 0.9 + noise
    
    # === COLORIZACIÓN ===
    # Crear color ASCII basado en el patrón del carácter
    ascii_color = [char_pattern, char_pattern, char_pattern]
    
    # Añadir matiz del color original desaturado
    desaturated_color = [
        base_color[0] * 0.3 + 0.7 * color_brightness,
        base_color[1] * 0.3 + 0.7 * color_brightness,
        base_color[2] * 0.3 + 0.7 * color_brightness
    ]
    
    # Mezclar color ASCII con color desaturado
    mix_factor = 0.7  # Más peso al efecto ASCII
    final_color = [
        ascii_color[0] * mix_factor + desaturated_color[0] * (1 - mix_factor),
        ascii_color[1] * mix_factor + desaturated_color[1] * (1 - mix_factor),
        ascii_color[2] * mix_factor + desaturated_color[2] * (1 - mix_factor)
    ]
    
    # === EFECTOS ADICIONALES ===
    # Simular el contraste típico de arte ASCII
    contrast = 1.3
    for i in range(3):
        final_color[i] = ((final_color[i] - 0.5) * contrast + 0.5)
    
    # Efecto de terminal (ligeramente verdoso)
    terminal_tint = [0.9, 1.0, 0.9]
    for i in range(3):
        final_color[i] *= terminal_tint[i]
    
    # Añadir un poco de ruido para simular imperfecciones de terminal
    noise_intensity = 0.05
    noise_seed = int((u * 1000 + v * 500 + time * 50) * 100) % 1000
    random.seed(noise_seed)
    noise = (random.random() - 0.5) * noise_intensity
    
    for i in range(3):
        final_color[i] += noise
    
    # === NORMALIZACIÓN FINAL ===
    # Asegurar que los valores estén en rango [0,1]
    final_color = [max(0.0, min(1.0, c)) for c in final_color]
    
    return final_color
