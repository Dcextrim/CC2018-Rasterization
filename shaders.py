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
