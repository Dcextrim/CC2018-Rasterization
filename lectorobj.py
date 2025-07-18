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