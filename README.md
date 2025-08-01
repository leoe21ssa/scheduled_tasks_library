
## 📦 Instalación

### Prerrequisitos
- Python 3.7 o superior
- pip (gestor de paquetes de Python)

### Pasos de instalación

1. **Clonar o descargar el proyecto:**
   ```bash
   git clone <url-del-repositorio>
   cd tareas_programadas_lib
   ```

2. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verificar instalación:**
   ```bash
   python -c "import schedule, apscheduler, psutil; print('✅ Todas las dependencias instaladas')"
   ```

## 🔧 Dependencias

| Librería | Versión | Propósito |
|----------|---------|-----------|
| `schedule` | Latest | Librería simple de tareas programadas |
| `APScheduler` | Latest | Librería avanzada de tareas programadas |
| `sqlalchemy` | Latest | ORM para persistencia en base de datos |
| `psutil` | Latest | Monitoreo de recursos del sistema |

## 📖 Guía de Uso por Archivo

### 🔹 A_data_source.py
**Propósito:** Simula una fuente de datos externa (base de datos, API, etc.)

```python
# Lista de números del 1 al 100 (simula registros de base de datos)
numeros = list(range(1, 101))
```

**Características:**
- ✅ Simula 100 registros de datos
- ✅ Reutilizable en todos los demos
- ✅ Fácil de modificar para otros tipos de datos

### �� B_import_logic.py
**Propósito:** Lógica de importación reutilizable que simula un proceso real de ETL

```python
class ImportLogic:
    def __init__(self):
        self.indice_actual = 0
        self.tamaño_lote = 5
        self.lotes_importados = 0
        self.base_staging = {}
```

**Funcionalidades:**
- ✅ **Importación por lotes:** Procesa 5 registros a la vez
- ✅ **Simulación de caídas:** Se "rompe" después del tercer lote
- ✅ **Base de staging:** Almacena datos procesados
- ✅ **Control de progreso:** Rastrea el avance de la importación

**Métodos principales:**
- `importar_lote()`: Procesa un lote de datos
- `get_staging_data()`: Obtiene datos procesados

### �� C_schedule_library.py
**Propósito:** Demuestra el uso básico de la librería `schedule`

```python
import schedule
import time

def importar_lote():
    success, status = import_logic.importar_lote()
    if status == "CRASH":
        sys.exit(1)
    elif status == "COMPLETED":
        return schedule.CancelJob

schedule.every(5).seconds.do(importar_lote)
```

**Características de Schedule:**
- ✅ **Simplicidad:** Sintaxis muy clara y directa
- ✅ **Fácil de usar:** Ideal para proyectos pequeños
- ✅ **Sin configuración:** Funciona inmediatamente

**Limitaciones:**
- ❌ **Sin persistencia:** Se pierde todo al reiniciar
- ❌ **Sin recuperación:** No maneja errores automáticamente
- ❌ **Un solo hilo:** No aprovecha múltiples núcleos

### 🔹 D_apscheduler_library.py
**Propósito:** Demuestra el uso avanzado de `APScheduler`

```python
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.interval import IntervalTrigger

scheduler = BlockingScheduler()
scheduler.add_job(
    func=importar_lote,
    trigger=IntervalTrigger(seconds=5),
    id='importar_lote',
    name='Importar lote de números'
)
```

**Características de APScheduler:**
- ✅ **Configuración avanzada:** Múltiples opciones de programación
- ✅ **Persistencia:** Puede guardar tareas en base de datos
- ✅ **Manejo de errores:** Recuperación automática
- ✅ **Múltiples ejecutores:** Hilos y procesos
- ✅ **Eventos:** Sistema de listeners para monitoreo

### 🔹 E_demo_caida_servidor.py
**Propósito:** Demuestra la diferencia en recuperación ante caídas del servidor

**Funcionalidades principales:**

#### Simulación con Schedule:
```python
def simular_importacion_schedule():
    # Schedule pierde todo el progreso al caer
    if progreso == 10:
        print("💥 ¡CAÍDA DEL SERVIDOR!")
        print("❌ Schedule perdió todo el progreso")
        raise Exception("Servidor caído")
```

#### Simulación con APScheduler:
```python
def simular_importacion_apscheduler():
    # APScheduler guarda el progreso automáticamente
    guardar_estado(progreso, "apscheduler")
    if progreso == 10:
        print("💥 ¡CAÍDA DEL SERVIDOR!")
        print("✅ APScheduler guardó el progreso")
```

**Características del demo:**
- ✅ **Simulación realista:** Caída después de procesar 10 registros
- ✅ **Recuperación automática:** APScheduler puede continuar donde se quedó
- ✅ **Persistencia de estado:** Guarda progreso en archivo JSON
- ✅ **Comparación visual:** Muestra claramente las diferencias

### �� F_demo_diferencias_reales.py
**Propósito:** Demuestra el manejo de errores y robustez de cada librería

**Funcionalidades principales:**

#### Tarea problemática (igual para ambos):
```python
def misma_tarea():
    global contador_global
    contador_global += 1
    
    # Simular error en la tercera ejecución
    if contador_global == 3:
        print("❌ ¡Error simulado en la tarea!")
        raise Exception("Error que rompe la tarea")
```

#### Resultados:
- **Schedule:** Se rompe completamente al tercer error
- **APScheduler:** Continúa funcionando y maneja el error

**Características del demo:**
- ✅ **Comparación justa:** Misma función para ambos schedulers
- ✅ **Manejo de errores:** Demuestra robustez vs fragilidad
- ✅ **Recuperación:** APScheduler puede continuar después de errores
- ✅ **Configuración avanzada:** Muestra opciones de APScheduler

### 🔹 G_ejemplo_base_datos.py
**Propósito:** Demuestra la persistencia automática de APScheduler en base de datos

```python
# APScheduler crea las tablas automáticamente
db_url = "sqlite:///ejemplo_scheduler.db"
scheduler = BlockingScheduler(
    jobstores={
        'default': SQLAlchemyJobStore(url=db_url)
    }
)
```

**Características:**
- ✅ **Creación automática:** Las tablas se crean solas
- ✅ **Persistencia:** Las tareas sobreviven reinicios
- ✅ **Base de datos SQLite:** Fácil de usar y portable
- ✅ **Verificación:** Muestra las tablas creadas

### �� H_monitor_recursos.py
**Propósito:** Monitor avanzado para comparar el consumo de recursos

**Clase principal:**
```python
class MonitorRecursos:
    def __init__(self):
        self.metricas = {}
        self.proceso_actual = psutil.Process()
        self.monitoreando = False
```

**Funcionalidades:**
- ✅ **Monitoreo en tiempo real:** CPU y memoria cada 500ms
- ✅ **Comparación automática:** Estadísticas entre librerías
- ✅ **Guardado de resultados:** Exporta a JSON
- ✅ **Análisis detallado:** Promedios, máximos, mínimos

### 🔹 demo_recursos.py
**Propósito:** Demo interactivo para ver diferencias de recursos en tiempo real

**Características principales:**
- ✅ **Tareas intensivas:** Consumen CPU y memoria real
- ✅ **Configuración de núcleos:** Controla cuántos núcleos usar
- ✅ **Monitoreo en consola:** Resultados en tiempo real
- ✅ **Comparación final:** Estadísticas detalladas

## 🚀 Ejemplos de Uso

### Ejemplo 1: Tarea Simple con Schedule
```bash
python C_schedule_library.py
```
**Resultado:** Importa números cada 5 segundos hasta completar o fallar

### Ejemplo 2: Tarea Avanzada con APScheduler
```bash
python D_apscheduler_library.py
```
**Resultado:** Misma funcionalidad pero con más opciones de configuración

### Ejemplo 3: Demo de Recuperación ante Caídas
```bash
python E_demo_caida_servidor.py
```
**Resultado:** Muestra cómo cada librería maneja las caídas del servidor

### Ejemplo 4: Demo de Recursos en Tiempo Real
```bash
python demo_recursos.py
```
**Resultado:** Comparación interactiva del consumo de CPU y memoria

## 📊 Comparación de Librerías

| Característica | Schedule | APScheduler |
|----------------|----------|-------------|
| **Simplicidad** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Configuración** | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Persistencia** | ❌ | ⭐⭐⭐⭐⭐ |
| **Manejo de errores** | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Múltiples núcleos** | ❌ | ⭐⭐⭐⭐⭐ |
| **Base de datos** | ❌ | ⭐⭐⭐⭐⭐ |
| **Eventos** | ❌ | ⭐⭐⭐⭐⭐ |
| **Flexibilidad** | ⭐⭐ | ⭐⭐⭐⭐⭐ |

## �� Casos de Uso Recomendados

### Usar Schedule cuando:
- ✅ Proyectos pequeños y simples
- ✅ Tareas básicas sin persistencia
- ✅ Equipos con poca experiencia
- ✅ Prototipos rápidos
- ✅ Tareas que no son críticas

### Usar APScheduler cuando:
- ✅ Proyectos de producción
- ✅ Tareas críticas que no pueden perderse
- ✅ Necesitas persistencia en base de datos
- ✅ Manejo robusto de errores
- ✅ Aprovechar múltiples núcleos
- ✅ Monitoreo y eventos avanzados

## 🔍 Monitoreo y Debugging

### Archivos generados automáticamente:
- `ejemplo_scheduler.db`: Base de datos SQLite con tareas persistentes
- `estado_servidor.json`: Estado de progreso para recuperación
- `resultados_recursos.json`: Métricas de consumo de recursos

### Logs y monitoreo:
- Todos los demos incluyen logs detallados
- El monitor de recursos muestra métricas en tiempo real
- Los errores se capturan y muestran claramente

## ��️ Personalización

### Modificar la fuente de datos:
```python
# En A_data_source.py
numeros = list(range(1, 1001))  # Más datos
# O usar datos reales de una API
```

### Cambiar el tamaño de lotes:
```python
# En B_import_logic.py
self.tamaño_lote = 10  # Lotes más grandes
```

### Configurar intervalos:
```python
# En C_schedule_library.py o D_apscheduler_library.py
schedule.every(10).seconds.do(importar_lote)  # Cada 10 segundos
```

## �� Solución de Problemas

### Error: "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### Error: "Permission denied" en base de datos
```bash
# Verificar permisos de escritura en el directorio
chmod 755 .
```

### Demo de recursos no muestra diferencias:
- Aumentar la duración del demo
- Usar tareas más intensivas
- Verificar que el CPU tenga múltiples núcleos

## �� Recursos Adicionales

### Documentación oficial:
- [Schedule Documentation](https://schedule.readthedocs.io/)
- [APScheduler Documentation](https://apscheduler.readthedocs.io/)

### Conceptos relacionados:
- **Cron jobs:** Programación de tareas en sistemas Unix
- **Task queues:** Colas de tareas (Celery, RQ)
- **Event-driven programming:** Programación basada en eventos

## 🤝 Contribuciones

Este proyecto está diseñado para ser educativo. Las contribuciones son bienvenidas:

1. **Reportar bugs:** Crear un issue con detalles del problema
2. **Sugerir mejoras:** Proponer nuevas funcionalidades
3. **Mejorar documentación:** Hacer el código más claro
4. **Agregar ejemplos:** Nuevos casos de uso

## 📄 Licencia

Este proyecto está bajo licencia MIT. Puedes usarlo libremente para aprendizaje y desarrollo.

## 👨‍💻 Autor

Desarrollado como herramienta educativa para entender las diferencias prácticas entre librerías de tareas programadas en Python.

---

**¡Disfruta aprendiendo sobre tareas programadas! ��**