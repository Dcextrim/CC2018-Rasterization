#Graphics Library (gl.py)

POINTS = 0
LINES = 1
TRIANGLES = 2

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

        # Limpia la pantalla con el color de fondo
        self.glClear()

        self.primitiveType = TRIANGLES

        self.models = []

        self.activeModelMatrix = None
        self.activeVertexShader = None
        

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
        # Convierte el color de 0-1 a 0-255 para Pygame
        color = [int(i * 255) for i in self.clearColor]
        # Llena toda la pantalla con el color de fondo
        self.screen.fill(color)

        # Inicializa el frameBuffer (matriz que almacena el color de cada pixel)
        # Se usa para exportar a BMP posteriormente
        self.frameBuffer = [[self.clearColor for y in range(self.height)] 
                            for x in range(self.width)]

    def glPoint(self, x, y, color=None):
        # Redondea las coordenadas a enteros
        x = round(x)
        y = round(y)

        # Verifica que el punto esté dentro de los límites de la pantalla
        if (0 <= x < self.width) and (0 <= y < self.height):
            # Usa el color especificado o el color actual
            color = [int(i * 255) for i in (color or self.currColor)]

            # Dibuja el punto en Pygame (invierte Y porque Pygame usa origen arriba-izquierda)
            self.screen.set_at((x, self.height - 1 - y), color)

            # Almacena el color en el frameBuffer para exportar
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
        Ymax = max(p[1] for p in puntos)  # Coordenada Y máxima
        Ymin = min(p[1] for p in puntos)  # Coordenada Y mínima
        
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

                    x0 = round(intersecciones[x])

                    x1 = round(intersecciones[x + 1])

                    # Rellena todos los píxeles entre x0 y x1 en la línea Y actual
                    for x_pixel in range(x0, x1 + 1):  # +1 para incluir x1
                        # Dibuja cada píxel usando glPoint
                        self.glPoint(x_pixel, y, color)

    def glTriangle(self, A, B, C):

        self.glLine(A, B) #dibujar el primer lado del triangulo
        self.glLine(B, C) #dibujar el segundo lado del triangulo
        self.glLine(C, A) #dibujar el tercer lado del triangulo

        #Hay que asegurarse que los vertices esten en el orden correcto
        #A.y > B.y > C.y (Es para asegurar el orden de los vertices)
        pass 
        if A[1] < B[1]:
                A, B = B, A

        if A[1] < C[1]:
            A, C = C, A
        

        if B[1] < C[1]:
            B, C = C, B
        #si el triangulo es plano por abajo
        def flateBottom(vA, vB, vC):
            try: # Si la pendiente es cero, no se puede dividir por cero
                mBA = (vB[0] - vA[0]) / (vB[1] - vA[1]) # pendiente de la linea BA
                mCA = (vC[0] - vA[0]) / (vC[1] - vA[1]) # pendiente de la linea CA
            except:
                pass
            else:
                if vB[0] > vC[0]:
                    vB, vC = vC, vB
                    mBA, mCA = mCA, mBA
                
                x0 = vB[0]
                x1 = vC[0]

                for y in range(round(vB[1]), round(vA[1] + 1)): #desde el punto B hasta el punto A 
                    for x in range(round(x0), round(x1 +1)): 
                        self.glPoint(x, y)
                    x0 += mBA
                    x1 += mCA 

        #si el triangulo es plano por arriba
        def flatTop(vA, vB, vC):
            try: # Si la pendiente es cero, no se puede dividir por cero
                mCA = (vC[0] - vA[0]) / (vC[1] - vA[1]) # pendiente de la linea CA
                mCB = (vC[0] - vB[0]) / (vC[1] - vB[1]) # pendiente de la linea CB
            except:
                pass
            else:
                if vA[0] > vB[0]:
                    vA, vB = vB, vA
                    mCA, mCB = mCB, mCA
                
                x0 = vA[0]
                x1 = vB[0]

                for y in range(round(vA[1]), round(vC[1] - 1), - 1): #desde el punto A hasta el punto B 
                    for x in range(round(x0), round(x1 +1)): 
                        self.glPoint(x, y)
                    x0 -= mCA
                    x1 -= mCB 

        if B[1] == C[1]: #Plano abajo
            flateBottom(A, B, C)

        elif A[1] == B[1]: #Plano arriba
            flatTop(A, B, C)

        else:
            #Es irregular
            #Hay que dibujar ambos casos
            #Teorema del intercepto (Se puede sacar el punto de interseccion entre dos lineas)
            D = [ A[0] + ((B[1] - A[1]) / (C[1] - A[1])) * (C[0] - A[0]), B[1]]

            flateBottom(A, B, D)
            flatTop(B, D, C)

    def glRender(self): #Dibuja el contenido
        for model in self.models:

            self.activeModelMatrix = model.GetModelMatrix() #Obtener la matriz del modelo
            self.activeVertexShader = model.vertexShader #Obtener el shader de vertices

            vertexBuffer = []

            for i in range(0, len(model.vertices), 3): #Recorrer los vertices del modelo
                x = model.vertices[i]
                y = model.vertices[i + 1]
                z = model.vertices[i + 2]

                if self.activeVertexShader: #Si hay un shader activo
                    x, y, z = self.activeVertexShader([x,y,z],
                                                      modelMatrix = self.activeModelMatrix)

                vertexBuffer.append(x)
                vertexBuffer.append(y)
                vertexBuffer.append(z)

            self.glDrawPrimitives(vertexBuffer, 3) #Llama a la funcion para dibujar las primitivas

    def glDrawPrimitives(self, buffer, vertexOffset): #Depende de la primitiva es lo que se dibuja
        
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
                self.glTriangle(A, B, C)