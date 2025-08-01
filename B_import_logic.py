# import_logic.py
# Lógica de importación reutilizable para ambos schedulers

from A_data_source import numeros

class ImportLogic:
    def __init__(self):
        self.indice_actual = 0
        self.tamaño_lote = 5
        self.lotes_importados = 0
        self.base_staging = {}
        self.numeros = numeros  # Agregar referencia a los números

    def importar_lote(self):
        # Simular caída después de 3 lotes
        if self.lotes_importados == 3:
            print("¡Simulando caída del servidor!")
            return False, "CRASH"

        # Obtener los próximos 5 números
        inicio = self.indice_actual
        fin = inicio + self.tamaño_lote

        # Si ya no hay más números, terminar
        if inicio >= len(numeros):
            print("¡Ya se importaron todos los números!")
            return False, "COMPLETED"

        # Tomar solo los números que quedan
        lote_actual = numeros[inicio:fin]

        # Simular la importación de cada número y migrarlo a base_staging
        for numero in lote_actual:
            print(f"Importando número: {numero}")
            self.base_staging[numero] = numero

        # Actualizar el índice para el próximo lote
        self.indice_actual = fin
        self.lotes_importados += 1

        print(f"Lote importado. Progreso: {self.indice_actual}/{len(numeros)} números")
        print(f"base_staging: {self.base_staging}")
        
        return True, "CONTINUE"

    def get_staging_data(self):
        return self.base_staging.copy() 