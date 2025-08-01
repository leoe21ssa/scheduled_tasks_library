import schedule
import time
import sys
from B_import_logic import ImportLogic

# Crear instancia de la lógica de importación
import_logic = ImportLogic()

def importar_lote():
    success, status = import_logic.importar_lote()
    
    if status == "CRASH":
        sys.exit(1)
    elif status == "COMPLETED":
        return schedule.CancelJob

# Programar la tarea para ejecutarse cada 5 segundos
schedule.every(5).seconds.do(importar_lote)

print("Iniciando importación de números...")
print("Se importarán 5 números cada 5 segundos")

# Bucle principal
while True:
    schedule.run_pending()
    time.sleep(1) 