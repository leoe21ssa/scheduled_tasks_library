import time
import threading
import json
import os
from A_data_source import numeros

# Archivo para simular persistencia
ESTADO_FILE = "estado_servidor.json"

def guardar_estado(progreso, scheduler_type):
    """Guarda el estado actual en un archivo"""
    estado = {
        "progreso": progreso,
        "scheduler": scheduler_type,
        "timestamp": time.time()
    }
    with open(ESTADO_FILE, 'w') as f:
        json.dump(estado, f)
    print(f"💾 Estado guardado: {progreso} registros procesados")

def cargar_estado():
    """Carga el estado guardado"""
    if os.path.exists(ESTADO_FILE):
        with open(ESTADO_FILE, 'r') as f:
            return json.load(f)
    return None

def simular_importacion_schedule():
    """Simula importación con Schedule - se pierde todo al caer"""
    print("🔵 SCHEDULE - Simulando caída del servidor:")
    print("-" * 50)
    
    import schedule
    
    progreso = 0
    lote_size = 5
    
    def importar_lote():
        nonlocal progreso
        lote = numeros[progreso:progreso + lote_size]
        for num in lote:
            print(f"Schedule importando: {num}")
        progreso += lote_size
        print(f"Schedule progreso: {progreso}/{len(numeros)}")
        
        # Simular caída después del segundo lote
        if progreso == 10:
            print("💥 ¡CAÍDA DEL SERVIDOR!")
            print("❌ Schedule perdió todo el progreso")
            raise Exception("Servidor caído")
    
    schedule.every(3).seconds.do(importar_lote)
    
    try:
        for i in range(5):  # 5 ciclos antes de la caída
            schedule.run_pending()
            time.sleep(3)
    except Exception as e:
        print(f"💥 Schedule se detuvo: {e}")
        print("❌ No hay forma de recuperar el progreso perdido")

def simular_importacion_apscheduler():
    """Simula importación con APScheduler - puede recuperarse"""
    print("\n🟡 APSCHEDULER - Simulando caída del servidor:")
    print("-" * 50)
    
    from apscheduler.schedulers.blocking import BlockingScheduler
    from apscheduler.triggers.interval import IntervalTrigger
    from apscheduler.events import EVENT_JOB_ERROR
    
    progreso = 0
    lote_size = 5
    
    def importar_lote():
        nonlocal progreso
        lote = numeros[progreso:progreso + lote_size]
        for num in lote:
            print(f"APScheduler importando: {num}")
        progreso += lote_size
        print(f"APScheduler progreso: {progreso}/{len(numeros)}")
        
        # Guardar progreso después de cada lote
        guardar_estado(progreso, "apscheduler")
        
        # Simular caída después del segundo lote
        if progreso == 10:
            print("💥 ¡CAÍDA DEL SERVIDOR!")
            print("✅ APScheduler guardó el progreso")
            raise Exception("Servidor caído")
    
    def manejar_error(event):
        print(f"⚠️ APScheduler detectó caída: {event.exception}")
        print("💾 Progreso guardado, se puede recuperar")
    
    scheduler = BlockingScheduler()
    scheduler.add_listener(manejar_error, EVENT_JOB_ERROR)
    
    scheduler.add_job(
        func=importar_lote,
        trigger=IntervalTrigger(seconds=3),
        id='import_job',
        name='Importación con persistencia',
        max_instances=1,
        coalesce=True
    )
    
    # Ejecutar en hilo separado
    def ejecutar():
        try:
            scheduler.start()
        except KeyboardInterrupt:
            scheduler.shutdown()
    
    thread = threading.Thread(target=ejecutar)
    thread.daemon = True
    thread.start()
    
    # Esperar hasta la caída
    for i in range(5):
        time.sleep(3)
        if i == 2:  # Después del segundo lote
            print("🛑 Simulando caída...")
            scheduler.shutdown()
            break

def simular_reinicio_servidor():
    """Simula el reinicio del servidor"""
    print("\n🔄 SIMULANDO REINICIO DEL SERVIDOR:")
    print("-" * 50)
    
    # Verificar estado guardado
    estado = cargar_estado()
    
    if estado:
        print(f"✅ Estado encontrado:")
        print(f"   - Progreso: {estado['progreso']} registros")
        print(f"   - Scheduler: {estado['scheduler']}")
        print(f"   - Timestamp: {estado['timestamp']}")
        
        if estado['scheduler'] == 'apscheduler':
            print("🟡 APSCHEDULER puede continuar desde donde se quedó")
            continuar_importacion_apscheduler(estado['progreso'])
        else:
            print("🔵 SCHEDULE no puede recuperar el progreso")
    else:
        print("❌ No hay estado guardado para recuperar")

def continuar_importacion_apscheduler(progreso_inicial):
    """Continúa la importación desde donde se quedó"""
    print(f"\n🔄 CONTINUANDO IMPORTACIÓN desde registro {progreso_inicial}:")
    print("-" * 50)
    
    from apscheduler.schedulers.blocking import BlockingScheduler
    from apscheduler.triggers.interval import IntervalTrigger
    
    progreso = progreso_inicial
    lote_size = 5
    
    def importar_lote():
        nonlocal progreso
        lote = numeros[progreso:progreso + lote_size]
        for num in lote:
            print(f"APScheduler importando: {num}")
        progreso += lote_size
        print(f"APScheduler progreso: {progreso}/{len(numeros)}")
        
        if progreso >= len(numeros):
            print("✅ Importación completada después del reinicio")
            return
        
        guardar_estado(progreso, "apscheduler")
    
    scheduler = BlockingScheduler()
    scheduler.add_job(
        func=importar_lote,
        trigger=IntervalTrigger(seconds=2),
        id='continuar_job',
        name='Continuar importación',
        max_instances=1
    )
    
    print("🔄 APScheduler reiniciado y continuando...")
    
    # Ejecutar por un tiempo limitado
    def ejecutar():
        try:
            scheduler.start()
        except KeyboardInterrupt:
            scheduler.shutdown()
    
    thread = threading.Thread(target=ejecutar)
    thread.daemon = True
    thread.start()
    
    # Esperar hasta completar
    for i in range(10):
        time.sleep(2)
        if progreso >= len(numeros):
            print("🎉 ¡Importación completada exitosamente!")
            break

def limpiar_archivo_estado():
    """Limpia el archivo de estado para nueva demo"""
    if os.path.exists(ESTADO_FILE):
        os.remove(ESTADO_FILE)
        print("🧹 Archivo de estado limpiado")

if __name__ == "__main__":
    print("💥 DEMO: CAÍDA Y REINICIO DEL SERVIDOR")
    print("=" * 60)
    
    # Limpiar estado anterior
    limpiar_archivo_estado()
    
    # Demo 1: Schedule se pierde todo
    simular_importacion_schedule()
    
    # Demo 2: APScheduler guarda progreso
    simular_importacion_apscheduler()
    
    # Demo 3: Reinicio del servidor
    simular_reinicio_servidor()
    
    print("\n" + "=" * 60)
    print("📊 CONCLUSIONES SOBRE CAÍDAS:")
    print("Schedule: ❌ Pierde todo el progreso")
    print("APScheduler: ✅ Puede recuperar y continuar")
    print("=" * 60) 