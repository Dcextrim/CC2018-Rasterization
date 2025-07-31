#Archivo para la lista de shaders

import numpy as np # importar numpy para operaciones matematicas

def vertexShader(vertex, **kwargs):
    #Se lleva a cabo por vertice

    modelMatrix = kwargs["modelMatrix"] #Obtener la matriz del modelo

    vt = [vertex[0],
          vertex[1],
          vertex[2],
          1] #Agregar el 1 para que sea un vector de 4 dimensiones
    
    vt = modelMatrix @ vt #Multiplicar la matriz del modelo por el vertice

    vt = vt.tolist()[0] #Convertir el resultado a una lista

    vt = [vt[0] / vt[3], #Dividir por la cuarta componente para normalizar
            vt[1] / vt[3], 
            vt[2] / vt[3]] #Dividir por la cuarta componente para normalizar
    return vt #Devolver el vertice transformado

def flatShader(**kwargs):
    """
    Flat shader que calcula la iluminación usando el producto punto entre
    la normal de la superficie y la dirección de la luz.
    
    La intensidad de la luz sobre una superficie es: I = N • L
    Donde:
    I es intensidad
    N es la normal de la superficie  
    L es la dirección de la luz
    """
    A, B, C = kwargs["verts"]
    r, g, b = kwargs["pixelColor"]
    dirLight = kwargs["dirLight"]

    # Extraer las normales de cada vértice (índices 3, 4, 5)
    nA = [A[3], A[4], A[5]]
    nB = [B[3], B[4], B[5]]
    nC = [C[3], C[4], C[5]]

    # Calcular la normal promedio del triángulo
    normal = [(nA[0] + nB[0] + nC[0]) / 3,
              (nA[1] + nB[1] + nC[1]) / 3,
              (nA[2] + nB[2] + nC[2]) / 3]

    # Calcular intensidad: normal DOT -dirLight
    # Se niega dirLight para que vaya de la superficie hacia la luz
    intensity = np.dot(normal, -np.array(dirLight))
    intensity = max(0, min(1, intensity))  # Clamp entre 0 y 1

    # Aplicar la intensidad al color
    r *= intensity
    g *= intensity
    b *= intensity

    # Asegurar que los valores finales estén en rango [0, 1]
    r = max(0, min(1, r))
    g = max(0, min(1, g))
    b = max(0, min(1, b))

    return [r, g, b]
