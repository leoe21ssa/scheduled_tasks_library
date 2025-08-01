from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.interval import IntervalTrigger
import sys
from B_import_logic import ImportLogic

# Crear instancia de la lógica de importación
import_logic = ImportLogic()

def importar_lote():
    success, status = import_logic.importar_lote()
    
    if status == "CRASH":
        scheduler.shutdown()
        sys.exit(1)
    elif status == "COMPLETED":
        scheduler.shutdown()
        return

# Crear el scheduler
scheduler = BlockingScheduler()

# Agregar la tarea que se ejecuta cada 5 segundos
scheduler.add_job(
    func=importar_lote,
    trigger=IntervalTrigger(seconds=5),
    id='importar_lote',
    name='Importar lote de números'
)

print("Iniciando importación de números con APScheduler...")
print("Se importarán 5 números cada 5 segundos")

# Iniciar el scheduler
scheduler.start() 