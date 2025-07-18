class OBJReader:
    def __init__(self, file_path):
        self.vertices = []
        self.faces = []
        self.load_obj(file_path)

    def load_obj(self, file_path):
        try:
            with open(file_path, 'r') as file:
                for line in file:
                    if line.startswith('v '):  # Línea de vértices
                        parts = line.strip().split()
                        vertex = tuple(map(float, parts[1:]))
                        self.vertices.append(vertex)
                    elif line.startswith('f '):  # Línea de caras
                        parts = line.strip().split()
                        face = tuple(int(p.split('/')[0]) for p in parts[1:])
                        self.faces.append(face)
        except FileNotFoundError:
            print(f"Error: El archivo '{file_path}' no se encontró.")
        except Exception as e:
            print(f"Error al leer el archivo: {e}")
    
    def get_triangulated_vertices(self):
        """Convierte los vértices y caras en una lista de triángulos"""
        triangles = []
        
        for face in self.faces:
            # OBJ usa índices basados en 1, así que restamos 1
            if len(face) == 3:  # Ya es un triángulo
                for vertex_idx in face:
                    vertex = self.vertices[vertex_idx - 1]
                    triangles.extend(vertex)
            elif len(face) == 4:  # Cuadrilátero - convertir en 2 triángulos
                # Triángulo 1: vertices 0, 1, 2
                for i in [0, 1, 2]:
                    vertex = self.vertices[face[i] - 1]
                    triangles.extend(vertex)
                # Triángulo 2: vertices 0, 2, 3
                for i in [0, 2, 3]:
                    vertex = self.vertices[face[i] - 1]
                    triangles.extend(vertex)
        
        return triangles