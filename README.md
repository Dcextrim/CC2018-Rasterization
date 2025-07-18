# CC2018-Rasterization

Un rasterizador 3D básico implementado en Python que puede cargar modelos OBJ y renderizarlos con triángulos rellenos de colores aleatorios.

## Características

- **Carga de modelos OBJ**: Soporte para cargar archivos .obj con vértices y caras
- **Renderizado de triángulos rellenos**: Cada triángulo se dibuja con un color aleatorio único
- **Transformaciones 3D**: Soporte completo para traslación, rotación y escalado
- **Control interactivo**: Controles de teclado para manipular el modelo en tiempo real
- **Exportación BMP**: Genera archivos BMP de la imagen renderizada
- **Múltiples tipos de primitivas**: Puntos, líneas y triángulos rellenos

## Archivos principales

- `Rasterizer2025.py` - Archivo principal que ejecuta el rasterizador
- `gl.py` - Biblioteca gráfica con funciones de renderizado
- `model.py` - Clase Model para representar objetos 3D
- `lectorobj.py` - Lector de archivos OBJ
- `shaders.py` - Shaders de vértices para transformaciones
- `BMP_Writer.py` - Generador de archivos BMP
- `MathLib.py` - Biblioteca matemática para matrices de transformación

## Controles

### Movimiento
- **Flechas**: Mover el modelo (arriba, abajo, izquierda, derecha)

### Rotación
- **A/D**: Rotar en Z
- **Q/E**: Rotar en X  
- **Z/C**: Rotar en Y

### Escalado
- **W/S**: Escalar el modelo (aumentar/disminuir)

### Tipos de primitivas
- **1**: Puntos
- **2**: Líneas
- **3**: Triángulos rellenos (por defecto)

## Uso

1. Coloca tu archivo .obj en la carpeta `obj/`
2. Modifica la ruta en `Rasterizer2025.py`:
   ```python
   ruta_archivo = "obj/tu_modelo.obj"
   ```
3. Ejecuta el programa:
   ```bash
   python Rasterizer2025.py
   ```
4. Usa los controles de teclado para manipular el modelo
5. Cierra la ventana para generar el archivo `output.bmp`

## Modelos incluidos

- `Deer.obj` - Modelo de ciervo (usado por defecto)
- `skull.obj` - Modelo de cráneo
- `fatcat.obj` - Modelo de gato
- `cat.obj` - Modelo de gato alternativo
- `girl.obj` - Modelo de persona

## Requisitos

- Python 3.x
- pygame
- numpy

Instala las dependencias con:
```bash
pip install -r requirements.txt
```

## Implementación

El rasterizador implementa:

1. **Carga de OBJ**: Lee vértices y caras desde archivos .obj
2. **Triangulación**: Convierte caras de 4 vértices en triángulos
3. **Transformaciones**: Aplica matrices de traslación, rotación y escalado
4. **Rasterización**: Dibuja triángulos rellenos usando scan-line filling
5. **Colores aleatorios**: Cada triángulo tiene un color único y fijo
6. **Centrado automático**: El modelo se centra y escala automáticamente

## Estructura del proyecto

```
CC2018-Rasterization/
├── Rasterizer2025.py      # Archivo principal
├── gl.py                  # Biblioteca gráfica
├── model.py               # Clase Model
├── lectorobj.py           # Lector OBJ
├── shaders.py             # Shaders
├── BMP_Writer.py          # Generador BMP
├── MathLib.py             # Matemáticas
├── requirements.txt       # Dependencias
├── obj/                   # Modelos 3D
│   ├── Deer.obj
│   ├── skull.obj
│   └── ...
└── README.md              # Este archivo
```

<img width="1397" height="761" alt="image" src="https://github.com/user-attachments/assets/037edc60-3ff7-4f0e-80b6-84137390c1f3" />
