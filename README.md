# Lab 4: Shaders - CC2018 Rasterization

## Objetivo del Laboratorio

El objetivo de este laboratorio es practicar la creación de shaders interesantes utilizando los parámetros disponibles en el rasterizador. Se requiere implementar **cuatro shaders diferentes** que demuestren creatividad y habilidades matemáticas/artísticas.

## Criterios de Evaluación

- **[Criterio subjetivo] 30 puntos** por cada shader implementado (4 shaders × 30 puntos = 120 puntos)
- **Nota máxima: 100 puntos**
- Se evaluarán los shaders más complejos e interesantes
- Los shaders pueden ser Vertex o Fragment Shaders
- Cada vertex shader debe poder usarse simultáneamente con cualquier fragment shader

## Shaders Implementados (2/4)

### 1. Firefly Shader (Fragment Shader)
**Descripción**: Simula el efecto de luciérnagas parpadeando sobre la superficie del modelo

**Características**:
- Parpadeo dinámico usando funciones senoidales
- Color cálido (amarillo/naranja) que simula luz de luciérnagas
- Variación espacial basada en coordenadas UV
- Animación temporal suave
- Mezcla con textura original del modelo

**Control**: Presiona **tecla 6** en el rasterizador

### 2. Hologram Shader (Fragment Shader)
**Descripción**: Crea un efecto holográfico futurista avanzado que mantiene la apariencia del modelo original

**Características**:
- Líneas horizontales tipo "glitch" animadas
- Distorsión visual con interferencia múltiple
- Color azul brillante con bordes eléctricos
- Mezcla inteligente: 40% holograma + 60% textura original
- Pulsación de energía holográfica
- Distorsión horizontal que simula fallas de señal

**Control**: Presiona **tecla 7** en el rasterizador

## Técnicas Implementadas

### Animación Temporal
```python
# Ambos shaders reciben el parámetro 'time' para animaciones
def shader(**kwargs):
    time = kwargs.get("time", 0)
    # Efectos basados en funciones senoidales del tiempo
```

### Interpolación UV
```python
# Interpolación de coordenadas de textura usando coordenadas baricéntricas
tex_u = u * A[3] + v * B[3] + w * C[3]
tex_v = u * A[4] + v * B[4] + w * C[4]
```

### Mezcla de Colores
```python
# Firefly: Emisión sobre textura base
final_color = base_color + emission_effect

# Hologram: Mezcla ponderada
final_color = hologram_color * 0.4 + texture_color * 0.6
```

## Próximos Shaders (2/4 restantes)

Se planea implementar dos shaders adicionales para completar el laboratorio:
- **Shader 3**: [Por definir]
- **Shader 4**: [Por definir]


## Ejecución del Proyecto

### Requisitos del Sistema
```bash
pip install pygame numpy
```

### Ejecución Principal
```bash
python Rasterizer2025.py
```

### Controles del Rasterizador
- **1**: Puntos
- **2**: Líneas
- **3**: Triángulos wireframe
- **4**: Triángulos sólidos (flat shader)
- **5**: Triángulos con textura
- **6**: **Firefly Shader** (luciérnagas)
- **7**: **Hologram Shader** (holograma avanzado)

### Controles de Navegación
- **Flechas**: Mover el modelo (arriba, abajo, izquierda, derecha)
- **W/S**: Escalar el modelo (aumentar/disminuir)
- **A/D**: Rotar en Z
- **Q/E**: Rotar en X
- **Z/C**: Rotar en Y

## Demostración de Shaders

### Scripts de Prueba
```bash
# Probar firefly shader
python test_firefly.py

# Probar hologram shader  
python test_hologram.py

# Demo interactivo de ambos shaders
python demo_shaders.py
```

## Detalles Técnicos de los Shaders

### Firefly Shader
```python
def fireflyShader(**kwargs):
    # Parpadeo senoidal con offset aleatorio por coordenadas UV
    flicker = math.sin(time * 5 + tex_u * 10 + tex_v * 10)
    flicker = max(0, flicker) ** 2  # Suavizar
    
    # Color de emisión cálido
    emission_color = [1.0, 1.0, 0.3]  # Amarillo cálido
    
    # Aplicar emisión al color base
    final_color = [
        min(1, base_color[0] + emission_color[0] * flicker),
        min(1, base_color[1] + emission_color[1] * flicker),
        min(1, base_color[2] + emission_color[2] * flicker)
    ]
```

### Hologram Shader (Avanzado)
```python
def hologramShader(**kwargs):
    # Líneas de escaneo animadas
    scan_lines = (tex_v * 25 + time * 8) % 1.0
    line_pattern = int(scan_lines * 4) % 2
    
    # Interferencia múltiple
    interference1 = math.sin((tex_v + time * 2) * 40) * 0.15
    interference2 = math.sin((tex_v * 3 + time * 5) * 25) * 0.08
    
    # Distorsión horizontal
    horizontal_distort = math.sin((tex_u + time) * 15) * 0.05
    
    # Efecto de bordes eléctricos
    edge_factor = abs(scan_lines - 0.5) * 2
    electric_boost = edge_factor * 0.4
    
    # Pulsación de energía
    pulse = (math.sin(time * 3) + 1) * 0.5
    
    # Mezcla con textura original (40% holo + 60% textura)
    final_color = [
        hologram_color[i] * 0.4 + texture_color[i] * 0.6
        for i in range(3)
    ]
```

## Arquitectura del Proyecto

### Archivos Principales
- `Rasterizer2025.py` - **Aplicación principal con controles de shaders**
- `gl.py` - Motor de renderizado con Z-buffer y sistema de shaders
- `shaders.py` - **Implementación de todos los shaders**
- `model.py` - Clase Model para manejar modelos 3D y transformaciones
- `MathLib.py` - Librería matemática con matrices MVP

### Sistema de Shaders
- `fireflyShader()` - Fragment shader de luciérnagas
- `hologramShader()` - Fragment shader holográfico avanzado
- `textureShader()` - Shader básico de texturas
- `flatShader()` - Shader de iluminación plana
- Vertex shaders compatibles con todos los fragment shaders

### Loaders y Utilidades
- `lectorobj.py` - Cargador de archivos OBJ con soporte UV
- `mtl_reader.py` - Lector de materiales MTL
- `bmp_reader.py` - Lector de texturas BMP
- `png_reader.py` - Lector de texturas PNG
- `BMP_Writer.py` - Generador de imágenes BMP

### Archivos de Prueba y Demo
- `test_firefly.py` - Pruebas del firefly shader
- `test_hologram.py` - Pruebas del hologram shader
- `demo_shaders.py` - Demostración interactiva
- `SHADERS_README.md` - Documentación detallada de shaders
- `HOLOGRAM_TECHNICAL_SUMMARY.md` - Resumen técnico del hologram shader

### Modelo y Texturas
- `obj/Darunai.obj` - Modelo 3D principal
- `obj/Darunai.mtl` - Archivo de materiales
- `obj/*.bmp` - Texturas del modelo (múltiples mapas de color)


## Estructura del Proyecto

```
CC2018-Rasterization/
├── Rasterizer2025.py             # Aplicación principal
├── gl.py                         # Motor de renderizado
├── shaders.py                    # Shaders implementados
├── model.py                      # Sistema de modelos 3D
├── MathLib.py                    # Matemáticas y matrices
├── lectorobj.py                  # Cargador OBJ
├── mtl_reader.py                 # Lector materiales
├── bmp_reader.py                 # Lector BMP
├── png_reader.py                 # Lector PNG
├── BMP_Writer.py                 # Generador imágenes
├── requirements.txt              # Dependencias
├── test_firefly.py               # Pruebas firefly
├── test_hologram.py              # Pruebas hologram
├── demo_shaders.py               # Demo interactivo
├── SHADERS_README.md             # Documentación shaders
├── HOLOGRAM_TECHNICAL_SUMMARY.md # Resumen técnico
├── obj/                          # Modelo y texturas
│   ├── Darunai.obj              # Modelo principal
│   ├── Darunai.mtl              # Materiales
│   └── *.bmp                    # Texturas múltiples
└── README.md                     # Este archivo
```

## Uso de Inteligencia Artificial

Durante el desarrollo de los shaders se utilizó GitHub Copilot para:
- Optimización de funciones matemáticas complejas
- Implementación de efectos de interferencia múltiple
- Depuración de problemas de interpolación UV
- Mejora de la documentación técnica

**Conversación con AI adjunta**: Los detalles de la implementación y conversaciones con GitHub Copilot están documentados en los commits del repositorio y en los comentarios del código fuente.

## Instrucciones de Ejecución

### Instalación Rápida
```bash
# Clonar repositorio
git clone [URL_DEL_REPOSITORIO]
cd CC2018-Rasterization

# Instalar dependencias
pip install pygame numpy

# Ejecutar aplicación principal
python Rasterizer2025.py
```

### Prueba de Shaders
```bash
# Probar shader de luciérnagas
python test_firefly.py

# Probar shader de holograma
python test_hologram.py  

# Ver demo comparativo
python demo_shaders.py
```

### Navegación en la Aplicación
1. **Ejecutar**: `python Rasterizer2025.py`
2. **Controlar modelo**: Usar teclas WASD, QE, ZC, flechas
3. **Cambiar shaders**: Presionar teclas 1-7
4. **Ver efectos**: Los shaders 6 (firefly) y 7 (hologram) se animan automáticamente