# Rasterizador 3D - Proyecto Final

## Descripción del Proyecto

Este proyecto implementa un rasterizador 3D completo desde cero en Python que demuestra los conocimientos adquiridos durante la primera mitad del curso de Gráficas por Computadora.

## Objetivos del Proyecto

El rasterizador lee archivos OBJ, aplica múltiples shaders creativos y renderiza escenas complejas a archivos BMP, cumpliendo con los siguientes objetivos:

### 🎯 **Puntuación del Proyecto (100 puntos máximo)**

- **40 puntos**: 4 modelos texturizados cargados y renderizados
- **40 puntos**: 4 fragment shaders creativos únicos aplicados
- **10 puntos**: Complejidad del modelo más complejo
- **10 puntos**: Criterio estético y creatividad de la escena

## 🎮 **Modelos 3D Implementados (40 puntos)**

### 1. Plataforma (BowserStadium)
- **Texturizado**: Sí, múltiples texturas BMP
- **Complejidad**: Escenario arquitectónico detallado
- **Transformaciones**: Posicionado como base de la escena

### 2. ChainChomp
- **Texturizado**: Sí, texturas metálicas y orgánicas
- **Complejidad**: Personaje con geometría compleja
- **Transformaciones**: Escala y posición ajustadas

### 3. Darunai
- **Texturizado**: Sí, múltiples materiales y texturas
- **Complejidad**: Personaje humanoid muy complejo (10/10)
- **Transformaciones**: Posicionado prominentemente

### 4. KoopaTroopa
- **Texturizado**: Sí, texturas de caparazón y cuerpo
- **Complejidad**: Personaje con caparazón detallado
- **Transformaciones**: Integrado coherentemente

## 🎨 **Fragment Shaders Creativos (40 puntos)**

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

![alt text](image-3.png)

## 📸 **Proyección en Perspectiva y Tomas de Cámara**

Los modelos están correctamente proyectados en perspectiva mediante una cámara 3D. Para demostrar las diferentes perspectivas y posicionamiento de cámara, se incluye el archivo **`photoshoot.py`** que permite:

- **Cambio entre 4 modelos**: Q/W/E/T para alternar entre modelos
- **4 tomas de cámara**: 1-4 para diferentes perspectivas
  - **Medium Shot**: Vista frontal estándar
  - **Low Angle**: Vista desde abajo hacia arriba
  - **High Angle**: Vista desde arriba hacia abajo
  - **Dutch Angle**: Vista inclinada
- **Rotación automática**: Para mejor visualización
- **Escalas optimizadas**: Cada modelo con tamaño apropiado

## 🎮 **Controles de la Aplicación Principal**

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

## 🚀 **Ejecución**

### Aplicación Principal
```bash
python Rasterizer2025.py
```

### Demostración de Perspectivas de Cámara
```bash
python photoshoot.py
```

## 📁 **Estructura del Proyecto**

```
CC2018-Rasterization/
├── Rasterizer2025.py      # Aplicación principal con todos los shaders
├── photoshoot.py          # Demostración de perspectivas de cámara
├── gl.py                  # Motor de renderizado desde cero
├── shaders.py             # Fragment shaders implementados
├── model.py               # Sistema de carga de modelos 3D
├── lectorobj.py           # Parser de archivos OBJ/MTL
├── MathLib.py             # Operaciones matemáticas 3D
├── BMP_Writer.py          # Exportación de imágenes BMP
└── obj/                   # Modelos 3D y texturas
    ├── Plataforma/        # BowserStadium con texturas
    ├── ChainChomp/        # Modelo de Chain Chomp
    ├── Darunai/           # Personaje complejo principal
    └── KoopaTroopa/       # Koopa Troopa con caparazón
```

## 🏗️ **Implementación Técnica**

### Fragment Shaders
Cada shader recibe:
- `verts`: Lista de vértices [A, B, C] con formato [x, y, z, u, v, nx, ny, nz]
- `barycentrics`: Coordenadas baricéntricas [w0, w1, w2]
- `**kwargs`: Parámetros opcionales (material, time, etc.)

### Características Técnicas del Rasterizador
- **Interpolación Baricéntrica**: Correcta interpolación de UV y normales
- **Animación Temporal**: Todos los shaders usan el parámetro `time`
- **Soporte de Texturas**: Integración completa con materiales y mapas de difusión
- **Z-Buffer**: Manejo correcto de profundidad
- **Carga OBJ/MTL**: Parser completo para modelos y materiales
- **Proyección en Perspectiva**: Cámara 3D con transformaciones correctas
- **Normalización**: Colores en rango [0,1] con clamp automático
- **Complejidad Matemática**: Uso extensivo de funciones trigonométricas y algoritmos procedurales

## 🎯 **Logros del Proyecto**

- ✅ **4 modelos texturizados** cargados y renderizados correctamente
- ✅ **4 fragment shaders creativos** únicos y complejos
- ✅ **Proyección en perspectiva** con cámara 3D
- ✅ **Transformaciones coherentes** en el mundo 3D
- ✅ **Escena estéticamente atractiva** con creatividad visual
- ✅ **Modelo muy complejo** (Darunai - personaje humanoid detallado)
- 🔄 **Bump mapping** (por implementar)

## 📦 **Dependencias**

```bash
pip install pygame numpy
```

## 🎨 **Criterios Estéticos y Creatividad**

La escena combina elementos del universo de Mario Bros con efectos visuales avanzados:
- **Coherencia temática** entre los modelos seleccionados
- **Iluminación dinámica** a través de los shaders
- **Efectos procedurales** que agregan vida a la escena
- **Composición visual** balanceada con diferentes escalas
- **Animaciones temporales** que mantienen el interés visual

