# Biblioteca de Grafos

Biblioteca orientada a objetos desarrollada en **Python 3** para representar grafos dirigidos y no dirigidos, generar grafos mediante distintos modelos, realizar recorridos, calcular caminos mínimos y árboles de expansión mínima, y visualizar grafos con Pygame mediante Spring, Fruchterman–Reingold y Barnes–Hut. Incluye exportación al formato **GraphViz (`.gv`)** y visualizaciones de los resultados.

Proyecto desarrollado como parte de la asignatura **Diseño y Análisis de Algoritmos**.

## Funcionalidades

### Clases principales

- **`Nodo`** (`src/grafos/nodo.py`): representa un vértice, con identificador y coordenadas opcionales `x`, `y`.
- **`Arista`** (`src/grafos/arista.py`): representa una conexión entre dos nodos y admite un peso; de forma predeterminada, `peso=1.0`.
- **`Grafo`** (`src/grafos/grafo.py`): administra nodos y aristas, admite grafos dirigidos o no dirigidos y permite ejecutar algoritmos y exportar archivos `.gv`.

### Modelos de generación — Proyecto 1

Los generadores se implementan en `src/grafos/generadores.py`:

| Modelo | Función | Descripción |
|---|---|---|
| Malla | `grafoMalla(m, n, dirigido=False)` | Conecta los nodos de una cuadrícula de `m` columnas y `n` filas. |
| Erdős–Rényi | `grafoErdosRenyi(n, m, dirigido=False)` | Selecciona `m` aristas distintas entre `n` nodos. |
| Gilbert | `grafoGilbert(n, p, dirigido=False)` | Crea cada arista posible con probabilidad `p`. |
| Geográfico simple | `grafoGeografico(n, r, dirigido=False)` | Une nodos cuya distancia euclidiana es menor o igual que `r`. |
| Barabási–Albert | `grafoBarabasiAlbert(n, d, dirigido=False)` | Agrega nodos con conexión preferencial según el grado. |
| Dorogovtsev–Mendes | `grafoDorogovtsevMendes(n, dirigido=False)` | Parte de un triángulo y agrega nodos conectados a los extremos de una arista elegida al azar. |

**Entregables del Proyecto 1:** 18 grafos `.gv` (50, 200 y 500 nodos por modelo) y 18 imágenes PNG.

### Recorridos — Proyecto 2

La clase `Grafo` implementa los métodos:

- **`BFS(s)`**: recorrido en anchura; devuelve el árbol de búsqueda desde la fuente `s`.
- **`DFS_R(s)`**: recorrido en profundidad recursivo; devuelve el árbol correspondiente.
- **`DFS_I(s)`**: recorrido en profundidad iterativo mediante una pila; devuelve el árbol correspondiente.

Los árboles contienen los nodos alcanzables desde `s`, por lo que pueden incluir menos nodos que el grafo original si este es desconectado.

**Entregables del Proyecto 2:** 18 grafos originales (30, 100 y 500 nodos por modelo), 54 árboles calculados y 72 imágenes PNG.

### Caminos mínimos — Proyecto 3

- **`Dijkstra(s)`**: calcula un árbol de caminos más cortos desde `s` en un grafo con **pesos no negativos**.
- Las aristas de la biblioteca tienen un atributo `peso`; los ejemplos de la entrega asignan pesos aleatorios entre **1 y 100**, redondeados a dos decimales.
- En el grafo calculado, cada nodo muestra la distancia mínima desde la fuente en su identificador, por ejemplo: `nodo_2 (22.45)`.
- El método `guardar_gv(nombre_archivo, mostrar_pesos=True)` permite mostrar los pesos de las aristas en el archivo GraphViz.

**Entregables del Proyecto 3:** 10 grafos originales (30 y 500 nodos para cada uno de los cinco generadores aleatorios), 10 árboles de Dijkstra y 20 imágenes PNG.

### Árboles de expansión mínima — Proyecto 4

La clase `Grafo` implementa tres algoritmos para calcular un árbol de expansión mínima (MST) en grafos no dirigidos y conexos:

- **`KruskalD()`**: Kruskal directo, incorporando aristas de menor a mayor peso sin formar ciclos.
- **`KruskalI()`**: Kruskal inverso (*Reverse-Delete*), eliminando aristas de mayor a menor peso cuando se preserva la conectividad.
- **`Prim()`**: extensión progresiva del árbol mediante una cola de prioridad.

Las pruebas comparan los tres algoritmos y verifican la conectividad, las `n-1` aristas del árbol y la igualdad de pesos finales.

**Entregables del Proyecto 4:** 12 grafos originales (seis modelos, con 30 y 500 nodos), 36 MST calculados, 48 imágenes PNG, capturas de los pesos y archivos `resultados_mst.csv` y `pesos_mst.txt` en `output/proyecto4/`.

### Spring Layout con Pygame — Proyecto 5

Visualización interactiva de los seis modelos de generación mediante una disposición de fuerzas basada en el algoritmo Spring de P. Eades (1984).

- **Motor de fuerzas:** `src/grafos/spring.py`.
- **Visualización:** `examples/visualizar_spring.py`, con Pygame.
- **Prueba:** `examples/prueba_spring.py`.
- **Modo exacto:** fuerzas repulsivas entre todos los pares de vértices, con costo de `O(n² + m)` por iteración.
- **Modo aproximado (predeterminado):** número fijo de muestras repulsivas por vértice, con costo de `O(n + m)` por iteración. Esta aceleración es una **aproximación**, no el cálculo exacto de todas las repulsiones de Eades.

Se incluyen ejecuciones de **100 y 500 nodos por modelo**. Las grabaciones se alojan como archivos adjuntos de GitHub, sin agregar archivos `.mp4` al historial del repositorio.

#### Videos de ejecución

##### Malla

**100 nodos**

https://github.com/user-attachments/assets/b9fde76c-d0cb-4ef3-baa5-cbbeb602a93d

**500 nodos**

https://github.com/user-attachments/assets/9b606f01-9a69-4784-82cd-8ed17fe4311e

##### Erdős–Rényi

**100 nodos**

https://github.com/user-attachments/assets/a6684300-fa0f-46c7-a82a-38c131c49d7e

**500 nodos**

https://github.com/user-attachments/assets/82748bdc-9859-4968-8957-90a9b8f16041

##### Gilbert

**100 nodos**

https://github.com/user-attachments/assets/408ba169-17fc-40b3-806d-6a8d5b0cbb24

**500 nodos**

https://github.com/user-attachments/assets/d7cb5782-11a0-4328-9cca-ed5394c787f6

##### Geográfico simple

**100 nodos**

https://github.com/user-attachments/assets/2180f295-04e1-4068-8e42-75db2eb04280

**500 nodos**

https://github.com/user-attachments/assets/31286f7f-4ed3-46a0-b50e-e6ca32bf3e10

##### Barabási–Albert

**100 nodos**

https://github.com/user-attachments/assets/0646b70c-6af6-453f-aaea-0396aa6f2aeb

**500 nodos**

https://github.com/user-attachments/assets/c423c819-0d78-479f-87a8-879459982325

##### Dorogovtsev–Mendes

**100 nodos**

https://github.com/user-attachments/assets/564e17ba-6827-4590-ac38-5b812da712b4

**500 nodos**

https://github.com/user-attachments/assets/4e3a30c2-37a6-4c6a-9abd-40aafe91d3c7

> Nota: los enlaces de GitHub se colocan solos en su propia línea para facilitar su visualización como reproductores en la página del repositorio.

### Force-directed con Pygame — Proyecto 6

Visualización interactiva de grafos mediante dos variantes del algoritmo **Fruchterman–Reingold (1991)**:

- **Fruchterman–Reingold exacto:** calcula las fuerzas repulsivas entre todos los pares de vértices, con complejidad `O(n² + m)` por iteración.
- **Fruchterman–Reingold con Barnes–Hut:** utiliza un **quadtree** para aproximar las repulsiones de regiones lejanas. Su costo típico es `O(n log n + m)` por iteración, aunque depende de la distribución espacial.
- **Motor de fuerzas:** `src/grafos/fruchterman_reingold.py`.
- **Visualización interactiva:** `examples/visualizar_fr.py`, desarrollada con Pygame.
- **Pruebas:** `examples/prueba_fr.py`.

**Entregables del Proyecto 6:** visualizaciones de los seis modelos de generación con **100 y 500 nodos**, capturas de pantalla para los dos algoritmos y enlaces a los videos de ejecución. Las capturas se encuentran en `output/proyecto6/capturas/` y las instrucciones adicionales en `docs/PROYECTO6.md`.

#### Videos de ejecución

Los siguientes enlaces corresponden a los videos proporcionados para cada modelo y tamaño:

##### Malla

**100 nodos**

https://github.com/user-attachments/assets/315b9161-8115-40d2-9641-6acb1f9b67b1

**500 nodos**

https://github.com/user-attachments/assets/48f5c673-9494-4f6c-99a3-6e8f83adf7b7

##### Erdős–Rényi

**100 nodos**

https://github.com/user-attachments/assets/e3cc6539-5d8e-432c-a6f4-e6ab69c47d94

**500 nodos**

https://github.com/user-attachments/assets/e24996cc-c308-4af4-b09f-9c2cb2eb5b8b

##### Gilbert

**100 nodos**

https://github.com/user-attachments/assets/6df39838-7740-451d-8fc9-a438dded2632

**500 nodos**

https://github.com/user-attachments/assets/d79f02e3-efb9-469a-a196-3a76bcebab7d

##### Geográfico

**100 nodos**

https://github.com/user-attachments/assets/05de1c4d-a751-4c7f-acdf-c4a3c32c5dbb

**500 nodos**

https://github.com/user-attachments/assets/89eb4fef-f509-46a2-8da4-47a22adc05bc

##### Barabási–Albert

**100 nodos**

https://github.com/user-attachments/assets/1a8e51a3-7739-44cd-b3f8-d9acf861b5ff

**500 nodos**

https://github.com/user-attachments/assets/becf2908-3b51-4749-b8ff-d8c105746f0c

##### Dorogovtsev–Mendes

**100 nodos**

https://github.com/user-attachments/assets/b1d8d71f-2b93-4f06-bc3a-e43ceae478d3

**500 nodos**

https://github.com/user-attachments/assets/3fb1b087-a75f-4e68-a19d-fcc1440a12c3

> Los videos están alojados como archivos adjuntos de GitHub; no se incluyen archivos `.mp4` en el repositorio.

## Estructura del repositorio

```text
biblioteca-grafos/
├── src/
│   └── grafos/
│       ├── nodo.py
│       ├── arista.py
│       ├── grafo.py
│       ├── generadores.py
│       ├── spring.py
│       └── fruchterman_reingold.py
├── examples/
│   ├── generar_entrega.py
│   ├── generar_entrega_proyecto2.py
│   ├── generar_entrega_proyecto3.py
│   ├── prueba_recorridos.py
│   ├── prueba_dijkstra.py
│   ├── generar_entrega_proyecto4.py
│   ├── probar_mst_modelos.py
│   ├── prueba_mst.py
│   ├── visualizar_spring.py
│   ├── prueba_spring.py
│   ├── visualizar_fr.py
│   ├── prueba_fr.py
│   └── ... otros ejemplos de prueba
├── output/
│   ├── gv/                  # Proyecto 1
│   ├── imagenes/            # Proyecto 1
│   ├── proyecto2/
│   │   ├── gv/
│   │   └── imagenes/
│   ├── proyecto3/
│   │   ├── gv/
│   │   └── imagenes/
│   ├── proyecto4/
│   │   ├── gv/
│   │   ├── imagenes/
│   │   ├── capturas/
│   │   ├── pesos_mst.txt
│   │   └── resultados_mst.csv
│   ├── proyecto5/
│   │   └── capturas/
│   └── proyecto6/
│       └── capturas/
├── docs/
│   ├── PROYECTO5.md
│   └── PROYECTO6.md
├── requirements-proyecto5.txt
├── requirements-proyecto6.txt
├── README.md
└── .gitignore
```

## Requisitos y ejecución

- Python 3.
- Para visualizar o renderizar archivos `.gv`: **Graphviz** y/o **Gephi** (herramientas externas; no son necesarias para ejecutar los algoritmos de la biblioteca).
- Los generadores y algoritmos de la biblioteca usan módulos de la biblioteca estándar de Python.
- Para los Proyectos 5 y 6 se utiliza **Pygame** (mediante `pygame-ce`, importado como `pygame`). Instala sus dependencias con:

```powershell
python -m pip install -r requirements-proyecto5.txt
python -m pip install -r requirements-proyecto6.txt
```

Desde la **raíz del repositorio**, ejecutar en PowerShell:

```powershell
# Generación del Proyecto 1
python -m examples.generar_entrega

# Generación del Proyecto 2
python -m examples.generar_entrega_proyecto2

# Generación del Proyecto 3
python -m examples.generar_entrega_proyecto3

# Generación y verificación del Proyecto 4
python -m examples.generar_entrega_proyecto4

# Visualización del Proyecto 5 (ejemplo: 100 nodos)
python -m examples.visualizar_spring --modelo malla --n 100

# Visualización del Proyecto 5 (ejemplo: 500 nodos)
python -m examples.visualizar_spring --modelo malla --n 500

# Visualización del Proyecto 6: Fruchterman–Reingold exacto
python -m examples.visualizar_fr --modelo malla --n 100 --modo exacto

# Visualización del Proyecto 6: Barnes–Hut
python -m examples.visualizar_fr --modelo malla --n 100 --modo barnes_hut
```

Los comandos de los Proyectos 1 a 4 generan los archivos `.gv` correspondientes. Las imágenes PNG incluidas en el repositorio fueron preparadas a partir de esos grafos utilizando herramientas de visualización.

### Pruebas de ejemplo

```powershell
python -m examples.prueba_recorridos
python -m examples.prueba_dijkstra
python -m examples.prueba_mst
python -m examples.probar_mst_modelos
python -m examples.prueba_spring
python -m examples.prueba_fr
```

### Ejemplo de uso

```python
from src.grafos.generadores import grafoErdosRenyi

# Crear un grafo no dirigido y recorrerlo desde el nodo 0
grafo = grafoErdosRenyi(30, 120)
arbol_bfs = grafo.BFS(0)
arbol_bfs.guardar_gv("output/ejemplo_bfs.gv")
```

Para ejecutar Dijkstra sobre un grafo generado, primero deben asignarse **pesos no negativos** a sus aristas. En el script `examples/generar_entrega_proyecto3.py` se realiza esa asignación y se guardan tanto los grafos ponderados originales como los árboles de caminos mínimos.

### Controles del visualizador Spring

| Tecla | Acción |
|---|---|
| `Espacio` | Pausar o reanudar la animación |
| `R` | Reiniciar la disposición |
| `S` | Guardar captura en `output/proyecto5/capturas/` |
| `L` | Mostrar u ocultar etiquetas en grafos de 100 nodos |
| `Esc` | Cerrar la ventana |

Por defecto, el proyecto utiliza el modo aproximado. Para ejecutar el cálculo exacto de las repulsiones se puede agregar `--exacto` al comando de visualización, aunque su costo es mayor.

Para los controles y parámetros de los visualizadores del Proyecto 6, consulta `docs/PROYECTO6.md`.

## Notas de reproducibilidad

Los scripts de generación utilizan la semilla aleatoria `42`, de modo que los resultados son reproducibles al ejecutarlos con la misma implementación y configuración. Los pesos del Proyecto 3 se guardan en los archivos `.gv`, y las distancias acumuladas se muestran en las etiquetas de los nodos de los árboles calculados. En el Proyecto 4 se conservan los pesos del MST en archivos de resumen. En el Proyecto 5 se puede fijar la semilla mediante `--semilla` para repetir la disposición inicial y el grafo generado. En el Proyecto 6 se documentan ambas variantes de Fruchterman–Reingold y sus evidencias de ejecución.

## Repositorio

[GitHub — biblioteca-grafos](https://github.com/agaribaldib26/biblioteca-grafos)
