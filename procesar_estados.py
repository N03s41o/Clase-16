import json
import csv
import os

def procesar_datos():
    input_file = 'Estados.txt'
    output_file = 'resultado.txt'
    
    if not os.path.exists(input_file):
        print(f"Error: No se encontró el archivo {input_file}")
        return

    resultados = []
    
    try:
        with open(input_file, mode='r', encoding='utf-8') as f:
            # Usamos csv.DictReader para manejar las columnas dinámicamente
            reader = csv.DictReader(f)
            
            for row in reader:
                try:
                    # Extraer y convertir datos
                    estado = row['Estado']
                    temp = float(row['Temperatura'])
                    humedad = float(row['Humedad'])
                    costo_alojamiento = float(row['Costo_Alojamiento'])
                    costo_transporte = float(row['Costo_Transporte'])
                    dias_promedio = float(row['Dias_Promedio'])
                    tiempo_traslado = float(row['Tiempo_Traslado'])
                    
                    # Cálculo del costo total estimado
                    costo_total = (costo_alojamiento * dias_promedio) + costo_transporte
                    
                    # Agregar al resultado con el cálculo extra
                    resultado_item = row.copy()
                    resultado_item['Costo_Total'] = costo_total
                    resultados.append(resultado_item)
                    
                except (ValueError, KeyError) as e:
                    print(f"Error procesando fila {row}: {e}")
                    continue
        
        # Guardar como JSON en resultado.txt para que sea fácil de consumir por el HTML
        with open(output_file, mode='w', encoding='utf-8') as f:
            json.dump(resultados, f, indent=4, ensure_ascii=False)
            
        print(f"Procesamiento completado. Datos guardados en {output_file}")
        
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    procesar_datos()
