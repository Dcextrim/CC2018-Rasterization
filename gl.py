#Graphics Library (gl.py)
import random
import numpy as np
import pygame

POINTS = 0
LINES = 1
TRIANGLES = 2
TRIANGLES_SOLID = 3
TRIANGLES_TEXTURED = 4
TRIANGLES_FIREFLY = 5
TRIANGLES_HOLOGRAM = 6
TRIANGLES_DISSOLVE = 7
TRIANGLES_ASCII = 8
TRIANGLES_MULTI_SHADER = 9  # Nuevo modo: cada modelo con shader diferente

class Renderer(object):
    def __init__(self, screen):
        # Guarda la referencia a la pantalla de Pygame
        self.screen = screen
        # Obtiene las dimensiones de la pantalla (ancho y alto)
        _, _, self.width, self.height = self.screen.get_rect()

        # Configura el color de dibujo por defecto (blanco)
        self.glColor(1, 1, 1)
        # Configura el color de fondo por defecto (negro)
        self.glClearColor(0, 0, 0)

        # Imagen de fondo (inicializar antes de glClear)
        self.backgroundImage = None
        self.backgroundPixels = None

        # Limpia la pantalla con el color de fondo
        self.glClear()

        self.primitiveType = TRIANGLES

        self.models = []

        self.activeModelMatrix = None
        self.activeVertexShader = None
        self.activeFragmentShader = None
        self.activeModel = None  # Modelo actualmente siendo renderizado
        
        # Colores aleatorios para cada triángulo (se generan una vez)
        self.triangleColors = []
        
        # Z-buffer para manejo de profundidad
        self.zBuffer = []
        
        # Luz direccional para shaders (dirección desde la superficie hacia la luz)
        self.dirLight = [-0.5, -0.5, 1]  # Luz diagonal desde arriba y adelante
        
        # Tiempo para shaders animados
        self.time = 0.0
        
    def loadBackgroundImage(self, imagePath):
        """Carga una imagen de fondo desde un archivo"""
        try:
            # Cargar la imagen usando pygame
            self.backgroundImage = pygame.image.load(imagePath)
            # Escalar la imagen para que coincida con las dimensiones de la pantalla
            self.backgroundImage = pygame.transform.scale(self.backgroundImage, (self.width, self.height))
            
            # Extraer los píxeles de la imagen para el frameBuffer
            self.backgroundPixels = []
            for y in range(self.height):
                row = []
                for x in range(self.width):
                    color = self.backgroundImage.get_at((x, y))
                    # Convertir de 0-255 a 0-1 para el frameBuffer
                    normalized_color = [color.r / 255.0, color.g / 255.0, color.b / 255.0]
                    row.append(normalized_color)
                self.backgroundPixels.append(row)
            
            print(f"Imagen de fondo cargada: {imagePath}")
            return True
        except Exception as e:
            print(f"Error al cargar imagen de fondo: {e}")
            return False
        

    def glClearColor(self, r, g, b):
        # Asegura que los valores estén entre 0 y 1
        r = min(1, max(0, r))
        g = min(1, max(0, g))
        b = min(1, max(0, b))

        # Almacena el color de limpieza
        self.clearColor = [r, g, b]

    def glColor(self, r, g, b):
        # Asegura que los valores estén entre 0 y 1
        r = min(1, max(0, r))
        g = min(1, max(0, g))
        b = min(1, max(0, b))

        # Almacena el color actual de dibujo
        self.currColor = [r, g, b]

    def glClear(self):
        # Si hay una imagen de fondo, la dibuja
        if self.backgroundImage is not None and self.backgroundPixels is not None:
            # Dibuja la imagen de fondo en pygame
            self.screen.blit(self.backgroundImage, (0, 0))
            
            # Inicializa el frameBuffer con los píxeles de la imagen de fondo
            self.frameBuffer = [[self.backgroundPixels[y][x] for y in range(self.height)] 
                               for x in range(self.width)]
        else:
            # Comportamiento original: color sólido
            # Convierte el color de 0-1 a 0-255 para Pygame
            color = [int(i * 255) for i in self.clearColor]
            # Llena toda la pantalla con el color de fondo
            self.screen.fill(color)

            # Inicializa el frameBuffer con el color de limpieza
            self.frameBuffer = [[self.clearColor for y in range(self.height)] 
                               for x in range(self.width)]
        
        # Inicializa el Z-buffer con valores muy grandes (lejos)
        self.zBuffer = [[float('inf') for y in range(self.height)] 
                       for x in range(self.width)]

    def glPoint(self, x, y, color=None):
        # Redondea las coordenadas a enteros
        x = round(x)
        y = round(y)

        # Verifica que el punto esté dentro de los límites de la pantalla
        if (0 <= x < self.width) and (0 <= y < self.height):
            # Usa el color especificado o el color actual
            if color is None:
                color = self.currColor
            
            # Convierte el color de 0-1 a 0-255 para Pygame
            pygame_color = [int(i * 255) for i in color]

            # Dibuja el punto en Pygame (invierte Y porque Pygame usa origen arriba-izquierda)
            self.screen.set_at((x, self.height - 1 - y), pygame_color)

            # Almacena el color en el frameBuffer para exportar (mantén formato 0-1)
            self.frameBuffer[x][y] = color

    def glLine(self, p0, p1, color=None):
        # Extrae las coordenadas de los puntos
        x0 = p0[0]
        x1 = p1[0]
        y0 = p0[1]
        y1 = p1[1]

        # Si ambos puntos son iguales, solo dibuja un punto
        if x0 == x1 and y0 == y1:
            self.glPoint(x0, y0, color)
            return
        
        # Calcula las diferencias absolutas
        dy = abs(y1 - y0)  # Diferencia en Y
        dx = abs(x1 - x0)  # Diferencia en X

        # Determina si la línea es más vertical que horizontal
        steep = dy > dx

        # Si la línea es "steep" (empinada), intercambia X y Y
        # Esto permite usar el mismo algoritmo para líneas horizontales y verticales
        if steep:
            x0, y0 = y0, x0
            x1, y1 = y1, x1

        # Asegura que siempre dibujemos de izquierda a derecha
        if x0 > x1:
            x0, x1 = x1, x0
            y0, y1 = y1, y0

        # Recalcula las diferencias después de los intercambios
        dy = abs(y1 - y0)
        dx = abs(x1 - x0)

        # Variables para el algoritmo de Bresenham
        offset = 0      # Acumulador de error
        limit = 0.5     # Umbral para decidir cuándo incrementar Y
        m = dy / dx     # Pendiente (siempre <= 1 después del manejo de steep)
        y = y0          # Posición Y actual

        # Itera a través de todas las posiciones X
        for x in range(round(x0), round(x1) + 1):
            # Dibuja el punto, considerando si se intercambiaron las coordenadas
            if steep:
                # Si era steep, intercambia de vuelta X y Y
                self.glPoint(y, x, color or self.currColor)
            else:
                # Coordenadas normales
                self.glPoint(x, y, color or self.currColor)

            # Acumula el error basado en la pendiente
            offset += m

            # Si el error supera el umbral, avanza en Y
            if offset >= limit:
                # Determina la dirección del incremento en Y
                if y0 < y1:
                    y += 1  # Y crece
                else:
                    y -= 1  # Y decrece

                # Incrementa el umbral para la siguiente decisión
                limit += 1
    

    def glPolygon(self, puntos, color=None):
        # Recorre todos los puntos del polígono
        for i in range(len(puntos)):
            # Punto actual (donde inicia la línea)
            p0 = puntos[i]

            # Determina el siguiente punto para conectar
            if i == len(puntos) - 1:
                # Si se esta en el último punto, conecta con el primero para cerrar el polígono
                p1 = puntos[0]
            else:
                # Si no, conecta con el siguiente punto en la lista
                p1 = puntos[i + 1]
            
            # Dibuja la línea entre el punto actual y el siguiente
            # Usa el color especificado o el color actual por defecto
            self.glLine(p0, p1, color or self.currColor)

    def glFillPolygon(self, puntos, color = None):
        # Paso 1: ¿Qué rango de Y se necesita procesar?
        # Encuentra la Y más alta y más baja del polígono
        Ymax = int(max(p[1] for p in puntos))  # Coordenada Y máxima
        Ymin = int(min(p[1] for p in puntos))  # Coordenada Y mínima
        
        # Paso 2: Para cada Y en ese rango...
        for y in range(Ymin, Ymax + 1):  # +1 para incluir Ymax
            intersecciones = []

            for i in range(len(puntos)):
                # Punto actual del borde
                p0 = puntos[i]
                
                if i == len(puntos) - 1:
                    # Si es el último punto, conecta con el primero (cierra el polígono)
                    p1 = puntos[0]
                else:
                    # Si no, conecta con el siguiente punto
                    p1 = puntos[i + 1]
                
                # Paso 3: Encontrar intersecciones con los bordes
                # Verifica si la línea horizontal Y intersecta con este borde
                # Condición: Y debe estar entre las coordenadas Y de los dos puntos del borde
                if (p0[1] <= y < p1[1] or p1[1] <= y < p0[1]):
                    # Evita división por cero
                    if p1[1] != p0[1]:
                        # Calcula la coordenada X donde intersecta usando interpolación lineal
                        # Fórmula: x = x0 + (y - y0) * ((x1 - x0) / (y1 - y0))
                        inter = p0[0] + (p1[0] - p0[0]) * (y - p0[1]) / (p1[1] - p0[1])
                        intersecciones.append(inter)

            # Paso 4: Ordenar las intersecciones por X
            intersecciones.sort()

            # Paso 5: Rellenar entre pares
            # Procesa las intersecciones de 2 en 2 (par 0-1, par 2-3, etc.)
            for x in range(0, len(intersecciones), 2):
                # Verifica que existe el siguiente elemento del par
                if x + 1 < len(intersecciones):
                    x0 = int(intersecciones[x])
                    x1 = int(intersecciones[x + 1])

                    # Rellena todos los píxeles entre x0 y x1 en la línea Y actual
                    for x_pixel in range(x0, x1 + 1):  # +1 para incluir x1
                        # Dibuja cada píxel usando glPoint
                        self.glPoint(x_pixel, y, color)

    def glTriangleTextured(self, A, B, C, material=None):
        """Dibuja un triángulo con textura usando coordenadas baricéntricas"""
        # Calcular bounding box del triángulo
        min_x = int(min(A[0], B[0], C[0]))
        max_x = int(max(A[0], B[0], C[0]))
        min_y = int(min(A[1], B[1], C[1]))
        max_y = int(max(A[1], B[1], C[1]))
        
        # CLIPPING: Limitar el bounding box a los límites de la pantalla
        min_x = max(0, min_x)
        max_x = min(self.width - 1, max_x)
        min_y = max(0, min_y)
        max_y = min(self.height - 1, max_y)
        
        # Si el bounding box está completamente fuera de la pantalla, no dibujar nada
        if min_x > max_x or min_y > max_y:
            return
        
        # Para cada píxel en el bounding box
        for y in range(min_y, max_y + 1):
            for x in range(min_x, max_x + 1):
                # Verificar si el punto está dentro del triángulo
                coords = barycentricCoords(A, B, C, [x, y])
                if coords is not None:
                    u, v, w = coords
                    
                    # Interpolar profundidad Z
                    z = u * A[2] + v * B[2] + w * C[2]
                    
                    # Test de profundidad
                    if z < self.zBuffer[x][y]:
                        self.zBuffer[x][y] = z
                        
                        # Aplicar shader de textura
                        final_color = [0.8, 0.8, 0.8]  # Color por defecto
                        if self.activeFragmentShader:
                            final_color = self.activeFragmentShader(
                                verts=[A, B, C],
                                barycentrics=[u, v, w],
                                material=material,
                                dirLight=self.dirLight,
                                time=self.time
                            )
                        
                        self.glPoint(x, y, final_color)

    def glTriangle(self, A, B, C, color=None):
        # Usar el color proporcionado o generar uno aleatorio si no se proporciona
        if color is None:
            color = [random.random(), random.random(), random.random()]
        
        # Método usando coordenadas baricéntricas con Z-buffer
        # Calcular bounding box del triángulo
        min_x = int(min(A[0], B[0], C[0]))
        max_x = int(max(A[0], B[0], C[0]))
        min_y = int(min(A[1], B[1], C[1]))
        max_y = int(max(A[1], B[1], C[1]))
        
        # CLIPPING: Limitar el bounding box a los límites de la pantalla
        # Esto previene que se procesen píxeles fuera de la pantalla
        min_x = max(0, min_x)  # No menor que 0
        max_x = min(self.width - 1, max_x)  # No mayor que ancho - 1
        min_y = max(0, min_y)  # No menor que 0  
        max_y = min(self.height - 1, max_y)  # No mayor que alto - 1
        
        # Si el bounding box está completamente fuera de la pantalla, no dibujar nada
        if min_x > max_x or min_y > max_y:
            return
        
        # Para cada píxel en el bounding box, verificar si está dentro del triángulo
        for y in range(min_y, max_y + 1):
            for x in range(min_x, max_x + 1):
                # Verificar si el punto está dentro del triángulo usando coordenadas baricéntricas
                coords = barycentricCoords(A, B, C, [x, y])
                if coords is not None:
                    # El punto está dentro del triángulo
                    u, v, w = coords
                    
                    # Interpolar la profundidad Z usando coordenadas baricéntricas
                    z = u * A[2] + v * B[2] + w * C[2]
                    
                    # Test de profundidad: solo dibujar si está más cerca
                    if z < self.zBuffer[x][y]:
                        self.zBuffer[x][y] = z
                        
                        # Aplicar fragment shader si está disponible
                        final_color = color
                        if self.activeFragmentShader:
                            final_color = self.activeFragmentShader(
                                verts=[A, B, C],
                                pixelColor=color,
                                dirLight=self.dirLight,
                                time=self.time
                            )
                        
                        self.glPoint(x, y, final_color)

    def glRender(self): #Dibuja el contenido
        for model_index, model in enumerate(self.models):

            self.activeModelMatrix = model.GetModelMatrix() #Obtener la matriz del modelo
            self.activeVertexShader = model.vertexShader #Obtener el shader de vertices
            self.activeModel = model  # Mantener referencia al modelo actual
            self.activeModelIndex = model_index  # Mantener índice del modelo actual

            vertexBuffer = []

            # Determinar el tamaño de vértice (3 para xyz, 8 para xyz+uv+normal)
            vertex_size = 8 if len(model.vertices) > 0 and len(model.vertices) % 8 == 0 else 3
            
            for i in range(0, len(model.vertices), vertex_size): #Recorrer los vertices del modelo
                if vertex_size == 3:
                    # Vértices simples (x, y, z)
                    x = model.vertices[i]
                    y = model.vertices[i + 1]
                    z = model.vertices[i + 2]

                    if self.activeVertexShader: #Si hay un shader activo
                        x, y, z = self.activeVertexShader([x,y,z],
                                                          modelMatrix = self.activeModelMatrix)

                    vertexBuffer.append(x)
                    vertexBuffer.append(y)
                    vertexBuffer.append(z)
                else:
                    # Vértices con textura (x, y, z, u, v, nx, ny, nz)
                    vertex_data = model.vertices[i:i+vertex_size]
                    
                    if self.activeVertexShader: #Si hay un shader activo
                        transformed_vertex = self.activeVertexShader(vertex_data,
                                                                     modelMatrix = self.activeModelMatrix)
                        vertexBuffer.extend(transformed_vertex)
                    else:
                        vertexBuffer.extend(vertex_data)

            # Generar colores aleatorios para cada triángulo (solo la primera vez)
            vertex_offset = vertex_size  # Usar el tamaño correcto de vértice
            num_triangles = len(vertexBuffer) // (vertex_offset * 3)  # 3 vértices por triángulo
            if len(self.triangleColors) < num_triangles:
                self.triangleColors = []
                for _ in range(num_triangles):
                    color = [random.random(), random.random(), random.random()]
                    self.triangleColors.append(color)

            self.glDrawPrimitives(vertexBuffer, vertex_offset) #Llama a la funcion para dibujar las primitivas

    def glDrawPrimitives(self, buffer, vertexOffset): #Depende de la primitiva es lo que se dibuja
        
        # Resetear fragment shader por defecto
        self.activeFragmentShader = None
        
        # Reiniciar el índice de triángulo para cada modelo
        triangle_index = 0
        
        if self.primitiveType == POINTS: 
            for i in range(0, len(buffer), vertexOffset):
                x = buffer[i]
                y = buffer[i + 1]
                z = buffer[i + 2]
                self.glPoint(x, y)

        elif self.primitiveType == LINES: #Si dibujar lineas
            for i in range(0, len(buffer), vertexOffset * 3): #Recorrer los vertices del modelo
                for j in range(3):
                    x0 = buffer[i + vertexOffset * j + 0] #Primer punto
                    y0 = buffer[i + vertexOffset * j + 1] #Primer punto

                    x1 = buffer[i + vertexOffset * ((j + 1) % 3) + 0] #Segundo punto
                    y1 = buffer[i + vertexOffset * ((j + 1) % 3) + 1] #Segundo punto
                    self.glLine((x0, y0), (x1, y1))

        elif self.primitiveType == TRIANGLES: #Si dibujar triangulos
            for i in range(0, len(buffer), vertexOffset * 3):
                A = [ buffer[i + j + vertexOffset * 0] for j in range(vertexOffset) ]
                B = [ buffer[i + j + vertexOffset * 1] for j in range(vertexOffset) ]
                C = [ buffer[i + j + vertexOffset * 2] for j in range(vertexOffset) ]
                
                # Verificar que el triángulo no sea degenerado (área > 0)
                # Calcular área usando producto cruz
                v1 = [(B[0] - A[0]), (B[1] - A[1]), (B[2] - A[2])]
                v2 = [(C[0] - A[0]), (C[1] - A[1]), (C[2] - A[2])]
                
                # Producto cruz para calcular el área
                cross_product_magnitude = abs(v1[0]*v2[1] - v1[1]*v2[0])
                
                # Solo dibujar si el triángulo tiene área significativa
                if cross_product_magnitude > 1e-6:
                    # Usar el color pre-generado para este triángulo
                    color = self.triangleColors[triangle_index] if triangle_index < len(self.triangleColors) else [1, 1, 1]
                    self.glTriangle(A, B, C, color)
                
                triangle_index += 1

        elif self.primitiveType == TRIANGLES_SOLID: #Si dibujar triangulos de un solo color con flat shading
            from shaders import flatShader
            self.activeFragmentShader = flatShader
            
            solid_color = [0.8, 0.2, 0.6]  # Color base (rosa/magenta)
            
            for i in range(0, len(buffer), vertexOffset * 3):
                # Extraer vértices del buffer
                A = [ buffer[i + j + vertexOffset * 0] for j in range(vertexOffset) ]
                B = [ buffer[i + j + vertexOffset * 1] for j in range(vertexOffset) ]
                C = [ buffer[i + j + vertexOffset * 2] for j in range(vertexOffset) ]
                
                # Verificar que el triángulo no sea degenerado
                v1 = [(B[0] - A[0]), (B[1] - A[1]), (B[2] - A[2])]
                v2 = [(C[0] - A[0]), (C[1] - A[1]), (C[2] - A[2])]
                cross_product_magnitude = abs(v1[0]*v2[1] - v1[1]*v2[0])
                
                if cross_product_magnitude > 1e-6:
                    # Si los vértices no tienen normales (solo tienen x,y,z), calcular la normal del triángulo
                    if len(A) == 3:
                        # Calcular normal del triángulo usando producto cruz
                        
                        
                        # Vectores del triángulo
                        v1_np = np.array([B[0] - A[0], B[1] - A[1], B[2] - A[2]])
                        v2_np = np.array([C[0] - A[0], C[1] - A[1], C[2] - A[2]])
                        
                        # Normal usando producto cruz
                        normal = np.cross(v1_np, v2_np)
                        
                        # Normalizar el vector normal
                        normal_length = np.linalg.norm(normal)
                        if normal_length > 0:
                            normal = normal / normal_length
                        else:
                            normal = np.array([0, 0, 1])  # Normal por defecto
                        
                        # Agregar normales a los vértices
                        A.extend(normal.tolist())
                        B.extend(normal.tolist())
                        C.extend(normal.tolist())
                    
                    # Dibujar triángulo con shader
                    self.glTriangle(A, B, C, solid_color)

        elif self.primitiveType == TRIANGLES_TEXTURED: #Si dibujar triangulos con textura
            from shaders import textureShader
            self.activeFragmentShader = textureShader
            
            for i in range(0, len(buffer), vertexOffset * 3):
                # Extraer vértices del buffer (formato: x,y,z,u,v,nx,ny,nz)
                A = [ buffer[i + j + vertexOffset * 0] for j in range(vertexOffset) ]
                B = [ buffer[i + j + vertexOffset * 1] for j in range(vertexOffset) ]
                C = [ buffer[i + j + vertexOffset * 2] for j in range(vertexOffset) ]
                
                # Verificar que el triángulo no sea degenerado
                v1 = [(B[0] - A[0]), (B[1] - A[1]), (B[2] - A[2])]
                v2 = [(C[0] - A[0]), (C[1] - A[1]), (C[2] - A[2])]
                cross_product_magnitude = abs(v1[0]*v2[1] - v1[1]*v2[0])
                
                if cross_product_magnitude > 1e-6:
                    # Obtener el material para este triángulo del modelo activo
                    material = None
                    if self.activeModel and hasattr(self.activeModel, 'get_triangle_material'):
                        material = self.activeModel.get_triangle_material(triangle_index)
                    
                    # Dibujar triángulo con textura
                    self.glTriangleTextured(A, B, C, material)
                
                triangle_index += 1

        elif self.primitiveType == TRIANGLES_FIREFLY: #Si dibujar triangulos con firefly shader
            from shaders import fireflyShader
            self.activeFragmentShader = fireflyShader
            
            for i in range(0, len(buffer), vertexOffset * 3):
                # Extraer vértices del buffer (formato: x,y,z,u,v,nx,ny,nz)
                A = [ buffer[i + j + vertexOffset * 0] for j in range(vertexOffset) ]
                B = [ buffer[i + j + vertexOffset * 1] for j in range(vertexOffset) ]
                C = [ buffer[i + j + vertexOffset * 2] for j in range(vertexOffset) ]
                
                # Verificar que el triángulo no sea degenerado
                v1 = [(B[0] - A[0]), (B[1] - A[1]), (B[2] - A[2])]
                v2 = [(C[0] - A[0]), (C[1] - A[1]), (C[2] - A[2])]
                cross_product_magnitude = abs(v1[0]*v2[1] - v1[1]*v2[0])
                
                if cross_product_magnitude > 1e-6:
                    # Obtener el material para este triángulo del modelo activo
                    material = None
                    if self.activeModel and hasattr(self.activeModel, 'get_triangle_material'):
                        material = self.activeModel.get_triangle_material(triangle_index)
                    
                    # Dibujar triángulo con firefly shader
                    self.glTriangleTextured(A, B, C, material)
                
                triangle_index += 1

        elif self.primitiveType == TRIANGLES_HOLOGRAM: #Si dibujar triangulos con hologram shader
            from shaders import hologramShader
            self.activeFragmentShader = hologramShader
            
            for i in range(0, len(buffer), vertexOffset * 3):
                # Extraer vértices del buffer (formato: x,y,z,u,v,nx,ny,nz)
                A = [ buffer[i + j + vertexOffset * 0] for j in range(vertexOffset) ]
                B = [ buffer[i + j + vertexOffset * 1] for j in range(vertexOffset) ]
                C = [ buffer[i + j + vertexOffset * 2] for j in range(vertexOffset) ]
                
                # Verificar que el triángulo no sea degenerado
                v1 = [(B[0] - A[0]), (B[1] - A[1]), (B[2] - A[2])]
                v2 = [(C[0] - A[0]), (C[1] - A[1]), (C[2] - A[2])]
                cross_product_magnitude = abs(v1[0]*v2[1] - v1[1]*v2[0])
                
                if cross_product_magnitude > 1e-6:
                    # Obtener el material para este triángulo del modelo activo
                    material = None
                    if self.activeModel and hasattr(self.activeModel, 'get_triangle_material'):
                        material = self.activeModel.get_triangle_material(triangle_index)
                    
                    # Dibujar triángulo con hologram shader
                    self.glTriangleTextured(A, B, C, material)
                
                triangle_index += 1

        elif self.primitiveType == TRIANGLES_DISSOLVE: #Si dibujar triangulos con dissolve shader
            from shaders import dissolveShader
            self.activeFragmentShader = dissolveShader
            
            for i in range(0, len(buffer), vertexOffset * 3):
                # Extraer vértices del buffer (formato: x,y,z,u,v,nx,ny,nz)
                A = [ buffer[i + j + vertexOffset * 0] for j in range(vertexOffset) ]
                B = [ buffer[i + j + vertexOffset * 1] for j in range(vertexOffset) ]
                C = [ buffer[i + j + vertexOffset * 2] for j in range(vertexOffset) ]
                
                # Verificar que el triángulo no sea degenerado
                v1 = [(B[0] - A[0]), (B[1] - A[1]), (B[2] - A[2])]
                v2 = [(C[0] - A[0]), (C[1] - A[1]), (C[2] - A[2])]
                cross_product_magnitude = abs(v1[0]*v2[1] - v1[1]*v2[0])
                
                if cross_product_magnitude > 1e-6:
                    # Obtener el material para este triángulo del modelo activo
                    material = None
                    if self.activeModel and hasattr(self.activeModel, 'get_triangle_material'):
                        material = self.activeModel.get_triangle_material(triangle_index)
                    
                    # Dibujar triángulo con dissolve shader
                    self.glTriangleTextured(A, B, C, material)
                
                triangle_index += 1

        elif self.primitiveType == TRIANGLES_ASCII: #Si dibujar triangulos con ascii shader
            from shaders import asciiShader
            self.activeFragmentShader = asciiShader
            
            for i in range(0, len(buffer), vertexOffset * 3):
                # Extraer vértices del buffer (formato: x,y,z,u,v,nx,ny,nz)
                A = [ buffer[i + j + vertexOffset * 0] for j in range(vertexOffset) ]
                B = [ buffer[i + j + vertexOffset * 1] for j in range(vertexOffset) ]
                C = [ buffer[i + j + vertexOffset * 2] for j in range(vertexOffset) ]
                
                # Verificar que el triángulo no sea degenerado
                v1 = [(B[0] - A[0]), (B[1] - A[1]), (B[2] - A[2])]
                v2 = [(C[0] - A[0]), (C[1] - A[1]), (C[2] - A[2])]
                cross_product_magnitude = abs(v1[0]*v2[1] - v1[1]*v2[0])
                
                if cross_product_magnitude > 1e-6:
                    # Obtener el material para este triángulo del modelo activo
                    material = None
                    if self.activeModel and hasattr(self.activeModel, 'get_triangle_material'):
                        material = self.activeModel.get_triangle_material(triangle_index)
                    
                    # Dibujar triángulo con ascii shader
                    self.glTriangleTextured(A, B, C, material)
                
                triangle_index += 1

        elif self.primitiveType == TRIANGLES_MULTI_SHADER: #Multi-shader: cada modelo usa un shader diferente
            # Mapeo de índices de modelo a shaders
            shader_map = {
                0: 'firefly',    # Star
                1: 'hologram',   # ChainChomp  
                2: 'dissolve',   # FlyGuy
                3: 'ascii'       # KoopaTroopa
            }
            
            # Obtener el shader correspondiente al modelo activo
            model_index = getattr(self, 'activeModelIndex', 0) % 4
            shader_type = shader_map[model_index]
            
            # Importar y asignar el shader correspondiente
            if shader_type == 'firefly':
                from shaders import fireflyShader
                self.activeFragmentShader = fireflyShader
            elif shader_type == 'hologram':
                from shaders import hologramShader
                self.activeFragmentShader = hologramShader
            elif shader_type == 'dissolve':
                from shaders import dissolveShader
                self.activeFragmentShader = dissolveShader
            elif shader_type == 'ascii':
                from shaders import asciiShader
                self.activeFragmentShader = asciiShader
            
            for i in range(0, len(buffer), vertexOffset * 3):
                # Extraer vértices del buffer (formato: x,y,z,u,v,nx,ny,nz)
                A = [ buffer[i + j + vertexOffset * 0] for j in range(vertexOffset) ]
                B = [ buffer[i + j + vertexOffset * 1] for j in range(vertexOffset) ]
                C = [ buffer[i + j + vertexOffset * 2] for j in range(vertexOffset) ]
                
                # Verificar que el triángulo no sea degenerado
                v1 = [(B[0] - A[0]), (B[1] - A[1]), (B[2] - A[2])]
                v2 = [(C[0] - A[0]), (C[1] - A[1]), (C[2] - A[2])]
                cross_product_magnitude = abs(v1[0]*v2[1] - v1[1]*v2[0])
                
                if cross_product_magnitude > 1e-6:
                    # Obtener el material para este triángulo del modelo activo
                    material = None
                    if self.activeModel and hasattr(self.activeModel, 'get_triangle_material'):
                        material = self.activeModel.get_triangle_material(triangle_index)
                    
                    # Dibujar triángulo con el shader asignado
                    self.glTriangleTextured(A, B, C, material)
                
                triangle_index += 1


def barycentricCoords(A, B, C, P):
    
    # Se saca el área de los subtriángulos y del triángulo
    # mayor usando el Shoelace Theorem, una fórmula que permite
    # sacar el área de un polígono de cualquier cantidad de vértices.

    areaPCB = abs((P[0]*C[1] + C[0]*B[1] + B[0]*P[1]) - 
                  (P[1]*C[0] + C[1]*B[0] + B[1]*P[0]))

    areaACP = abs((A[0]*C[1] + C[0]*P[1] + P[0]*A[1]) - 
                  (A[1]*C[0] + C[1]*P[0] + P[1]*A[0]))

    areaABP = abs((A[0]*B[1] + B[0]*P[1] + P[0]*A[1]) - 
                  (A[1]*B[0] + B[1]*P[0] + P[1]*A[0]))

    areaABC = abs((A[0]*B[1] + B[0]*C[1] + C[0]*A[1]) - 
                  (A[1]*B[0] + B[1]*C[0] + C[1]*A[0]))

    # Si el área del triángulo es muy pequeña (casi 0), retornar nada para
    # prevenir división por 0 y problemas numéricos.
    if areaABC < 1e-10:
        return None

    # Determinar las coordenadas baricéntricas dividiendo el 
    # área de cada subtriángulo por el área del triángulo mayor.
    u = areaPCB / areaABC
    v = areaACP / areaABC
    w = areaABP / areaABC

    # Usar una tolerancia pequeña para problemas de precisión de punto flotante
    epsilon = 1e-10
    
    # Si cada coordenada está entre 0 a 1 (con tolerancia) y la suma de las tres
    # es aproximadamente igual a 1, entonces son válidas.
    if (0-epsilon<=u<=1+epsilon and 0-epsilon<=v<=1+epsilon and 0-epsilon<=w<=1+epsilon and 
        abs(u + v + w - 1.0) < epsilon):
        return (u, v, w)
    else:
        return None