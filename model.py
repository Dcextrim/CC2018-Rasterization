#Archivo para modelo 3D

from MathLib import *

class Model(object):
    def __init__(self):
        self.vertices = []

        self.translation = [0, 0, 0]  # Traslación del modelo
        self.rotation = [0, 0, 0]    # Rotación del modelo
        self.scale = [1, 1, 1]      # Escalado del modelo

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

        