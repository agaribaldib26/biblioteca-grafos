# Proyecto 5 — Visualización Spring con Pygame

## Objetivo

Visualizar en tiempo real los grafos de la biblioteca del Proyecto 1 mediante un método de fuerzas de resortes basado en **P. Eades (1984)**. La interfaz utiliza Pygame, concretamente la distribución compatible `pygame-ce` (importada como `pygame`).

## Instalación (Windows, desde la raíz del repositorio)

```powershell
python -m pip install --upgrade pygame-ce
python -c "import pygame; print(pygame.version.ver)"
```

## Pruebas

```powershell
python -m examples.prueba_spring
python -m examples.visualizar_spring --modelo malla --n 100
python -m examples.visualizar_spring --modelo malla --n 500
```

Modelos disponibles en `--modelo`:

- `malla`: 10×10 (100), 20×25 (500)
- `erdos_renyi`: m=4n
- `gilbert`: p=min(0.30, 8/(n-1))
- `geografico`: r=sqrt(12/(pi*(n-1)))
- `barabasi_albert`: d=3
- `dorogovtsev_mendes`

Los grafos se generan con semilla 42 para reproducibilidad. La estructura del grafo es no dirigida y los pesos de arista no intervienen en la disposición (solo cuenta la adyacencia).

## Controles

| Tecla | Función |
|---|---|
| Espacio | Pausar/reanudar |
| R | Reiniciar posiciones para grabar la animación |
| S | Guardar captura PNG en `output/proyecto5/capturas/` |
| L | Mostrar/ocultar etiquetas (solo con 100 nodos) |
| Esc o Q | Cerrar |

Las capturas se llaman `modelo_100.png` y `modelo_500.png`.

## Fundamento matemático y complejidad

El algoritmo Spring de Eades modela la atracción de cada arista mediante una fuerza logarítmica `c1 * log(d/c2)`, mientras que los vértices no adyacentes se repelen. El programa usa la magnitud repulsiva `c3 / sqrt(d)` citada en el trabajo de Kobourov, con parámetros ajustados al tamaño de la pantalla y de los grafos.

El método **exacto** (`--exacto`) calcula todas las repulsiones entre vértices no adyacentes, con costo **O(n²+m) por iteración**.

El método **aproximado** (predeterminado) toma, para cada vértice, hasta `k=32` otros vértices como muestra para estimar la repulsión global, mientras calcula *todas* las atracciones por aristas. Su costo por iteración es `O(n*k + m)` y, como `k` es una constante, **O(n+m)**. Esta aproximación **no es idéntica a Eades exacto**, y su calidad puede depender del muestreo. El uso de una muestra fija permite mantener una animación estable. La inicialización de los generadores y la grabación del video no forman parte de esa cota.

Por adaptación a la escala de pantalla, se usan `c1=2`, `c2=80`, `c3=55/n`, `c4=0.22`, 300 iteraciones y desplazamiento máximo decreciente. Estos no son los cinco parámetros numéricos originales del artículo; son decisiones explícitas de visualización.

## Entregables

12 ejecuciones: 6 generadores × 2 tamaños (100 y 500 nodos).

**Capturas**: 12 archivos PNG dentro de `output/proyecto5/capturas/`.

**Videos**: grabar una ejecución por caso con un capturador de pantalla (por ejemplo OBS o Xbox Game Bar). Subir los videos a un alojamiento adecuado (por ejemplo, YouTube en modo no listado) y colocar sus URL en el README principal del repositorio. No se requiere incorporar 12 archivos MP4 al historial de Git.

### Plantilla de enlaces

| Modelo | Video 100 | Video 500 |
|---|---|---|
| Malla | PENDIENTE | PENDIENTE |
| Erdős–Rényi | PENDIENTE | PENDIENTE |
| Gilbert | PENDIENTE | PENDIENTE |
| Geográfico simple | PENDIENTE | PENDIENTE |
| Barabási–Albert | PENDIENTE | PENDIENTE |
| Dorogovtsev–Mendes | PENDIENTE | PENDIENTE |

## Fuente

Kobourov, S. G. (2012). *Spring Embedders and Force Directed Graph Drawing Algorithms*, sección 2, pp. 3–4. arXiv:1201.3011.
