# Algoritmos de Planificación
**Estudiante:** Daniel Bolivar  
**Código:** 2178545-2724  
**Universidad del Valle**

---
** La documentacion de este archivo README se genero con IA **
## Descripción

Implementación de un planificador **Multilevel Queue (MLQ)** con tres configuraciones distintas, cada una compuesta por tres colas con diferentes algoritmos de planificación:

| Implementación | Cola 1 | Cola 2 | Cola 3 |
|:-:|:-:|:-:|:-:|
| **1** | Round Robin (q=1) | Round Robin (q=3) | SJF |
| **2** | Round Robin (q=3) | Round Robin (q=5) | Priority |
| **3** | Round Robin (q=2) | Round Robin (q=3) | STCF |

### Algoritmos implementados

- **Round Robin (RR):** Planificación circular con quantum configurable.
- **SJF (Shortest Job First):** No expropiativo, ejecuta primero el proceso con menor burst time.
- **STCF (Shortest Time to Completion First):** Versión expropiativa de SJF.
- **Priority:** Planificación por prioridad (valor mayor = mayor prioridad).

---

## Estructura del proyecto

```
parcial-1/
├── main.py                    # Punto de entrada del programa
├── process.py                 # Clase Process (BT, AT, Queue, Priority, etc.)
├── schedulers/
│   ├── Scheduler.py           # Clase base abstracta
│   ├── MLQ_Scheduler.py       # Planificador Multilevel Queue
│   ├── RR.py                  # Round Robin
│   ├── SJF.py                 # Shortest Job First
│   ├── STCF.py                # Shortest Time to Completion First
│   └── Priority.py            # Priority Scheduling
├── utils/
│   └── read_and_write_files.py  # Lectura de archivos de entrada y escritura de resultados
├── test/                      # Archivos de prueba (entrada)
└── outputs/                   # Resultados generados (salida)
```

---

## Archivos de prueba

Los archivos de prueba se encuentran en la carpeta **`test/`**.

Estos archivos también están disponibles en el siguiente enlace de Google Drive:  
🔗 [Archivos de prueba (Google Drive)](https://drive.google.com/drive/folders/1-26Y7gvqbwSzjsPBJ24vfsvA5B09FMY_?usp=sharing)

### Formato de los archivos de entrada

Cada línea representa un proceso con el siguiente formato separado por `;`:

```
etiqueta; burst time (BT); arrival time (AT); Queue (Q); Priority (5 > 1)
```

**Ejemplo** (`mlq001.txt`):

```
A; 6; 0; 1; 5
B; 9; 0; 1; 4
C; 10; 0; 2; 3
D; 15; 0; 2; 3
E; 8; 0; 3; 2
```

### Formato de los archivos de salida

Los resultados se escriben en `outputs/` con el formato:

```
etiqueta; BT; AT; Q; Pr; WT; CT; RT; TAT
```

Donde:
- **WT** = Waiting Time
- **CT** = Completion Time
- **RT** = Response Time
- **TAT** = Turnaround Time

---

## Requisitos

- **Python 3.10+**

No se requieren dependencias externas.

---

## Ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/debb94/sistemas-operativos-algoritmos-planificacion.git
cd sistemas-operativos-algoritmos-planificacion
```

### 2. Ejecutar el programa

```bash
python3 main.py
```

### 3. Cambiar archivo de prueba o implementación

Dentro de `main.py` se puede modificar:

- **Archivo de entrada:** cambiar `"mlq001.txt"` por cualquier archivo de la carpeta `test/`.
- **Implementación del MLQ:** cambiar el valor de `implementation` (1, 2 o 3).

```python
# Archivo de entrada
processes = read_file_process(os.path.join(DIR, "test"), "mlq001.txt")

# Implementación (1, 2 o 3)
implementation = 2
scheduler = MLQ_Scheduler(implementation)
```

### 4. Ver resultados

Los resultados se generan en la carpeta `outputs/` con el mismo nombre del archivo de entrada.
