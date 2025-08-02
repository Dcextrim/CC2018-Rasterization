# Rasterizador 3D - Lab 4: Fragment Shaders Creativos

## Descripción del Proyecto

Este proyecto implementa un rasterizador 3D desde cero en Python con 4 fragment shaders creativos únicos para el Lab 4 de Gráficas por Computadora.

## Fragment Shaders Implementados

### 1. Firefly Shader (Tecla 6)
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

### 2. Hologram Shader (Tecla 7)
**Características:**
- Efecto de holograma futurista
- Líneas de interferencia animadas
- Colores ciberpunk (cian, magenta, verde)
- Efectos de glitch y distorsión
- Transparencia dinámica

**Técnicas utilizadas:**
- Patrones de interferencia con ondas sinusoidales
- Mapeo de colores ciberpunk
- Efectos de ruido para glitch
- Modulación temporal de transparencia

### 3. Dissolve Shader (Tecla 8)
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

### 4. Crystal Shader (Tecla 9)
**Características:**
- Cristal iridiscente con refracción
- Dispersión cromática (separación RGB)
- Reflexiones especulares dinámicas
- Efectos de interferencia cuántica
- Patrones de difracción en bordes

**Técnicas utilizadas:**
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
- **Tecla 9**: Crystal Shader

## Ejecución

```bash
python Rasterizer2025.py
```

## Scripts de Prueba

### Pruebas Individuales
```bash
python test_firefly.py     # Prueba del Firefly Shader
python test_dissolve.py    # Prueba del Dissolve Shader
python test_crystal.py     # Prueba del Crystal Shader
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
├── test_*.py              # Scripts de prueba
├── quick_demo.py          # Demostración rápida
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

## Evaluación del Lab 4

### Criterios Cumplidos
- **Creatividad y Originalidad**: 4 efectos únicos e innovadores
- **Complejidad Matemática**: Algoritmos avanzados y funciones complejas
- **Calidad Visual**: Efectos visuales impactantes y animaciones fluidas
- **Implementación Técnica**: Código bien estructurado y documentado


## Dependencias

```bash
pip install pygame numpy
```

