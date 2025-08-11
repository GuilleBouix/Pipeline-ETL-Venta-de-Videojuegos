import pandas as pd

class Extractor:
    # Esta es la clase para la etapa de extracción de un pipeline ETL. Su única responsabilidad es leer datos de un archivo y convertirlos en un DataFrame de pandas.
    def __init__(self, filepath):
        # El constructor recibe la ruta del archivo (filepath) como argumento. Guarda esta ruta como un atributo de la clase (self.filepath) para que otros métodos puedan usarla.
        self.filepath = filepath
        
        # Imprime un mensaje informativo para indicar que la extracción ha comenzado.
        print(f'Extrayendo datos de {filepath}')

    # Este es el método que realiza la acción de extracción.
    def extract(self):
        try:
            # Se usa pd.read_csv() para leer el archivo. Esto es una operación crítica que podría fallar si el archivo no existe o está dañado.
            df = pd.read_csv(self.filepath)

            # Si la lectura es exitosa, se imprime un mensaje de confirmación.
            print(f'✅ Datos extraídos exitosamente de {self.filepath}')
            # Se devuelve el DataFrame creado, que contiene los datos del archivo.
            return df
        except FileNotFoundError:
            # Este bloque 'except' se activa si el archivo no se encuentra en la ruta especificada. Imprime un mensaje de error claro y devuelve None para indicar un fallo.
            print(f'❌ Error: El archivo {self.filepath} no se encontró.')
            return None
        except Exception as e:
            # Este bloque 'except' captura cualquier otro tipo de error que pueda ocurrir durante la lectura del archivo.Imprime el error específico y devuelve None para manejar el fallo de manera controlada.
            print(f'❌ Ocurrió un error al extraer los datos: {e}')
            return None