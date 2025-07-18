#Archivo para la libreria de matematicas

import numpy as np # importar numpy para operaciones matematicas
from math import pi, sin, cos, isclose # importar funciones matematicas

def TranslationMatrix(x, y, z):
    """Genera una matriz de traslación."""
    return np.matrix([[1, 0, 0, x],
                     [0, 1, 0, y],
                     [0, 0, 1, z],
                     [0, 0, 0, 1]])

def ScaleMatrix(x, y, z):
    """Genera una matriz de escalado."""
    return np.matrix([[x, 0, 0, 0],
                     [0, y, 0, 0],
                     [0, 0, z, 0],
                     [0, 0, 0, 1]])

def RotationMatrix(pitch, yaw, roll):
    #Convertir grados a radianes
    pitch *= pi / 180
    yaw *= pi / 180
    roll *= pi / 180

    """Genera una matriz de rotación para cada eje."""
    pitchMat = np.matrix([[1, 0, 0, 0],
                          [0, cos(pitch), -sin(pitch), 0],  
                          [0, sin(pitch), cos(pitch), 0],
                          [0, 0, 0, 1]])

    yawMat = np.matrix([[cos(yaw), 0, sin(yaw), 0],
                        [0, 1, 0, 0],
                        [-sin(yaw), 0, cos(yaw), 0],
                        [0, 0, 0, 1]])
    
    rollMat = np.matrix([[cos(roll), -sin(roll), 0, 0],
                         [sin(roll), cos(roll), 0, 0],
                         [0, 0, 1, 0],
                         [0, 0, 0, 1]])
    
    return pitchMat * yawMat * rollMat 
