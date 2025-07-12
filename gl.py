#Graphics Library (gl.py)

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
