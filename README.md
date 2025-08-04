# Rasterizador 3D - Lab 4: Fragment Shaders Creativos

## Descripción del Proyecto

Este proyecto implementa un rasterizador 3D desde cero en Python con 4 fragment shaders creativos únicos para el Lab 4 de Gráficas por Computadora.

## Objetivos del Lab 4

- **Objetivo Principal**: Implementar shaders creativos únicos
- **Puntuación**: 30 puntos por shader (máximo 120 puntos, se toman los mejores 4)
- **Requisitos**: Efectos visuales creativos, complejidad matemática, animación temporal

## Fragment Shaders Implementados

### 1. Firefly Shader (6)
**Características:**
- Simulación de luciérnagas bioluminiscentes
- Emisión de luz pulsante orgánica
- Partículas flotantes procedurales
- Colores cálidos con gradientes dinámicos
- Efectos de respiración temporal

**Técnicas utilizadas:**
- Ruido procedural para distribución de luciérnagas
- Funciones sinusoidales para pulsación orgánica
- Interpolación de colores cálidos
- Animación basada en tiempo

![alt text](image.png)

### 2. Hologram Shader (7)
**Características:**
- Efecto de holograma futurista
- Líneas de interferencia animadas
- Colores cian, magenta, verde
- Efectos de glitch y distorsión
- Transparencia dinámica

**Técnicas utilizadas:**
- Patrones de interferencia con ondas sinusoidales
- Mapeo de colores cian, magenta, verde
- Efectos de ruido para glitch
- Modulación temporal de transparencia

![alt text](image-1.png)

### 3. Dissolve Shader (8)
**Características:**
- Efecto de desintegración procedural
- Bordes brillantes en zonas de disolución
- Efectos de chispas y partículas
- Máscara de ruido animada
- Transición gradual entre visible/disuelto

**Técnicas utilizadas:**
- Función de ruido procedural compleja
- Threshold animado con funciones trigonométricas
- Detección de bordes para efectos de iluminación
- Simulación de chispas con colores cálidos

![alt text](image-2.png)

### 4. ASCII Shader (9)
**Características:**
- Conversión a arte ASCII con caracteres por densidad
- Efecto de pixelado/cuadriculado de baja resolución
- Mapeo de intensidad a caracteres ASCII
- Animación con parpadeo y efectos de glitch
- Simulación visual de patrones de caracteres
- Mezcla con textura original desaturada
- Iluminación basada en producto punto con normales

**Técnicas utilizadas:**
- Lista de caracteres ASCII ordenados por densidad [' ', '.', ':', '-', '=', '+', '*', '#', '%', '@']
- Cálculo de intensidad mediante dot product y brillo de textura
- Mapeo de intensidad a índices de caracteres ASCII
- Simulación de formas de caracteres con patrones procedurales
- Efecto de baja resolución con división en bloques
- Efectos de glitch aleatorio y parpadeo temporal
- Mezcla con color base desaturado y tinte de terminal

![alt text](AsciiShader.bmp)

## Controles
- Simulación de múltiples índices de refracción
- Ley de Snell para cálculo de refracción
- Estructura cristalina hexagonal procedural
- Interferencia de ondas múltiples
- Efectos de difracción en bordes

## Controles

### Navegación del Modelo
- **Flechas**: Mover el modelo (arriba, abajo, izquierda, derecha)
- **W/S**: Escalar el modelo (aumentar/disminuir)
- **A/D**: Rotar en eje Z
- **Q/E**: Rotar en eje X
- **Z/C**: Rotar en eje Y

### Selección de Shaders
- **Tecla 1**: Puntos
- **Tecla 2**: Líneas
- **Tecla 3**: Triángulos (wireframe)
- **Tecla 4**: Triángulos sólidos
- **Tecla 5**: Triángulos con textura
- **Tecla 6**: Firefly Shader
- **Tecla 7**: Hologram Shader
- **Tecla 8**: Dissolve Shader
- **Tecla 9**: ASCII Shader

## Ejecución

```bash
python Rasterizer2025.py
```

## Estructura del Proyecto

```
CC2018-Rasterization/
├── Rasterizer2025.py      # Aplicación principal
├── gl.py                  # Motor de renderizado
├── shaders.py             # Fragment shaders implementados
├── model.py               # Carga de modelos 3D
├── lectorobj.py           # Parser de archivos OBJ
├── MathLib.py             # Operaciones matemáticas
├── BMP_Writer.py          # Exportación de imágenes
└── obj/                   # Modelos y texturas
    ├── Darunai.obj
    ├── Darunai.mtl
    └── *.bmp (texturas)
```

## Implementación Técnica

### Fragment Shaders
Cada shader recibe:
- `verts`: Lista de vértices [A, B, C] con formato [x, y, z, u, v, nx, ny, nz]
- `barycentrics`: Coordenadas baricéntricas [w0, w1, w2]
- `**kwargs`: Parámetros opcionales (material, time, etc.)

### Características Técnicas
- **Interpolación Baricéntrica**: Correcta interpolación de UV y normales
- **Animación Temporal**: Todos los shaders usan el parámetro `time`
- **Soporte de Texturas**: Integración con materiales y mapas de difusión
- **Normalización**: Colores en rango [0,1] con clamp automático
- **Complejidad Matemática**: Uso extensivo de funciones trigonométricas y algoritmos procedurales




## Dependencias

```bash
pip install pygame numpy
```

