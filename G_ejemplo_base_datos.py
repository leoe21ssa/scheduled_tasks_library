# ejemplo_base_datos.py
# Demuestra cómo APScheduler crea automáticamente las tablas

from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.jobstores.sqlalchemy import SQLAlchemyJobStore
from apscheduler.triggers.interval import IntervalTrigger
import time

def tarea_ejemplo():
    print(f"Tarea ejecutada a las {time.strftime('%H:%M:%S')}")

def demo_base_datos_automatica():
    print("🗄️ DEMO: APScheduler crea tablas automáticamente")
    print("=" * 60)
    
    # URL de la base de datos SQLite
    # Si no existe, se crea automáticamente
    db_url = "sqlite:///ejemplo_scheduler.db"
    
    print(f"📁 Base de datos: {db_url}")
    print("✅ APScheduler creará las tablas automáticamente")
    
    # Crear scheduler con persistencia en base de datos
    scheduler = BlockingScheduler(
        jobstores={
            'default': SQLAlchemyJobStore(url=db_url)
        }
    )
    
    # Agregar una tarea
    scheduler.add_job(
        func=tarea_ejemplo,
        trigger=IntervalTrigger(seconds=5),
        id='tarea_ejemplo',
        name='Tarea de ejemplo',
        replace_existing=True
    )
    
    print("✅ Tarea agregada al scheduler")
    print("✅ Tablas creadas automáticamente en la base de datos")
    print("✅ Si reinicias el programa, la tarea seguirá programada")
    
    # Mostrar las tareas programadas
    jobs = scheduler.get_jobs()
    print(f"📋 Tareas programadas: {len(jobs)}")
    for job in jobs:
        print(f"   - {job.name} (ID: {job.id})")
    
    print("\n🔄 Iniciando scheduler por 15 segundos...")
    print("💡 Presiona Ctrl+C para detener")
    
    try:
        scheduler.start()
    except KeyboardInterrupt:
        print("\n🛑 Scheduler detenido")
        scheduler.shutdown()

def verificar_tablas_creadas():
    """Verifica que las tablas se crearon"""
    print("\n🔍 VERIFICANDO TABLAS CREADAS:")
    print("-" * 40)
    
    import sqlite3
    import os
    
    db_file = "ejemplo_scheduler.db"
    
    if os.path.exists(db_file):
        print(f"✅ Base de datos creada: {db_file}")
        
        # Conectar y ver tablas
        conn = sqlite3.connect(db_file)
        cursor = conn.cursor()
        
        # Ver todas las tablas
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tablas = cursor.fetchall()
        
        print("📋 Tablas creadas por APScheduler:")
        for tabla in tablas:
            print(f"   - {tabla[0]}")
        
        # Ver contenido de la tabla de jobs
        if tablas:
            cursor.execute(f"SELECT * FROM {tablas[0][0]} LIMIT 3;")
            filas = cursor.fetchall()
            print(f"📊 Registros en {tablas[0][0]}: {len(filas)}")
        
        conn.close()
    else:
        print("❌ Base de datos no encontrada")

if __name__ == "__main__":
    print("🚀 DEMOSTRACIÓN: APScheduler + Base de Datos")
    print("=" * 60)
    
    # Demo 1: Crear scheduler con base de datos
    demo_base_datos_automatica()
    
    # Demo 2: Verificar que se crearon las tablas
    verificar_tablas_creadas()
    
    print("\n" + "=" * 60)
    print("📚 RESUMEN:")
    print("✅ APScheduler crea las tablas automáticamente")
    print("✅ No necesitas crear tablas manualmente")
    print("✅ Las tareas persisten entre reinicios")
    print("=" * 60) 