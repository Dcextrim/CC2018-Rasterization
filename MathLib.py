#Archivo para la libreria de matematicas

import numpy as np # importar numpy para operaciones matematicas
from math import pi, sin, cos, isclose, tan, radians # importar funciones matematicas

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

def LookAtMatrix(eye, target, up):
    """Genera una matriz de vista (view matrix) usando la técnica LookAt."""
    eye = np.array(eye, dtype=np.float64)
    target = np.array(target, dtype=np.float64)
    up = np.array(up, dtype=np.float64)

    zaxis = eye - target
    zaxis /= np.linalg.norm(zaxis)

    xaxis = np.cross(up, zaxis)
    xaxis /= np.linalg.norm(xaxis)

    yaxis = np.cross(zaxis, xaxis)

    mat = np.matrix([
        [xaxis[0], xaxis[1], xaxis[2], -np.dot(xaxis, eye)],
        [yaxis[0], yaxis[1], yaxis[2], -np.dot(yaxis, eye)],
        [zaxis[0], zaxis[1], zaxis[2], -np.dot(zaxis, eye)],
        [0, 0, 0, 1]
    ], dtype=np.float64)
    return mat

def PerspectiveMatrix(fov, aspect, near, far):
    """Genera una matriz de proyección en perspectiva."""
    f = 1 / tan(radians(fov)/2)
    return np.matrix([
        [f/aspect, 0, 0, 0],
        [0, f, 0, 0],
        [0, 0, (far+near)/(near-far), (2*far*near)/(near-far)],
        [0, 0, -1, 0]
    ])

def ViewportMatrix(width, height):
    """Genera una matriz de viewport para transformar coordenadas NDC a coordenadas de pantalla."""
    return np.matrix([
        [width/2, 0, 0, width/2],
        [0, height/2, 0, height/2],
        [0, 0, 0.5, 0.5],
        [0, 0, 0, 1]
    ]) 
