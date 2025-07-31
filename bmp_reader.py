# BMP Reader - Lector de archivos BMP para texturas
import struct

class BMPReader:
    def __init__(self, filename):
        self.filename = filename
        self.width = 0
        self.height = 0
        self.pixels = []
        self.load_bmp()
    
    def load_bmp(self):
        """Carga un archivo BMP y extrae los datos de píxeles"""
        try:
            with open(self.filename, 'rb') as f:
                # Leer header del BMP (14 bytes)
                bmp_header = f.read(14)
                if len(bmp_header) != 14 or bmp_header[:2] != b'BM':
                    raise ValueError("No es un archivo BMP válido")
                
                # Obtener el offset donde empiezan los datos de píxeles
                data_offset = struct.unpack('<I', bmp_header[10:14])[0]
                
                # Leer info header (40 bytes típicamente)
                info_header = f.read(40)
                if len(info_header) < 40:
                    raise ValueError("Header de información BMP inválido")
                
                # Extraer información importante del info header
                # Info header offsets (relativos al inicio del info header):
                # 0-4: header size, 4-8: width, 8-12: height, 12-14: planes, 14-16: bits per pixel
                self.width = struct.unpack('<I', info_header[4:8])[0]
                self.height = struct.unpack('<I', info_header[8:12])[0]
                bits_per_pixel = struct.unpack('<H', info_header[14:16])[0]
                
                if bits_per_pixel != 24 and bits_per_pixel != 32:
                    raise ValueError(f"BMP de {bits_per_pixel} bits no soportado. Solo 24 y 32 bits.")
                
                # Ir al offset de datos
                f.seek(data_offset)
                
                # Calcular padding para filas (las filas en BMP deben ser múltiplos de 4 bytes)
                bytes_per_pixel = bits_per_pixel // 8
                row_size = self.width * bytes_per_pixel
                padding = (4 - (row_size % 4)) % 4
                
                # Leer píxeles fila por fila (BMP está almacenado de abajo hacia arriba)
                self.pixels = []
                for y in range(self.height):
                    row = []
                    for x in range(self.width):
                        if bits_per_pixel == 24:
                            # BGR format (3 bytes)
                            b, g, r = struct.unpack('BBB', f.read(3))
                            row.append([r/255.0, g/255.0, b/255.0])  # Convertir a RGB normalizado
                        elif bits_per_pixel == 32:
                            # BGRA format (4 bytes)
                            b, g, r, a = struct.unpack('BBBB', f.read(4))
                            row.append([r/255.0, g/255.0, b/255.0])  # Ignorar alpha por ahora
                    
                    # Saltar padding
                    f.read(padding)
                    
                    # Agregar fila al principio para voltear la imagen (BMP está al revés)
                    self.pixels.insert(0, row)
                    
        except Exception as e:
            print(f"Error cargando BMP {self.filename}: {e}")
            # Crear una textura de fallback de 1x1 magenta
            self.width = 1
            self.height = 1
            self.pixels = [[[1.0, 0.0, 1.0]]]
    
    def get_pixel(self, x, y):
        """Obtiene el color de un píxel en coordenadas enteras"""
        if not self.pixels or y < 0 or y >= self.height or x < 0 or x >= self.width:
            return [1.0, 0.0, 1.0]  # Magenta para píxeles fuera de rango
        
        return self.pixels[y][x][:]
    
    def get_pixel_uv(self, u, v):
        """Obtiene el color de un píxel usando coordenadas UV (0-1)"""
        # Convertir UV a coordenadas de píxel
        x = int(u * (self.width - 1))
        y = int(v * (self.height - 1))
        
        return self.get_pixel(x, y)
    
    def get_pixel_bilinear(self, u, v):
        """Obtiene el color usando interpolación bilineal para mejor calidad"""
        if not self.pixels:
            return [1.0, 0.0, 1.0]
        
        # Aplicar wrapping a las coordenadas UV (repetir la textura)
        u = u % 1.0  # Mantener u en el rango [0, 1]
        v = v % 1.0  # Mantener v en el rango [0, 1]
        
        # Asegurar que las coordenadas estén en el rango válido
        u = max(0.0, min(1.0, u))
        v = max(0.0, min(1.0, v))
        
        # Convertir UV a coordenadas continuas
        x_f = u * (self.width - 1)
        y_f = v * (self.height - 1)
        
        # Obtener coordenadas enteras de los 4 píxeles cercanos
        x0 = int(x_f)
        y0 = int(y_f)
        x1 = min(x0 + 1, self.width - 1)
        y1 = min(y0 + 1, self.height - 1)
        
        # Calcular pesos para interpolación
        wx = x_f - x0
        wy = y_f - y0
        
        # Obtener colores de los 4 píxeles
        c00 = self.get_pixel(x0, y0)  # Esquina superior izquierda
        c10 = self.get_pixel(x1, y0)  # Esquina superior derecha
        c01 = self.get_pixel(x0, y1)  # Esquina inferior izquierda
        c11 = self.get_pixel(x1, y1)  # Esquina inferior derecha
        
        # Interpolación bilineal
        color = [0, 0, 0]
        for i in range(3):  # RGB
            # Interpolación horizontal
            c0 = c00[i] * (1 - wx) + c10[i] * wx
            c1 = c01[i] * (1 - wx) + c11[i] * wx
            # Interpolación vertical
            color[i] = c0 * (1 - wy) + c1 * wy
        
        return color
