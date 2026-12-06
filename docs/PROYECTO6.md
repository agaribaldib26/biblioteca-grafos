# Proyecto 6 — Fruchterman–Reingold y Barnes–Hut

Visualizaciones dinámicas con Pygame sobre la biblioteca de grafos original.

## Algoritmos implementados

- **Exacto (Fruchterman–Reingold, 1991):** repulsiones entre todos los pares de vértices, atracción entre extremos de cada arista. O(n²+m) por iteración.
- **Acelerado (Barnes–Hut):** usa un quadtree reconstruido en cada iteración y aproxima repulsiones de grupos lejanos por su centro de masa. Complejidad **típica/esperada** O(n log n + m) por iteración, no garantizada para toda distribución de puntos. La fuerza de atracción sigue siendo Fruchterman–Reingold (O(m)). Barnes–Hut no es una ley de fuerzas distinta.

En ambos casos: `f_a(d)=d²/k` y `f_r(d)=k²/d`, temperatura decreciente y desplazamientos limitados.
La opción `--theta` ajusta la tolerancia de agrupación. Menor theta = mayor precisión y mayor costo.

## Instalación

Desde la raíz del repositorio:

```powershell
python -m pip install -r requirements-proyecto6.txt
python -m examples.prueba_fr
```

## Visualización

```powershell
python -m examples.visualizar_fr --modelo malla --n 100 --modo exacto
python -m examples.visualizar_fr --modelo malla --n 100 --modo barnes_hut
python -m examples.visualizar_fr --modelo malla --n 500 --modo barnes_hut --theta 0.7
```

`--modelo`: `malla`, `erdos_renyi`, `gilbert`, `geografico`, `barabasi_albert`, `dorogovtsev_mendes`.
`--n`: 100 o 500.

Controles: **Espacio** pausa; **R** reinicia; **B** alterna exacto/Barnes–Hut conservando el grafo y reiniciando con las mismas posiciones iniciales; **T** muestra el quadtree; **L** etiquetas (100 nodos); **S** guarda PNG; **Esc** sale.

La captura se guarda en `output/proyecto6/capturas/<modelo>_<n>_<modo>.png`.

## Entregables

Para comparar **ambos algoritmos**, se recomiendan **24 capturas y 24 videos** (6 modelos × 2 tamaños × 2 modos), aunque el enunciado puede interpretarse como 12 ejecuciones por cada algoritmo. Los videos se alojan como adjuntos GitHub y se enlazan desde README sin almacenar MP4 en Git.

Para una comparación rigurosa, registrar repulsiones aproximadas, tiempo por iteración y calidad visual con la misma semilla. **No afirmar una aceleración de tiempo sin medirla.**

## Fuentes

- Fruchterman, T. M. J. y Reingold, E. M. (1991), *Graph Drawing by Force-directed Placement*, Software: Practice and Experience.
- Barnes, J. y Hut, P. (1986), *A hierarchical O(N log N) force-calculation algorithm*, Nature.
- Yao Zhonghua y Wu Lingda, *Accelerated Layout for Large-scale Network Based on Quadtree* (documento proporcionado en la consigna).
- https://beltoforion.de/en/barnes-hut-galaxy-simulator/
