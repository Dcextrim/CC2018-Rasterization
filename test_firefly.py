#!/usr/bin/env python3
"""
Script de prueba para verificar que el fireflyShader funciona correctamente
"""

from shaders import fireflyShader
import math

def test_firefly_shader():
    """Prueba básica del firefly shader"""
    
    # Vértices de prueba con coordenadas UV
    A = [0, 0, 0, 0.0, 0.0, 0, 0, 1]  # x, y, z, u, v, nx, ny, nz
    B = [1, 0, 0, 1.0, 0.0, 0, 0, 1]
    C = [0, 1, 0, 0.0, 1.0, 0, 0, 1]
    
    # Coordenadas baricéntricas de prueba
    barycentrics = [0.33, 0.33, 0.34]
    
    # Tiempo de prueba
    time = 1.0
    
    # Llamar al shader
    result = fireflyShader(
        verts=[A, B, C],
        barycentrics=barycentrics,
        material=None,
        time=time
    )
    
    print(f"Resultado del firefly shader: {result}")
    print(f"Tipo de resultado: {type(result)}")
    print(f"Longitud del resultado: {len(result) if hasattr(result, '__len__') else 'N/A'}")
    
    # Verificar que el resultado es válido
    if isinstance(result, list) and len(result) == 3:
        r, g, b = result
        if all(0 <= c <= 1 for c in result):
            print("✓ El shader devuelve un color RGB válido")
            return True
        else:
            print("✗ Los valores de color están fuera del rango [0,1]")
            return False
    else:
        print("✗ El shader no devuelve un color RGB válido")
        return False

if __name__ == "__main__":
    print("Probando el firefly shader...")
    success = test_firefly_shader()
    if success:
        print("✓ Todas las pruebas pasaron!")
    else:
        print("✗ Algunas pruebas fallaron")
