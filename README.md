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

### 1. Star (Estrella de Mario)
- **Texturizado**: Sí, texturas doradas y brillantes
- **Complejidad**: Geometría estrellada con detalles procedurales
- **Transformaciones**: Posicionado como elemento central decorativo

### 2. ChainChomp
- **Texturizado**: Sí, texturas metálicas y orgánicas
- **Complejidad**: Personaje esférico con geometría compleja
- **Transformaciones**: Escala y posición ajustadas para prominencia

### 3. FlyGuy (Shy Guy Volador)
- **Texturizado**: Sí, múltiples materiales y texturas coloridas
- **Complejidad**: Personaje volador muy detallado (10/10)
- **Transformaciones**: Posicionado dinámicamente en la escena

### 4. KoopaTroopa
- **Texturizado**: Sí, texturas de caparazón y cuerpo
- **Complejidad**: Personaje con caparazón detallado
- **Transformaciones**: Integrado coherentemente en la composición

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

## 🌟 **Funcionalidad Multi-Shader**

Una característica especial del rasterizador es el **modo Multi-Shader** (Tecla 0), que permite demostrar todos los shaders creativos simultáneamente aplicando un shader diferente a cada modelo:

### Mapeo Automático de Shaders
- **Star** → **Firefly Shader**: La estrella brilla con efecto de luciérnagas doradas
- **ChainChomp** → **Hologram Shader**: El Chain Chomp aparece como un holograma futurista
- **FlyGuy** → **Dissolve Shader**: El Shy Guy volador se desintegra proceduralmente
- **KoopaTroopa** → **ASCII Shader**: El Koopa se convierte en arte ASCII animado

### Beneficios de la Funcionalidad
- **Demostración completa**: Muestra todos los shaders en una sola vista
- **Eficiencia visual**: Permite comparar diferentes efectos simultáneamente
- **Presentación profesional**: Ideal para mostrar la versatilidad del motor
- **Creatividad técnica**: Cada modelo mantiene su shader asignado automáticamente

Esta funcionalidad convierte el rasterizador en una herramienta de demostración completa que exhibe toda la gama de efectos visuales implementados.

## 📸 **Proyección en Perspectiva y Tomas de Cámara**

Los modelos están correctamente proyectados en perspectiva mediante una cámara 3D. Para demostrar las diferentes perspectivas y posicionamiento de cámara, se incluye el archivo **`photoshoot.py`** que permite:

- **Cambio entre 4 modelos**: Q/W/E/T para alternar entre modelos (Star/ChainChomp/FlyGuy/KoopaTroopa)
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
- **Tecla 0**: 🌟 **Multi-Shader** (cada modelo con shader diferente)
  - Star = Firefly Shader
  - ChainChomp = Hologram Shader
  - FlyGuy = Dissolve Shader
  - KoopaTroopa = ASCII Shader
- **Tecla 1**: Puntos
- **Tecla 2**: Líneas
- **Tecla 3**: Triángulos (wireframe)
- **Tecla 4**: Triángulos sólidos
- **Tecla 5**: Triángulos con textura
- **Tecla 6**: Firefly Shader
- **Tecla 7**: Hologram Shader
- **Tecla 8**: Dissolve Shader
- **Tecla 9**: ASCII Shader

### Cambio de Modelos
- **TAB**: Alternar entre los 4 modelos cargados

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
├── png_reader.py          # Soporte para texturas PNG
├── mtl_reader.py          # Lector avanzado de materiales
└── obj/                   # Modelos 3D y texturas
    ├── Star/              # Estrella de Mario con texturas
    ├── ChainChomp/        # Modelo de Chain Chomp
    ├── FlyGuy/            # Shy Guy volador con texturas PNG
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
- **Soporte de Texturas**: Integración completa con materiales y mapas de difusión (BMP/PNG)
- **Z-Buffer**: Manejo correcto de profundidad
- **Carga OBJ/MTL**: Parser completo para modelos y materiales
- **Proyección en Perspectiva**: Cámara 3D con transformaciones correctas
- **Normalización**: Colores en rango [0,1] con clamp automático
- **Complejidad Matemática**: Uso extensivo de funciones trigonométricas y algoritmos procedurales
- **Multi-Shader**: Funcionalidad para aplicar diferentes shaders a cada modelo simultáneamente

## 🎯 **Logros del Proyecto**

- ✅ **4 modelos texturizados** cargados y renderizados correctamente (Star, ChainChomp, FlyGuy, KoopaTroopa)
- ✅ **4 fragment shaders creativos** únicos y complejos (Firefly, Hologram, Dissolve, ASCII)
- ✅ **Proyección en perspectiva** con cámara 3D
- ✅ **Transformaciones coherentes** en el mundo 3D
- ✅ **Escena estéticamente atractiva** con creatividad visual
- ✅ **Modelo muy complejo** (FlyGuy - personaje volador muy detallado)
- ✅ **Soporte PNG/BMP**: Compatibilidad con múltiples formatos de textura
- ✅ **Multi-Shader**: Funcionalidad para demostrar todos los shaders simultáneamente
- ✅ **Sistema de cámaras**: Múltiples perspectivas y ángulos de visión

## 📦 **Dependencias**

```bash
pip install pygame numpy
```

## 🎨 **Criterios Estéticos y Creatividad**

La escena combina elementos del universo de Mario Bros con efectos visuales avanzados:
- **Coherencia temática** entre los modelos seleccionados (estrella, enemigos clásicos)
- **Iluminación dinámica** a través de los shaders procedurales
- **Efectos procedurales** que agregan vida y movimiento a la escena
- **Composición visual** balanceada con diferentes escalas y posiciones
- **Animaciones temporales** que mantienen el interés visual constante
- **Multi-Shader** que permite demostrar la versatilidad completa del motor
- **Compatibilidad universal** con texturas PNG y BMP para máxima flexibilidad

