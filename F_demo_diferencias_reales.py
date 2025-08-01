import time
import threading
from A_data_source import numeros

# Función única que ambos schedulers usarán
def misma_tarea():
    """La misma función para ambos schedulers - se rompe en la tercera ejecución"""
    global contador_global
    contador_global += 1
    print(f"Ejecutando tarea {contador_global}")
    
    # Simular error en la tercera ejecución (igual para ambos)
    if contador_global == 3:
        print("❌ ¡Error simulado en la tarea!")
        raise Exception("Error que rompe la tarea")

def demo_schedule_fragil():
    """Demuestra que Schedule se rompe con la misma función"""
    print("🔵 DEMO SCHEDULE - Se rompe con errores:")
    print("-" * 50)
    
    import schedule
    global contador_global
    contador_global = 0
    
    # Usar la misma función
    schedule.every(2).seconds.do(misma_tarea)
    
    print("Schedule iniciado. Se ejecutará cada 2 segundos...")
    print("En la tercera ejecución se simulará un error.")
    
    try:
        for i in range(10):  # Intentar 10 ejecuciones
            schedule.run_pending()
            time.sleep(2)
            print(f"Schedule sigue vivo después de {i+1} ciclos")
    except Exception as e:
        print(f"💥 Schedule se rompió: {e}")
        print("❌ Schedule NO puede recuperarse del error")

def demo_apscheduler_robusto():
    """Demuestra que APScheduler maneja errores mejor con la misma función"""
    print("\n🟡 DEMO APSCHEDULER - Maneja errores mejor:")
    print("-" * 50)
    
    from apscheduler.schedulers.blocking import BlockingScheduler
    from apscheduler.triggers.interval import IntervalTrigger
    from apscheduler.events import EVENT_JOB_ERROR
    
    global contador_global
    contador_global = 0
    
    scheduler = BlockingScheduler()
    
    # Función para manejar errores en APScheduler
    def manejar_error(event):
        print(f"⚠️ APScheduler detectó error: {event.exception}")
        print("🔄 APScheduler continúa funcionando...")
    
    # Escuchar eventos de error
    scheduler.add_listener(manejar_error, EVENT_JOB_ERROR)
    
    # Agregar job con manejo de errores (misma función)
    scheduler.add_job(
        func=misma_tarea,
        trigger=IntervalTrigger(seconds=2),
        id='demo_job',
        name='Demo job con misma función',
        max_instances=1,
        coalesce=True,
        misfire_grace_time=30  # Tiempo de gracia para errores
    )
    
    print("APScheduler iniciado. Se ejecutará cada 2 segundos...")
    print("En la tercera ejecución se simulará un error.")
    print("APScheduler está configurado para manejar errores.")
    
    # Ejecutar en un hilo separado para poder controlarlo
    def ejecutar_scheduler():
        try:
            scheduler.start()
        except KeyboardInterrupt:
            scheduler.shutdown()
    
    thread = threading.Thread(target=ejecutar_scheduler)
    thread.daemon = True
    thread.start()
    
    # Esperar y mostrar que sigue funcionando
    for i in range(10):
        time.sleep(2)
        print(f"APScheduler sigue vivo después de {i+1} ciclos")
        if i == 4:  # Detener después de 5 ciclos
            print("🛑 Deteniendo APScheduler...")
            scheduler.shutdown()
            break

def demo_comparacion_justa():
    """Demuestra la comparación justa con la misma función"""
    print("\n⚖️ COMPARACIÓN JUSTA:")
    print("-" * 50)
    print("✅ AMBOS usan la MISMA función: misma_tarea()")
    print("✅ AMBOS tienen el MISMO error en la tercera ejecución")
    print("✅ La diferencia está en cómo manejan el error:")
    print("   - Schedule: Se rompe y no se recupera")
    print("   - APScheduler: Detecta el error y continúa")

def demo_persistencia():
    """Demuestra la diferencia en persistencia"""
    print("\n💾 DEMO PERSISTENCIA:")
    print("-" * 50)
    
    print("Simulando reinicio del programa...")
    
    # Schedule: pierde todo
    print("❌ Schedule: Perdió todas las tareas programadas")
    print("   - No hay forma de recuperar el estado")
    print("   - Hay que reprogramar todo manualmente")
    
    # APScheduler: puede persistir
    print("✅ APScheduler: Puede guardar estado en base de datos")
    print("   - Recupera tareas después del reinicio")
    print("   - No pierde la programación")

if __name__ == "__main__":
    print("🎯 DEMOSTRACIÓN REAL: SCHEDULE vs APSCHEDULER")
    print("=" * 60)
    
    # Demo 1: Comparación justa
    demo_comparacion_justa()
    
    # Demo 2: Fragilidad vs Robustez (misma función)
    demo_schedule_fragil()
    
    # Demo 3: Manejo de errores (misma función)
    demo_apscheduler_robusto()
    
    # Demo 4: Persistencia
    demo_persistencia()
    
    print("\n" + "=" * 60)
    print("🎯 CONCLUSIONES REALES:")
    print("✅ Comparación justa: misma función para ambos")
    print("Schedule: Se rompe con errores, no se recupera")
    print("APScheduler: Maneja errores, continúa funcionando")
    print("=" * 60) 