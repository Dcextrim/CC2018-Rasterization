# PNG Reader - Lector de archivos PNG sin librerías externas
import struct
import zlib
import array

class PNGReader:
    def __init__(self, filename):
        self.filename = filename
        self.width = 0
        self.height = 0
        self.pixel_data = []
        self.channels = 4  # Asumimos RGBA por defecto
        self.load_png()
    
    def load_png(self):
        """Carga un archivo PNG y extrae los datos de píxeles"""
        try:
            with open(self.filename, 'rb') as f:
                # Verificar signature PNG
                signature = f.read(8)
                if signature != b'\x89PNG\r\n\x1a\n':
                    raise ValueError("No es un archivo PNG válido")
                
                # Leer chunks
                while True:
                    # Leer longitud del chunk
                    length_data = f.read(4)
                    if len(length_data) < 4:
                        break
                    
                    length = struct.unpack('>I', length_data)[0]
                    
                    # Leer tipo de chunk
                    chunk_type = f.read(4)
                    
                    # Leer datos del chunk
                    chunk_data = f.read(length)
                    
                    # Leer CRC (pero no lo verificamos por simplicidad)
                    crc = f.read(4)
                    
                    # Procesar chunks importantes
                    if chunk_type == b'IHDR':
                        self.parse_ihdr(chunk_data)
                    elif chunk_type == b'IDAT':
                        self.parse_idat(chunk_data)
                    elif chunk_type == b'IEND':
                        break
                
                # Descomprimir y procesar datos
                self.process_pixel_data()
                
        except Exception as e:
            print(f"Error cargando PNG {self.filename}: {e}")
            # En caso de error, crear una textura por defecto
            self.create_default_texture()
    
    def parse_ihdr(self, data):
        """Parsea el header del PNG"""
        self.width, self.height, bit_depth, color_type, compression, filter_method, interlace = struct.unpack('>IIBBBBB', data)
        
        # Determinar número de canales basado en color_type
        if color_type == 0:  # Grayscale
            self.channels = 1
        elif color_type == 2:  # RGB
            self.channels = 3
        elif color_type == 3:  # Palette
            self.channels = 3  # Tratamos como RGB
        elif color_type == 4:  # Grayscale + Alpha
            self.channels = 2
        elif color_type == 6:  # RGBA
            self.channels = 4
        
        self.bit_depth = bit_depth
        self.color_type = color_type
        self.compressed_data = b''
    
    def parse_idat(self, data):
        """Acumula datos IDAT comprimidos"""
        self.compressed_data += data
    
    def process_pixel_data(self):
        """Descomprime y procesa los datos de píxeles"""
        try:
            # Descomprimir datos usando zlib
            raw_data = zlib.decompress(self.compressed_data)
            
            # Calcular stride (bytes por fila incluyendo filter byte)
            stride = 1 + (self.width * self.channels * self.bit_depth + 7) // 8
            
            self.pixel_data = []
            
            # Procesar fila por fila
            for y in range(self.height):
                row_start = y * stride
                filter_type = raw_data[row_start]
                row_data = raw_data[row_start + 1:row_start + stride]
                
                # Por simplicidad, asumimos que no hay filtros (filter_type = 0)
                # En una implementación completa habría que manejar todos los tipos de filtro
                
                # Convertir bytes a píxeles
                row_pixels = []
                bytes_per_pixel = (self.channels * self.bit_depth + 7) // 8
                
                for x in range(self.width):
                    pixel_start = x * bytes_per_pixel
                    
                    if self.bit_depth == 8:
                        if self.channels == 3:  # RGB
                            r = row_data[pixel_start]
                            g = row_data[pixel_start + 1]
                            b = row_data[pixel_start + 2]
                            row_pixels.append([r/255.0, g/255.0, b/255.0, 1.0])
                        elif self.channels == 4:  # RGBA
                            r = row_data[pixel_start]
                            g = row_data[pixel_start + 1]
                            b = row_data[pixel_start + 2]
                            a = row_data[pixel_start + 3]
                            row_pixels.append([r/255.0, g/255.0, b/255.0, a/255.0])
                        elif self.channels == 1:  # Grayscale
                            gray = row_data[pixel_start]
                            row_pixels.append([gray/255.0, gray/255.0, gray/255.0, 1.0])
                
                self.pixel_data.append(row_pixels)
            
        except Exception as e:
            print(f"Error procesando datos de píxeles: {e}")
            self.create_default_texture()
    
    def create_default_texture(self):
        """Crea una textura por defecto en caso de error"""
        self.width = 64
        self.height = 64
        self.pixel_data = []
        
        # Crear un patrón de tablero de ajedrez
        for y in range(self.height):
            row = []
            for x in range(self.width):
                if (x // 8 + y // 8) % 2:
                    row.append([1.0, 0.0, 1.0, 1.0])  # Magenta
                else:
                    row.append([0.0, 0.0, 0.0, 1.0])  # Negro
            self.pixel_data.append(row)
    
    def get_pixel(self, u, v):
        """Obtiene el color de un píxel usando coordenadas UV (0-1)"""
        # Clamp UV coordinates
        u = max(0.0, min(1.0, u))
        v = max(0.0, min(1.0, v))
        
        # Convertir UV a coordenadas de píxel
        x = int(u * (self.width - 1))
        y = int(v * (self.height - 1))
        
        # Asegurar que esté dentro de los límites
        x = max(0, min(self.width - 1, x))
        y = max(0, min(self.height - 1, y))
        
        return self.pixel_data[y][x]
    
    def get_pixel_bilinear(self, u, v):
        """Obtiene el color usando interpolación bilinear"""
        # Aplicar wrapping a las coordenadas UV (repetir la textura)
        u = u % 1.0  # Mantener u en el rango [0, 1]
        v = v % 1.0  # Mantener v en el rango [0, 1]
        
        # Clamp UV coordinates
        u = max(0.0, min(1.0, u))
        v = max(0.0, min(1.0, v))
        
        # Convertir UV a coordenadas de píxel con decimales
        fx = u * (self.width - 1)
        fy = v * (self.height - 1)
        
        # Obtener coordenadas enteras y fracciones
        x0 = int(fx)
        y0 = int(fy)
        x1 = min(x0 + 1, self.width - 1)
        y1 = min(y0 + 1, self.height - 1)
        
        u_frac = fx - x0
        v_frac = fy - y0
        
        # Obtener los 4 píxeles vecinos
        c00 = self.pixel_data[y0][x0]
        c10 = self.pixel_data[y0][x1]
        c01 = self.pixel_data[y1][x0]
        c11 = self.pixel_data[y1][x1]
        
        # Interpolación bilinear
        result = []
        for i in range(4):  # RGBA
            # Interpolación horizontal
            c0 = c00[i] * (1 - u_frac) + c10[i] * u_frac
            c1 = c01[i] * (1 - u_frac) + c11[i] * u_frac
            
            # Interpolación vertical
            final_color = c0 * (1 - v_frac) + c1 * v_frac
            result.append(final_color)
        
        return result
