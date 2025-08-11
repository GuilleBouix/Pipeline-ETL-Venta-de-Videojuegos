import pandas as pd

class Transformer:
    # Esta es la clase principal para la etapa de transformación del pipeline ETL. Se encarga de limpiar, corregir y preparar el DataFrame para el análisis.
    def __init__(self, df):
        # El constructor recibe un DataFrame (df) y lo asigna a un atributo de la clase (self.df). Esto permite que todos los métodos dentro de la clase accedan y modifiquen los datos.
        self.df = df

    # Método para eliminar filas duplicadas del DataFrame.
    def remove_duplicates(self):
        # Almacena el número de filas antes de la operación para poder comparar.
        initial_rows = len(self.df)
        print(f"Buscando duplicados... El DataFrame tiene {initial_rows} filas.")
        
        # Usa el método de pandas drop_duplicates() para eliminar las filas duplicadas.
        df_cleaned = self.df.drop_duplicates()
        # Calcula cuántas filas fueron eliminadas.
        removed_rows = initial_rows - len(df_cleaned)

        if removed_rows > 0:
            print(f"✅ Duplicados eliminados: Se quitaron {removed_rows} filas.")
        else:
            print("✅ No se encontraron duplicados.")
        
        # Devuelve el DataFrame sin duplicados.
        return df_cleaned
    
    # Método para eliminar filas que contengan valores nulos (NA).
    def remove_nas(self):
        # Almacena el número de filas antes de la operación.
        initial_rows = len(self.df)
        print(f"Buscando valores nulos (NA)... El DataFrame tiene {initial_rows} filas.")
        
        # Usa el método de pandas dropna() para eliminar las filas con al menos un valor nulo.
        df_cleaned = self.df.dropna()
        # Calcula la cantidad de filas que se eliminaron.
        removed_rows = initial_rows - len(df_cleaned)

        if removed_rows > 0:
            print(f"✅ NAs eliminados: Se quitaron {removed_rows} filas.")
        else:
            print("✅ No se encontraron NAs en filas completas.")
        
        # Devuelve el DataFrame sin valores nulos.
        return df_cleaned
    
    # Método para corregir los tipos de datos de las columnas.
    def clean_data_types(self):
        print("Limpiando y corrigiendo tipos de datos...")
        
        # Guarda los tipos de datos actuales en un diccionario para compararlos después.
        initial_dtypes = self.df.dtypes.to_dict()

        # Convierte la columna 'Año' a un tipo numérico entero. to_numeric convierte valores no numéricos a NaN (errors='coerce'). fillna(0) reemplaza los NaN con 0 antes de convertirlos a entero (astype(int)).
        self.df['Año'] = pd.to_numeric(self.df['Año'], errors='coerce').fillna(0).astype(int)

        # Define una lista de columnas que contienen valores de ventas.
        sales_columns = ['Ventas_NA', 'Ventas_EU', 'Ventas_JP', 'Otras_Ventas', 'Ventas_Globales']
        # Itera sobre cada columna de ventas.
        for col in sales_columns:
            # Usa pd.to_numeric para convertir la columna a un tipo numérico (float). El parámetro errors='coerce' convierte valores no numéricos en NaN.
            self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
        
        # Vuelve a obtener los tipos de datos del DataFrame después de los cambios.
        final_dtypes = self.df.dtypes.to_dict()
        # Compara los tipos de datos iniciales con los finales para ver qué columnas cambiaron.
        for col in initial_dtypes:
            if initial_dtypes[col] != final_dtypes[col]:
                print(f"➡️ Tipo de '{col}' cambiado: de {initial_dtypes[col]} a {final_dtypes[col]}")
        
        print("✅ Limpieza de tipos de datos completada.")
        # Devuelve el DataFrame con los tipos de datos corregidos.
        return self.df