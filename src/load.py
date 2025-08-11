import pandas as pd

class Loader:
    # Esta es la clase para la etapa de carga de un pipeline ETL. Su función es tomar un DataFrame procesado y guardarlo en un archivo.
    def __init__(self, df):
        # El constructor recibe el DataFrame (df) que ha sido limpiado y transformado. Guarda este DataFrame como un atributo de la clase.
        self.df = df

        # Imprime un mensaje para confirmar que el cargador ha sido inicializado correctamente.
        print('✅ Loader inicializado con el DataFrame.')

    # Este es el método que realiza la acción de carga.
    def load_to_xlsx(self, output_path):
        # El docstring describe la función del método: guardar el DataFrame en un archivo de Excel.
        '''Carga el DataFrame en un archivo de Excel.'''
        try:
            # Usa el método de pandas .to_excel() para guardar el DataFrame. El argumento output_path especifica la ruta y el nombre del archivo de salida. El parámetro index=False es crucial para evitar que pandas escriba la columna de índice en el archivo.
            self.df.to_excel(output_path, index=False)

            # Si la operación es exitosa, se imprime un mensaje de confirmación con la ruta del archivo.
            print(f'✅ Datos cargados exitosamente a: {output_path}')
        except Exception as e:
            # Este bloque 'except' captura cualquier error que pueda ocurrir durante la escritura del archivo. Por ejemplo, si falta la librería openpyxl. Imprime el error para depuración.
            print(f'❌ Error al cargar los datos en Excel: {e}')