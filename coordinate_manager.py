# coordinate_manager.py
# Sistema de gestión de coordenadas para modelos 3D

class CoordinateManager:
    def __init__(self):
        self.initial_positions = {}
        self.models = {}
        
    def register_model(self, model, model_name, model_id):
        """Registra un modelo en el sistema de coordenadas"""
        self.models[model_id] = {
            'model': model,
            'name': model_name
        }
        # Guardar posición inicial
        self.initial_positions[model_id] = {
            'translation': model.translation.copy(),
            'rotation': model.rotation.copy(),
            'scale': model.scale.copy()
        }
    
    def print_model_coordinates(self, model_id):
        """Imprime las coordenadas actuales del modelo"""
        if model_id not in self.models:
            print(f"❌ Modelo {model_id} no encontrado")
            return
            
        model = self.models[model_id]['model']
        model_name = self.models[model_id]['name']
        
        print(f"\n=== COORDENADAS {model_name} ===")
        print(f"Posición (X, Y, Z): ({model.translation[0]:.2f}, {model.translation[1]:.2f}, {model.translation[2]:.2f})")
        print(f"Rotación (X, Y, Z): ({model.rotation[0]:.2f}, {model.rotation[1]:.2f}, {model.rotation[2]:.2f})")
        print(f"Escala (X, Y, Z): ({model.scale[0]:.3f}, {model.scale[1]:.3f}, {model.scale[2]:.3f})")
        print("================================\n")
    
    def print_all_coordinates(self):
        """Imprime las coordenadas de todos los modelos registrados"""
        for model_id in self.models:
            self.print_model_coordinates(model_id)
    
    def save_coordinates_to_file(self):
        """Guarda las coordenadas actuales en un archivo"""
        try:
            with open("model_coordinates.txt", "w") as f:
                f.write("# Coordenadas guardadas automáticamente\n")
                f.write("# Copia estos valores a tu código para usarlos como posiciones iniciales\n\n")
                
                for model_id, model_data in self.models.items():
                    model = model_data['model']
                    model_name = model_data['name']
                    
                    f.write(f"# {model_name}\n")
                    f.write(f"{model_id}.translation = [{model.translation[0]:.2f}, {model.translation[1]:.2f}, {model.translation[2]:.2f}]\n")
                    f.write(f"{model_id}.rotation = [{model.rotation[0]:.2f}, {model.rotation[1]:.2f}, {model.rotation[2]:.2f}]\n")
                    f.write(f"{model_id}.scale = [{model.scale[0]:.3f}, {model.scale[1]:.3f}, {model.scale[2]:.3f}]\n\n")
                
            print("✅ Coordenadas guardadas en 'model_coordinates.txt'")
            return True
        except Exception as e:
            print(f"❌ Error al guardar coordenadas: {e}")
            return False
    
    def create_config_template(self):
        """Crea un archivo de configuración que puedes editar"""
        try:
            with open("model_config_template.py", "w") as f:
                f.write("# Configuración de Modelos - Edita estos valores y luego cópialos al código principal\n\n")
                
                for model_id, model_data in self.models.items():
                    model = model_data['model']
                    model_name = model_data['name']
                    var_name = model_id.upper()
                    
                    f.write(f"# {model_name}\n")
                    f.write(f"{var_name}_TRANSLATION = [{model.translation[0]:.2f}, {model.translation[1]:.2f}, {model.translation[2]:.2f}]\n")
                    f.write(f"{var_name}_ROTATION = [{model.rotation[0]:.2f}, {model.rotation[1]:.2f}, {model.rotation[2]:.2f}]\n")
                    f.write(f"{var_name}_SCALE = [{model.scale[0]:.3f}, {model.scale[1]:.3f}, {model.scale[2]:.3f}]\n\n")
                
                f.write("# Para usar estas coordenadas, copia las líneas correspondientes a tu código:\n")
                for model_id in self.models:
                    var_name = model_id.upper()
                    f.write(f"# {model_id}.translation = {var_name}_TRANSLATION\n")
                    f.write(f"# {model_id}.rotation = {var_name}_ROTATION\n")
                    f.write(f"# {model_id}.scale = {var_name}_SCALE\n")
                
            print("✅ Plantilla de configuración creada en 'model_config_template.py'")
            return True
        except Exception as e:
            print(f"❌ Error al crear plantilla: {e}")
            return False
    
    def reset_model_to_initial(self, model_id):
        """Resetea un modelo a su posición inicial"""
        if model_id not in self.models:
            print(f"❌ Modelo {model_id} no encontrado")
            return False
            
        if model_id not in self.initial_positions:
            print(f"❌ Posición inicial del modelo {model_id} no encontrada")
            return False
        
        model = self.models[model_id]['model']
        initial = self.initial_positions[model_id]
        model_name = self.models[model_id]['name']
        
        model.translation = initial['translation'].copy()
        model.rotation = initial['rotation'].copy()
        model.scale = initial['scale'].copy()
        
        print(f"🔄 {model_name} reseteado a posición inicial")
        return True
    
    def get_model_names(self):
        """Retorna una lista con los nombres de todos los modelos"""
        return [data['name'] for data in self.models.values()]
    
    def get_model_ids(self):
        """Retorna una lista con los IDs de todos los modelos"""
        return list(self.models.keys())
    
    def get_model_by_id(self, model_id):
        """Retorna el modelo correspondiente al ID"""
        if model_id in self.models:
            return self.models[model_id]['model']
        return None
    
    def save_all_configs(self):
        """Guarda tanto el archivo de coordenadas como la plantilla"""
        success1 = self.save_coordinates_to_file()
        success2 = self.create_config_template()
        return success1 and success2
