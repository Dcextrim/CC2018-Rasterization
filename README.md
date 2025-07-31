# Lab 3: Cameras & Textures - CC2018 Rasterization

## Objetivo del Ejercicio

El objetivo de este ejercicio es renderizar un modelo OBJ texturizado y visualizarlo desde diferentes ángulos con una cámara con perspectiva.

## Requisitos para Nota Completa

Para obtener la nota completa de esta tarea se debe entregar lo siguiente:

**Código fuente capaz de cargar un archivo .obj y renderizarlo con su textura correspondiente**
**Archivo obj de su elección** (incluido: Darunai.obj)
**Implementación de transformaciones utilizando matrices:**
- Model Matrix
- View Matrix  
- Projection Matrix
- Viewport Matrix

**Photoshoot! 4 tomas del modelo:**
- Medium shot
- Low angle
- High angle
- Dutch angle

**El modelo cargado en el centro de la pantalla y completamente visible en las 4 tomas**
**Instrucciones sobre cómo hacer las 4 tomas**
**4 FrameBuffers finales generados como archivos BMP**

---


## Cómo Ejecutar el Proyecto

### Requisitos del Sistema
```bash
pip install pygame numpy
```

### Ejecución Principal
```bash
python photoshoot_simple.py
```

### Controles Interactivos
- **1-4**: Cambiar entre las diferentes tomas
- **ESC**: Salir del programa
- **ENTER**: Guardar imagen actual manualmente
- **R**: Activar/desactivar rotación automática

## 4 Tomas Implementadas

### 1. Medium Shot
- **Descripción**: Vista frontal estándar del modelo
- **Configuración**: Centrado en pantalla, escala 1.0, rotación 180° para vista frontal
- **Archivo**: `final_shot_1_medium_shot.bmp`

### 2. Low Angle
- **Descripción**: Vista desde abajo hacia arriba (ángulo bajo)
- **Configuración**: Posición baja (70% altura), rotación hacia arriba (-15°), escala 1.0
- **Archivo**: `final_shot_2_low_angle.bmp`

### 3. High Angle
- **Descripción**: Vista desde arriba hacia abajo (ángulo alto)
- **Configuración**: Posición alta (30% altura), rotación hacia abajo (15°), escala 1.0
- **Archivo**: `final_shot_3_high_angle.bmp`

### 4. Dutch Angle
- **Descripción**: Vista inclinada (ángulo holandés) para efecto dramático
- **Configuración**: Descentrado (60% ancho), rotación en Z (25°), escala 1.0
- **Archivo**: `final_shot_4_dutch_angle.bmp`

## Transformaciones MVP Implementadas

### Model Matrix (Matriz del Modelo)
```python
def GetModelMatrix(self):
    translateMat = TranslationMatrix(self.translation[0], self.translation[1], self.translation[2])
    rotateMat = RotationMatrix(self.rotation[0], self.rotation[1], self.rotation[2])
    scaleMat = ScaleMatrix(self.scale[0], self.scale[1], self.scale[2])
    return translateMat * rotateMat * scaleMat
```

### View Matrix (Matriz de Vista)
```python
def LookAtMatrix(eye, target, up):
    # Implementación completa de transformación LookAt
    # Transforma coordenadas del mundo a coordenadas de cámara
    eye = np.array(eye, dtype=np.float64)
    target = np.array(target, dtype=np.float64)
    up = np.array(up, dtype=np.float64)
    
    zaxis = eye - target
    zaxis /= np.linalg.norm(zaxis)
    
    xaxis = np.cross(up, zaxis)
    xaxis /= np.linalg.norm(xaxis)
    
    yaxis = np.cross(zaxis, xaxis)
    
    return np.matrix([
        [xaxis[0], xaxis[1], xaxis[2], -np.dot(xaxis, eye)],
        [yaxis[0], yaxis[1], yaxis[2], -np.dot(yaxis, eye)],
        [zaxis[0], zaxis[1], zaxis[2], -np.dot(zaxis, eye)],
        [0, 0, 0, 1]
    ])
```

### Projection Matrix (Matriz de Proyección)
```python
def PerspectiveMatrix(fov, aspect, near, far):
    # Implementación de proyección en perspectiva
    f = 1 / tan(radians(fov)/2)
    return np.matrix([
        [f/aspect, 0, 0, 0],
        [0, f, 0, 0],
        [0, 0, (far+near)/(near-far), (2*far*near)/(near-far)],
        [0, 0, -1, 0]
    ])
```

### Viewport Matrix (Matriz de Viewport)
```python
def ViewportMatrix(width, height):
    # Transforma coordenadas NDC a coordenadas de pantalla
    return np.matrix([
        [width/2, 0, 0, width/2],
        [0, height/2, 0, height/2],
        [0, 0, 0.5, 0.5],
        [0, 0, 0, 1]
    ])
```

## Archivos del Proyecto

### Archivos Principales
- `photoshoot.py` - **Script para las tomas**
- `gl.py` - Motor de renderizado con Z-buffer y shaders
- `model.py` - Clase Model para manejar modelos 3D y transformaciones
- `MathLib.py` - Librería matemática con matrices MVP completas

### Loaders y Readers
- `lectorobj.py` - Cargador de archivos OBJ con soporte para texturas UV
- `mtl_reader.py` - Lector de archivos MTL (materiales)
- `bmp_reader.py` - Lector de texturas BMP personalizado  
- `png_reader.py` - Lector de texturas PNG personalizado

### Otros Archivos
- `shaders.py` - Shaders de vértices y fragmentos para texturas
- `BMP_Writer.py` - Generador de archivos BMP para las capturas
- `requirements.txt` - Dependencias del proyecto

### Modelo Incluido
- `obj/Darunai.obj` - Modelo 3D texturizado principal
- `obj/Darunai.mtl` - Archivo de materiales
- `obj/*.bmp` - Texturas del modelo

### Resultados Generados
- `final_shot_1_medium_shot.bmp` - Medium Shot  
- `final_shot_2_low_angle.bmp` - Low Angle
- `final_shot_3_high_angle.bmp` - High Angle
- `final_shot_4_dutch_angle.bmp` - Dutch Angle

## 📊 Configuraciones Técnicas de las Tomas

| Toma | Traslación | Rotación | Escala | Rotación Final | Efecto Visual |
|------|------------|----------|---------|----------------|---------------|
| **Medium Shot** | [480, 270, 0] | [0, 180, 0] | [1.0, 1.0, 1.0] | 180° | Vista frontal centrada |
| **Low Angle** | [480, 378, 0] | [-15, 180, 0] | [1.0, 1.0, 1.0] | 225° | Perspectiva desde abajo |
| **High Angle** | [480, 162, 0] | [15, 180, 0] | [1.0, 1.0, 1.0] | 150° | Perspectiva desde arriba |
| **Dutch Angle** | [576, 243, 0] | [0, 180, 25] | [1.0, 1.0, 1.0] | 195° | Efecto inclinado dramático |

## Características Técnicas

### Renderizado Avanzado
- **Z-buffer**: Manejo correcto de oclusión y profundidad
- **Mapeo de texturas**: Coordenadas UV preservadas y aplicadas
- **Shaders personalizables**: Vertex y fragment shaders
- **Múltiples primitivas**: Soporte para triángulos texturizados

### Sistema de Transformaciones
- **Matrices homogéneas 4x4**: Para todas las transformaciones
- **Pipeline MVP completo**: Model → View → Projection → Viewport
- **Transformaciones en tiempo real**: Aplicadas dinámicamente
- **Preservación de datos**: UV, normales, y materiales

### Carga de Modelos
- **Formato OBJ**: Soporte completo con texturas
- **Materiales MTL**: Carga automática de propiedades
- **Múltiples texturas**: PNG y BMP soportados
- **Optimización automática**: Centrado y escalado inteligente

## Estructura del Proyecto

```
CC2018-Rasterization/
├── photoshoot.py                 # Script para las fotos
├── gl.py                         # Motor de renderizado
├── model.py                      # Modelo 3D
├── MathLib.py                    # Matrices MVP
├── lectorobj.py                  # Cargador OBJ
├── mtl_reader.py                 # Lector MTL
├── bmp_reader.py                 # Lector BMP (necesario)
├── png_reader.py                 # Lector PNG (necesario)
├── BMP_Writer.py                 # Generador BMP
├── shaders.py                    # Shaders
├── requirements.txt              # Dependencias
├── obj/                          # Modelo y texturas
│   ├── Darunai.obj              # Modelo principal
│   ├── Darunai.mtl              # Materiales
│   └── *.bmp                    # Texturas
├── final_shot_1_medium_shot.bmp  # Resultado 1
├── final_shot_2_low_angle.bmp    # Resultado 2
├── final_shot_3_high_angle.bmp   # Resultado 3
└── final_shot_4_dutch_angle.bmp  # Resultado 4
```

## Instrucciones de Ejecución

### Paso a Paso
1. **Instalar dependencias**:
   ```bash
   pip install pygame numpy
   ```
   
2. **Ejecutar el photoshoot**:
   ```bash
   python photoshoot.py
   ```
   
3. **Interactuar (opcional)**:
   - Presiona `1-4` para ver cada toma
   - Presiona `R` para rotación automática
   - Presiona `ENTER` para guardar manualmente
   
4. **Obtener resultados**:
   - Al finalizar se generan automáticamente las 4 imágenes BMP
   - Cada imagen muestra el modelo completo desde un ángulo diferente

### Verificación de Resultados
```bash
# Verifica que se generaron los 4 archivos:
# ✓ final_shot_1_medium_shot.bmp
# ✓ final_shot_2_low_angle.bmp  
# ✓ final_shot_3_high_angle.bmp
# ✓ final_shot_4_dutch_angle.bmp
```