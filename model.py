#Archivo para modelo 3D

from MathLib import *

class Model(object):
    def __init__(self):
        self.vertices = []
        self.materials = {}  # Diccionario de materiales
        self.triangle_materials = []  # Material para cada triángulo

        self.translation = [0.0, 0.0, 0.0]  # Traslación del modelo
        self.rotation = [0.0, 0.0, 0.0]    # Rotación del modelo
        self.scale = [1.0, 1.0, 1.0]      # Escalado del modelo

        self.vertexShader = None  # Shader de vértices por defecto

    def GetModelMatrix(self):
        """Genera la matriz de traslacion"""
        translateMat = TranslationMatrix(self.translation[0], 
                                         self.translation[1], 
                                         self.translation[2])
        
        """Genera la matriz de rotacion"""
        rotateMat = RotationMatrix(self.rotation[0], 
                                   self.rotation[1], 
                                   self.rotation[2])
        
        """Genera la matriz de escalado"""
        scaleMat = ScaleMatrix(self.scale[0], 
                               self.scale[1], 
                               self.scale[2])

        """Multiplica las matrices para obtener la matriz del modelo"""
        return translateMat * rotateMat * scaleMat
    
    def load_with_textures(self, obj_reader):
        """Carga el modelo con datos de textura del OBJ reader"""
        self.vertices, self.triangle_materials = obj_reader.get_triangulated_vertices_with_textures()
        self.materials = obj_reader.materials
    
    def get_triangle_material(self, triangle_index):
        """Obtiene el material para un triángulo específico"""
        if triangle_index < len(self.triangle_materials):
            material_name = self.triangle_materials[triangle_index]
            return self.materials.get(material_name, None)
        return None
    
    def centerAndScale(self, screenWidth, screenHeight, margin=50):
        """Centra y escala el modelo para que quepa en pantalla"""
        if not self.vertices:
            return
        
        # Para vertices con textura (8 elementos por vértice: x,y,z,u,v,nx,ny,nz)
        vertex_size = 8 if len(self.vertices) % 8 == 0 else 3
        
        # Calcular bounding box
        xs = []
        ys = []
        zs = []
        
        for i in range(0, len(self.vertices), vertex_size):
            if i + 2 < len(self.vertices):  # Asegurar que tenemos al menos x, y, z
                xs.append(self.vertices[i])     # x
                ys.append(self.vertices[i+1])   # y
                zs.append(self.vertices[i+2])   # z
        
        if not xs or not ys or not zs:
            return
        
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        min_z, max_z = min(zs), max(zs)
        
        # Dimensiones del modelo
        width = max_x - min_x
        height = max_y - min_y
        depth = max_z - min_z
        
        # Calcular escala para que quepa en pantalla
        available_width = screenWidth - 2 * margin
        available_height = screenHeight - 2 * margin
        
        scale_x = available_width / width if width > 0 else 1
        scale_y = available_height / height if height > 0 else 1
        scale = min(scale_x, scale_y) * 0.8  # Factor de seguridad
        
        # Aplicar escala
        self.scale = [float(scale), float(scale), float(scale)]
        
        # Centrar el modelo
        center_x = (min_x + max_x) / 2
        center_y = (min_y + max_y) / 2
        center_z = (min_z + max_z) / 2
        
        self.translation = [
            float(screenWidth / 2 - center_x * scale),
            float(screenHeight / 2 - center_y * scale),
            float(-center_z * scale)
        ]