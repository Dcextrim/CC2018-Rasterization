# MTL Reader - Lector de archivos de materiales MTL
from png_reader import PNGReader
import os

class Material:
    def __init__(self, name):
        self.name = name
        self.ambient = [0.2, 0.2, 0.2]  # Ka
        self.diffuse = [0.8, 0.8, 0.8]  # Kd
        self.specular = [0.0, 0.0, 0.0]  # Ks
        self.emission = [0.0, 0.0, 0.0]  # Ke
        self.shininess = 0.0  # Ns
        self.opacity = 1.0  # d
        self.illumination_model = 1  # illum
        
        # Texturas
        self.diffuse_map = None  # map_Kd
        self.ambient_map = None  # map_Ka
        self.specular_map = None  # map_Ks
        self.normal_map = None  # map_Bump
        self.opacity_map = None  # map_d
    
    def get_diffuse_color(self, u=0.5, v=0.5):
        """Obtiene el color difuso, con textura si está disponible"""
        if self.diffuse_map:
            texture_color = self.diffuse_map.get_pixel_bilinear(u, v)
            # Usar principalmente el color de la textura con muy poca influencia del material
            return [min(1.0, texture_color[i] * 0.9 + self.diffuse[i] * 0.1) for i in range(3)]
        else:
            return self.diffuse[:]
    
    def get_ambient_color(self, u=0.5, v=0.5):
        """Obtiene el color ambiente, con textura si está disponible"""
        if self.ambient_map:
            texture_color = self.ambient_map.get_pixel_bilinear(u, v)
            return [texture_color[i] * self.ambient[i] for i in range(3)]
        else:
            return self.ambient[:]

class MTLReader:
    def __init__(self, mtl_path):
        self.materials = {}
        self.mtl_directory = os.path.dirname(mtl_path)
        self.load_mtl(mtl_path)
    
    def load_mtl(self, mtl_path):
        """Carga un archivo MTL y parsea los materiales"""
        try:
            current_material = None
            
            with open(mtl_path, 'r') as f:
                for line in f:
                    line = line.strip()
                    
                    # Ignorar comentarios y líneas vacías
                    if not line or line.startswith('#'):
                        continue
                    
                    parts = line.split()
                    if not parts:
                        continue
                    
                    command = parts[0]
                    
                    if command == 'newmtl':
                        # Nuevo material
                        material_name = parts[1]
                        current_material = Material(material_name)
                        self.materials[material_name] = current_material
                    
                    elif current_material:
                        if command == 'Ka':
                            # Color ambiente
                            current_material.ambient = [float(parts[1]), float(parts[2]), float(parts[3])]
                        
                        elif command == 'Kd':
                            # Color difuso
                            current_material.diffuse = [float(parts[1]), float(parts[2]), float(parts[3])]
                        
                        elif command == 'Ks':
                            # Color especular
                            current_material.specular = [float(parts[1]), float(parts[2]), float(parts[3])]
                        
                        elif command == 'Ke':
                            # Color emisivo
                            current_material.emission = [float(parts[1]), float(parts[2]), float(parts[3])]
                        
                        elif command == 'Ns':
                            # Shininess
                            current_material.shininess = float(parts[1])
                        
                        elif command == 'd':
                            # Opacidad
                            current_material.opacity = float(parts[1])
                        
                        elif command == 'illum':
                            # Modelo de iluminación
                            current_material.illumination_model = int(parts[1])
                        
                        elif command == 'map_Kd':
                            # Textura difusa
                            texture_path = os.path.join(self.mtl_directory, parts[1])
                            current_material.diffuse_map = PNGReader(texture_path)
                        
                        elif command == 'map_Ka':
                            # Textura ambiente
                            texture_path = os.path.join(self.mtl_directory, parts[1])
                            current_material.ambient_map = PNGReader(texture_path)
                        
                        elif command == 'map_Ks':
                            # Textura especular
                            texture_path = os.path.join(self.mtl_directory, parts[1])
                            current_material.specular_map = PNGReader(texture_path)
                        
                        elif command == 'map_d':
                            # Textura de opacidad
                            texture_path = os.path.join(self.mtl_directory, parts[1])
                            current_material.opacity_map = PNGReader(texture_path)
        
        except Exception as e:
            print(f"Error cargando MTL {mtl_path}: {e}")
    
    def get_material(self, name):
        """Obtiene un material por nombre"""
        return self.materials.get(name, None)
