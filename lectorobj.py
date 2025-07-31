from mtl_reader import MTLReader
import os

class OBJReader:
    def __init__(self, file_path):
        self.vertices = []  # Posiciones de vértices (v)
        self.tex_coords = []  # Coordenadas de textura (vt)
        self.normals = []  # Normales (vn)
        self.faces = []  # Caras con índices para v/vt/vn
        self.materials = {}  # Materiales cargados del MTL
        self.face_materials = []  # Material para cada cara
        self.current_material = None
        
        self.obj_directory = os.path.dirname(file_path)
        self.load_obj(file_path)

    def load_obj(self, file_path):
        """Carga un archivo OBJ y parsea vértices, coordenadas de textura, normales y caras"""
        try:
            with open(file_path, 'r') as file:
                for line in file:
                    line = line.strip()
                    
                    # Ignorar comentarios y líneas vacías
                    if not line or line.startswith('#'):
                        continue
                    
                    parts = line.split()
                    if not parts:
                        continue
                    
                    command = parts[0]
                    
                    if command == 'v':  # Vértices
                        vertex = tuple(map(float, parts[1:4]))  # x, y, z
                        self.vertices.append(vertex)
                    
                    elif command == 'vt':  # Coordenadas de textura
                        # Puede tener 2 o 3 coordenadas (u, v, w), pero usamos solo u, v
                        tex_coord = tuple(map(float, parts[1:3]))  # u, v
                        self.tex_coords.append(tex_coord)
                    
                    elif command == 'vn':  # Normales
                        normal = tuple(map(float, parts[1:4]))  # nx, ny, nz
                        self.normals.append(normal)
                    
                    elif command == 'mtllib':  # Archivo de materiales
                        mtl_path = os.path.join(self.obj_directory, parts[1])
                        mtl_reader = MTLReader(mtl_path)
                        self.materials.update(mtl_reader.materials)
                    
                    elif command == 'usemtl':  # Usar material
                        self.current_material = parts[1]
                    
                    elif command == 'f':  # Caras
                        face_data = []
                        for vertex_data in parts[1:]:
                            # Parsear índices v/vt/vn
                            indices = vertex_data.split('/')
                            
                            # Índice de vértice (siempre presente)
                            v_idx = int(indices[0]) if indices[0] else 0
                            
                            # Índice de coordenada de textura (opcional)
                            vt_idx = int(indices[1]) if len(indices) > 1 and indices[1] else 0
                            
                            # Índice de normal (opcional)
                            vn_idx = int(indices[2]) if len(indices) > 2 and indices[2] else 0
                            
                            face_data.append((v_idx, vt_idx, vn_idx))
                        
                        self.faces.append(face_data)
                        self.face_materials.append(self.current_material)
                        
        except FileNotFoundError:
            print(f"Error: El archivo '{file_path}' no se encontró.")
        except Exception as e:
            print(f"Error al leer el archivo: {e}")
    
    def get_triangulated_vertices_with_textures(self):
        """Convierte los vértices y caras en una lista de triángulos con coordenadas de textura y normales"""
        triangles_data = []
        triangle_materials = []
        
        for face_idx, face in enumerate(self.faces):
            material_name = self.face_materials[face_idx]
            
            if len(face) == 3:  # Ya es un triángulo
                triangle_vertices = []
                for v_idx, vt_idx, vn_idx in face:
                    # Posición del vértice (OBJ usa índices basados en 1)
                    vertex = self.vertices[v_idx - 1] if v_idx > 0 else (0, 0, 0)
                    triangle_vertices.extend(vertex)
                    
                    # Coordenada de textura
                    if vt_idx > 0 and vt_idx <= len(self.tex_coords):
                        tex_coord = self.tex_coords[vt_idx - 1]
                        triangle_vertices.extend(tex_coord)
                    else:
                        triangle_vertices.extend([0.5, 0.5])  # Coordenadas por defecto
                    
                    # Normal
                    if vn_idx > 0 and vn_idx <= len(self.normals):
                        normal = self.normals[vn_idx - 1]
                        triangle_vertices.extend(normal)
                    else:
                        triangle_vertices.extend([0, 0, 1])  # Normal por defecto
                
                triangles_data.extend(triangle_vertices)  # Usar extend en lugar de append
                triangle_materials.append(material_name)
            
            elif len(face) == 4:  # Cuadrilátero - convertir en 2 triángulos
                # Triángulo 1: vértices 0, 1, 2
                triangle1_vertices = []
                for i in [0, 1, 2]:
                    v_idx, vt_idx, vn_idx = face[i]
                    
                    vertex = self.vertices[v_idx - 1] if v_idx > 0 else (0, 0, 0)
                    triangle1_vertices.extend(vertex)
                    
                    if vt_idx > 0 and vt_idx <= len(self.tex_coords):
                        tex_coord = self.tex_coords[vt_idx - 1]
                        triangle1_vertices.extend(tex_coord)
                    else:
                        triangle1_vertices.extend([0.5, 0.5])
                    
                    if vn_idx > 0 and vn_idx <= len(self.normals):
                        normal = self.normals[vn_idx - 1]
                        triangle1_vertices.extend(normal)
                    else:
                        triangle1_vertices.extend([0, 0, 1])
                
                # Triángulo 2: vértices 0, 2, 3
                triangle2_vertices = []
                for i in [0, 2, 3]:
                    v_idx, vt_idx, vn_idx = face[i]
                    
                    vertex = self.vertices[v_idx - 1] if v_idx > 0 else (0, 0, 0)
                    triangle2_vertices.extend(vertex)
                    
                    if vt_idx > 0 and vt_idx <= len(self.tex_coords):
                        tex_coord = self.tex_coords[vt_idx - 1]
                        triangle2_vertices.extend(tex_coord)
                    else:
                        triangle2_vertices.extend([0.5, 0.5])
                    
                    if vn_idx > 0 and vn_idx <= len(self.normals):
                        normal = self.normals[vn_idx - 1]
                        triangle2_vertices.extend(normal)
                    else:
                        triangle2_vertices.extend([0, 0, 1])
                
                triangles_data.extend(triangle1_vertices)  # Usar extend
                triangles_data.extend(triangle2_vertices)  # Usar extend
                triangle_materials.append(material_name)
                triangle_materials.append(material_name)
        
        return triangles_data, triangle_materials
    
    def get_triangulated_vertices(self):
        """Método compatible con versión anterior - solo devuelve posiciones"""
        triangles = []
        
        for face in self.faces:
            if len(face) == 3:  # Ya es un triángulo
                for v_idx, vt_idx, vn_idx in face:
                    vertex = self.vertices[v_idx - 1] if v_idx > 0 else (0, 0, 0)
                    triangles.extend(vertex)
            elif len(face) == 4:  # Cuadrilátero - convertir en 2 triángulos
                # Triángulo 1: vertices 0, 1, 2
                for i in [0, 1, 2]:
                    v_idx, vt_idx, vn_idx = face[i]
                    vertex = self.vertices[v_idx - 1] if v_idx > 0 else (0, 0, 0)
                    triangles.extend(vertex)
                # Triángulo 2: vertices 0, 2, 3
                for i in [0, 2, 3]:
                    v_idx, vt_idx, vn_idx = face[i]
                    vertex = self.vertices[v_idx - 1] if v_idx > 0 else (0, 0, 0)
                    triangles.extend(vertex)
        
        return triangles