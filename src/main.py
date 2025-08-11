from extract import Extractor
from transform import Transformer
from load import Loader
import pandas as pd
import os

def main():
    # Limpia la pantalla para una salida limpia.
    os.system('cls')

    # Rutas de archivos
    input_filepath = 'data/raw/venta_videojuegos.csv'
    output_filepath = 'data/processed/venta_videojuegos.xlsx'

    # --- Extracción (E) ---

    # Inicia la extracción y lee el CSV en un DataFrame.
    extractor = Extractor(input_filepath)
    df = extractor.extract()

    # Si la extracción tiene éxito, continúa con el pipeline.
    if df is not None:
        print('✅ Extracción de datos completada.')
        
        # --- Transformación (T) ---

        # Inicia la transformación y aplica las limpiezas.
        transformer = Transformer(df)
        df_transformed = transformer.remove_duplicates()
        df_transformed = transformer.remove_nas()
        df_transformed = transformer.clean_data_types()

        # --- Carga (L) ---

        # Inicia la carga y guarda el DataFrame transformado en un archivo.
        loader = Loader(df_transformed)
        loader.load_to_xlsx(output_filepath)
    else:
        # Muestra un mensaje si la extracción falla.
        print('❌ La extracción de datos falló.')

if __name__ == "__main__":
    main()  