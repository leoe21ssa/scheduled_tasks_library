import time
import schedule
import threading
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.executors.pool import ThreadPoolExecutor, ProcessPoolExecutor
import psutil
import os
import math

class DemoRecursosSimple:
    """Demo simple para ver diferencias de recursos en consola"""
    
    def __init__(self):
        self.metricas_schedule = {'cpu': [], 'memoria': []}
        self.metricas_apscheduler = {'cpu': [], 'memoria': []}
        self.ejecutando = False
        
    def obtener_metricas(self):
        """Obtiene métricas actuales del proceso"""
        proceso = psutil.Process()
        cpu = proceso.cpu_percent()
        memoria = proceso.memory_info().rss / 1024 / 1024  # MB
        return cpu, memoria
    
    def tarea_intensiva_cpu_sostenida(self):
        """Tarea que consume CPU de manera SOSTENIDA por varios segundos"""
        print(f"🔥 Iniciando tarea intensiva de CPU (sostenida)...")
        
        # Trabajo intensivo que dura varios segundos
        inicio = time.time()
        resultado = 0
        
        # Bucle que consume CPU por 3-5 segundos
        while time.time() - inicio < 4:  # 4 segundos de trabajo intensivo
            # Cálculos matemáticos complejos
            for i in range(10000):
                resultado += math.sin(i) * math.cos(i) * math.sqrt(i)
                resultado = abs(resultado) % 1000000  # Evitar overflow
            
            # También hacer cálculos de números primos
            for n in range(1000, 2000):
                es_primo = True
                for i in range(2, int(math.sqrt(n)) + 1):
                    if n % i == 0:
                        es_primo = False
                        break
                if es_primo:
                    resultado += n
        
        print(f"✅ Tarea intensiva completada - Resultado: {resultado:.2f}")
    
    def tarea_intensiva_memoria_sostenida(self):
        """Tarea que consume memoria de manera SOSTENIDA"""
        print(f"💾 Iniciando tarea intensiva de memoria (sostenida)...")
        
        # Crear y mantener matrices en memoria por varios segundos
        matrices = []
        inicio = time.time()
        
        while time.time() - inicio < 3:  # 3 segundos de trabajo con memoria
            # Crear matriz grande
            matriz = [[float(x + y) for y in range(500)] for x in range(500)]
            matrices.append(matriz)
            
            # Realizar cálculos con todas las matrices
            for i, mat in enumerate(matrices):
                suma = sum(sum(fila) for fila in mat)
                matrices[i] = [[x * suma for x in fila] for fila in mat]
            
            # Mantener solo las últimas 5 matrices para no saturar memoria
            if len(matrices) > 5:
                matrices = matrices[-5:]
        
        # Liberar memoria
        del matrices
        print(f"✅ Tarea intensiva de memoria completada")
    
    def tarea_mixta_sostenida(self):
        """Tarea que consume CPU y memoria de manera SOSTENIDA"""
        print(f"⚡ Iniciando tarea mixta (sostenida)...")
        
        inicio = time.time()
        datos = []
        
        # Crear y procesar datos por varios segundos
        while time.time() - inicio < 5:  # 5 segundos de trabajo mixto
            # Crear nuevos datos
            for i in range(10000):
                dato = {
                    'id': i,
                    'valor': math.sin(i) * math.cos(i),
                    'lista': [j * 2 for j in range(50)]
                }
                datos.append(dato)
            
            # Procesar todos los datos
            resultados = []
            for dato in datos:
                resultado = sum(dato['lista']) * dato['valor']
                resultado = math.sqrt(abs(resultado))
                resultados.append(resultado)
            
            # Calcular estadísticas
            if resultados:
                promedio = sum(resultados) / len(resultados)
                maximo = max(resultados)
                minimo = min(resultados)
            
            # Mantener solo los últimos 50000 datos para no saturar memoria
            if len(datos) > 50000:
                datos = datos[-50000:]
        
        print(f"✅ Tarea mixta completada - Datos procesados: {len(datos)}")
    
    def monitorear_en_tiempo_real(self, libreria: str, duracion: int):
        """Monitorea recursos en tiempo real y muestra en consola"""
        print(f"\n MONITOREANDO {libreria.upper()} - {duracion} segundos")
        print("="*60)
        print("⏰ Tiempo | CPU% | Memoria(MB) | Estado")
        print("-"*60)
        
        inicio = time.time()
        while time.time() - inicio < duracion:
            cpu, memoria = self.obtener_metricas()
            
            # Guardar métricas
            if libreria == 'schedule':
                self.metricas_schedule['cpu'].append(cpu)
                self.metricas_schedule['memoria'].append(memoria)
            else:
                self.metricas_apscheduler['cpu'].append(cpu)
                self.metricas_apscheduler['memoria'].append(memoria)
            
            # Mostrar en tiempo real
            tiempo_actual = time.time() - inicio
            estado = "🔥" if cpu > 50 else "⚡" if cpu > 20 else ""
            print(f"⏱️  {tiempo_actual:5.1f}s | {cpu:5.1f}% | {memoria:8.1f}MB | {estado}")
            
            time.sleep(1)  # Actualizar cada segundo
        
        print("-"*60)
        print(f"✅ Monitoreo de {libreria} completado")
    
    def probar_schedule(self, duracion: int = 30):
        """Prueba Schedule con tareas intensivas sostenidas"""
        print("\n🚀 INICIANDO PRUEBA CON SCHEDULE")
        print("="*50)
        
        # Configurar tareas intensivas con intervalos más cortos
        schedule.every(6).seconds.do(self.tarea_intensiva_cpu_sostenida)
        schedule.every(8).seconds.do(self.tarea_intensiva_memoria_sostenida)
        schedule.every(10).seconds.do(self.tarea_mixta_sostenida)
        
        # Iniciar monitoreo en thread separado
        thread_monitor = threading.Thread(
            target=self.monitorear_en_tiempo_real, 
            args=('schedule', duracion)
        )
        thread_monitor.daemon = True
        thread_monitor.start()
        
        # Ejecutar schedule
        inicio = time.time()
        while time.time() - inicio < duracion:
            schedule.run_pending()
            time.sleep(0.1)
        
        thread_monitor.join()
        print("✅ Prueba de Schedule terminada")
    
    def probar_apscheduler(self, duracion: int = 30, num_nucleos: int = 4, usar_multinucleo: bool = True):
        """Prueba APScheduler con tareas intensivas sostenidas"""
        print(f"\n⚡ INICIANDO PRUEBA CON APSCHEDULER")
        print(f"🔧 Configuración: {'Multinúcleo' if usar_multinucleo else 'Hilos'}")
        print(f"🔧 Núcleos a usar: {num_nucleos}")
        print("="*50)
        
        # Configurar ejecutores
        if usar_multinucleo:
            executors = {
                'default': ThreadPoolExecutor(10),
                'processpool': ProcessPoolExecutor(num_nucleos)
            }
            executor_intensivo = 'processpool'
        else:
            executors = {
                'default': ThreadPoolExecutor(10)
            }
            executor_intensivo = 'default'
        
        # Crear scheduler
        scheduler = BackgroundScheduler(executors=executors)
        
        # Agregar tareas intensivas con intervalos más cortos
        scheduler.add_job(self.tarea_intensiva_cpu_sostenida, 'interval', seconds=6, 
                         executor=executor_intensivo, id='tarea_cpu')
        scheduler.add_job(self.tarea_intensiva_memoria_sostenida, 'interval', seconds=8, 
                         executor=executor_intensivo, id='tarea_memoria')
        scheduler.add_job(self.tarea_mixta_sostenida, 'interval', seconds=10, 
                         executor=executor_intensivo, id='tarea_mixta')
        
        # Iniciar monitoreo en thread separado
        thread_monitor = threading.Thread(
            target=self.monitorear_en_tiempo_real, 
            args=('apscheduler', duracion)
        )
        thread_monitor.daemon = True
        thread_monitor.start()
        
        # Iniciar scheduler
        scheduler.start()
        
        # Esperar duración
        time.sleep(duracion)
        
        # Detener scheduler
        scheduler.shutdown()
        thread_monitor.join()
        print("✅ Prueba de APScheduler terminada")
    
    def calcular_estadisticas(self, metricas):
        """Calcula estadísticas de las métricas"""
        if not metricas['cpu']:
            return {'cpu': {'promedio': 0, 'maximo': 0}, 'memoria': {'promedio': 0, 'maximo': 0}}
        
        cpu_vals = metricas['cpu']
        mem_vals = metricas['memoria']
        
        return {
            'cpu': {
                'promedio': sum(cpu_vals) / len(cpu_vals),
                'maximo': max(cpu_vals),
                'minimo': min(cpu_vals)
            },
            'memoria': {
                'promedio': sum(mem_vals) / len(mem_vals),
                'maximo': max(mem_vals),
                'minimo': min(mem_vals),
                'incremento': mem_vals[-1] - mem_vals[0] if len(mem_vals) > 1 else 0
            }
        }
    
    def mostrar_comparacion_final(self, num_nucleos_apscheduler: int = 4):
        """Muestra comparación final en consola"""
        print("\n" + "="*70)
        print(f" COMPARACIÓN FINAL: Schedule vs APScheduler ({num_nucleos_apscheduler} núcleos)")
        print("="*70)
        
        stats_schedule = self.calcular_estadisticas(self.metricas_schedule)
        stats_apscheduler = self.calcular_estadisticas(self.metricas_apscheduler)
        
        # Comparación de CPU
        print(f"\n🖥️  USO DE CPU:")
        print(f"   Schedule:     {stats_schedule['cpu']['promedio']:.2f}% (max: {stats_schedule['cpu']['maximo']:.2f}%)")
        print(f"   APScheduler:  {stats_apscheduler['cpu']['promedio']:.2f}% (max: {stats_apscheduler['cpu']['maximo']:.2f}%)")
        
        diferencia_cpu = stats_apscheduler['cpu']['promedio'] - stats_schedule['cpu']['promedio']
        print(f"   Diferencia:   {diferencia_cpu:+.2f}% ({'APScheduler usa más' if diferencia_cpu > 0 else 'Schedule usa más'})")
        
        # Comparación de memoria
        print(f"\n USO DE MEMORIA:")
        print(f"   Schedule:     {stats_schedule['memoria']['promedio']:.2f} MB (incremento: {stats_schedule['memoria']['incremento']:.2f} MB)")
        print(f"   APScheduler:  {stats_apscheduler['memoria']['promedio']:.2f} MB (incremento: {stats_apscheduler['memoria']['incremento']:.2f} MB)")
        
        diferencia_mem = stats_apscheduler['memoria']['promedio'] - stats_schedule['memoria']['promedio']
        print(f"   Diferencia:   {diferencia_mem:+.2f} MB ({'APScheduler usa más' if diferencia_mem > 0 else 'Schedule usa más'})")
        
        # Análisis de rendimiento por núcleos
        print(f"\n ANÁLISIS DE RENDIMIENTO:")
        cpu_total = psutil.cpu_count()
        print(f"   💻 CPU total: {cpu_total} núcleos")
        print(f"   APScheduler usó: {num_nucleos_apscheduler} núcleos")
        
        if stats_schedule['cpu']['maximo'] > 20 or stats_apscheduler['cpu']['maximo'] > 20:
            print("   🔥 TAREAS INTENSIVAS DETECTADAS - Buenas diferencias observadas")
        else:
            print("   ⚠️  Tareas no suficientemente intensivas - Considerar aumentar duración")
        
        # Eficiencia por núcleo
        eficiencia_schedule = stats_schedule['cpu']['promedio'] / 1  # 1 núcleo
        eficiencia_apscheduler = stats_apscheduler['cpu']['promedio'] / num_nucleos_apscheduler
        
        print(f"\n EFICIENCIA POR NÚCLEO:")
        print(f"   Schedule:     {eficiencia_schedule:.2f}% por núcleo")
        print(f"   APScheduler:  {eficiencia_apscheduler:.2f}% por núcleo")
        
        if eficiencia_apscheduler > eficiencia_schedule:
            print("   ✅ APScheduler es más eficiente por núcleo")
        else:
            print("   ⚠️  Schedule es más eficiente por núcleo")
        
        # Recomendación
        print(f"\n💡 RECOMENDACIÓN:")
        if diferencia_cpu < -10:
            print("   ✅ Schedule es más eficiente en CPU para estas tareas")
        elif diferencia_cpu > 10:
            print("   ✅ APScheduler es más eficiente en CPU para estas tareas")
        else:
            print("   ⚖️  Rendimiento similar - Elegir por funcionalidad")
        
        print("="*70)
    
    def mostrar_info_sistema(self):
        """Muestra información del sistema"""
        print("\n" + "="*60)
        print("🖥️  INFORMACIÓN DEL SISTEMA")
        print("="*60)
        
        cpu_count = psutil.cpu_count()
        cpu_count_logical = psutil.cpu_count(logical=True)
        print(f"💻 CPU: {cpu_count} núcleos físicos, {cpu_count_logical} núcleos lógicos")
        
        memoria = psutil.virtual_memory()
        print(f"💾 Memoria RAM: {memoria.total / (1024**3):.1f} GB total")
        print(f"🎯 PID actual: {psutil.Process().pid}")
        print("="*60)
    
    def ejecutar_demo(self):
        """Ejecuta el demo completo"""
        print("🎬 DEMO DE COMPARACIÓN DE RECURSOS (TAREAS INTENSIVAS SOSTENIDAS)")
        print("Schedule vs APScheduler - Resultados en Consola")
        
        # Mostrar información del sistema
        self.mostrar_info_sistema()
        
        # Configuración
        print("\n📋 CONFIGURACIÓN:")
        duracion = int(input("⏱️  Duración de cada prueba (segundos) [45]: ") or "45")
        
        # Configuración de núcleos
        cpu_total = psutil.cpu_count()
        print(f"\n CONFIGURACIÓN DE NÚCLEOS:")
        print(f"   Tu CPU tiene {cpu_total} núcleos disponibles")
        
        usar_multinucleo = input(" ¿Usar múltiples núcleos en APScheduler? (s/n) [s]: ").lower() != 'n'
        
        if usar_multinucleo:
            num_nucleos = int(input(f"🔧 ¿Cuántos núcleos usar? (1-{cpu_total}) [{cpu_total}]: ") or str(cpu_total))
            num_nucleos = max(1, min(num_nucleos, cpu_total))  # Validar rango
            print(f"   ✅ Usando {num_nucleos} núcleos para APScheduler")
        else:
            num_nucleos = 1
            print(f"   ✅ Usando solo hilos (1 núcleo efectivo)")
        
        print(f"\n⚠️  ADVERTENCIA: Este demo ejecutará tareas intensivas SOSTENIDAS que:")
        print(f"   - Consumirán CPU por 3-5 segundos cada vez")
        print(f"   - Usarán varios GB de memoria")
        print(f"   - Harán que tu computadora se sienta lenta")
        print(f"   - Se ejecutarán cada 6-10 segundos")
        
        confirmar = input(f"\n¿Continuar? (s/n) [s]: ").lower() != 'n'
        if not confirmar:
            print("❌ Demo cancelado")
            return
        
        try:
            # Prueba 1: Schedule
            self.probar_schedule(duracion)
            
            # Pausa
            print(f"\n⏸️  Pausa de 5 segundos...")
            time.sleep(5)
            
            # Prueba 2: APScheduler
            self.probar_apscheduler(duracion, num_nucleos, usar_multinucleo)
            
            # Comparación final
            self.mostrar_comparacion_final(num_nucleos)
            
            print("\n🎉 ¡Demo completado! Ahora deberías ver diferencias reales.")
            
        except KeyboardInterrupt:
            print("\n⏹️  Demo interrumpido por el usuario")
        except Exception as e:
            print(f"\n❌ Error durante el demo: {e}")

def main():
    """Función principal"""
    demo = DemoRecursosSimple()
    demo.ejecutar_demo()

if __name__ == "__main__":
    main()