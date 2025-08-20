# model_positions.py
# Configuración de posiciones predefinidas para los modelos

# Modelo 1 - Plataforma (BowserStadium1)
MODEL1_TRANSLATION = [919.89, 18.55, 2.81]
MODEL1_ROTATION = [-18.10, 34.46, 0.00]
MODEL1_SCALE = [34.259, 34.259, 34.259]

# Modelo 2 - ChainChomp
MODEL2_TRANSLATION = [528.96, 437.47, 0.02]
MODEL2_ROTATION = [-1.90, 86.68, -5.58]
MODEL2_SCALE = [2.182, 2.182, 2.182]

# Modelo 3 - Darunai (posiciones iniciales, ajustar según necesidad)
MODEL3_TRANSLATION = [93.85, 265.02, 0.00]
MODEL3_ROTATION = [-4.26, 169.50, 0.24]
MODEL3_SCALE = [0.442, 0.442, 0.442]

# Modelo 4 - KoopaTroopa (posiciones iniciales, ajustar según necesidad)
MODEL4_TRANSLATION = [477.80, 137.10, 0.00]
MODEL4_ROTATION = [0.00, 282.56, -2.18]
MODEL4_SCALE = [60.316, 60.316, 60.316]

def apply_model_positions(model1, model2, model3=None, model4=None):
    """Aplica las posiciones predefinidas a los modelos"""
    # Aplicar coordenadas al Modelo 1
    model1.translation = MODEL1_TRANSLATION.copy()
    model1.rotation = MODEL1_ROTATION.copy()
    model1.scale = MODEL1_SCALE.copy()
    
    # Aplicar coordenadas al Modelo 2
    model2.translation = MODEL2_TRANSLATION.copy()
    model2.rotation = MODEL2_ROTATION.copy()
    model2.scale = MODEL2_SCALE.copy()
    
    # Aplicar coordenadas al Modelo 3 si existe
    if model3 is not None:
        model3.translation = MODEL3_TRANSLATION.copy()
        model3.rotation = MODEL3_ROTATION.copy()
        model3.scale = MODEL3_SCALE.copy()
    
    # Aplicar coordenadas al Modelo 4 si existe
    if model4 is not None:
        model4.translation = MODEL4_TRANSLATION.copy()
        model4.rotation = MODEL4_ROTATION.copy()
        model4.scale = MODEL4_SCALE.copy()
    
    models_applied = 2
    if model3 is not None:
        models_applied += 1
    if model4 is not None:
        models_applied += 1
    
    print(f"Posiciones predefinidas aplicadas a {models_applied} modelos")
