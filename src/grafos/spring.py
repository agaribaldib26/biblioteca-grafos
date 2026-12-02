"""Disposición Spring de P. Eades (1984) con repulsión exacta u aproximada.

Modo exacto: O(n^2 + m) por iteración.
Modo aproximado: O(n*k + m) por iteración, k fijo => O(n + m).
La aproximación muestrea un número acotado de vértices no adyacentes.
"""

import math
import random


class SpringEades:
    def __init__(
        self,
        grafo,
        ancho=1280,
        alto=800,
        semilla=42,
        muestras=32,
        iteraciones=300,
        exacto=False,
    ):
        if grafo.dirigido:
            raise ValueError("Spring Eades está definido aquí para grafos no dirigidos")
        if not grafo.nodos:
            raise ValueError("No se puede visualizar un grafo vacío")

        self.ids = list(grafo.nodos)
        self.n = len(self.ids)
        indices = {identificador: i for i, identificador in enumerate(self.ids)}
        self.aristas = [
            (indices[a.origen.id], indices[a.destino.id])
            for a in grafo.aristas
        ]
        self.m = len(self.aristas)

        self.vecinos = [set() for _ in range(self.n)]
        for u, v in self.aristas:
            self.vecinos[u].add(v)
            self.vecinos[v].add(u)

        self.ancho = ancho
        self.alto = alto
        self.exacto = exacto
        self.muestras_por_nodo = min(max(1, muestras), max(1, self.n - 1))
        self.max_iteraciones = iteraciones
        self._rng = random.Random(semilla)

        # Unidades gráficas en píxeles: adaptaciones para visualizar 100/500 nodos.
        self.c1 = 2.0          # fuerza atractiva logarítmica
        self.c2 = 80.0         # longitud natural del resorte
        # Normalización para grafos grandes: la magnitud total no crece con n.
        self.c3 = 55.0 / self.n  # repulsión c3/sqrt(d)
        self.c4 = 0.22         # paso de desplazamiento

        # Muestreos precomputados: máximo k por vértice, O(n*k).
        self.muestras = []
        if not self.exacto:
            for i in range(self.n):
                k = min(self.muestras_por_nodo, self.n - 1)
                elegidos = self._rng.sample(range(self.n - 1), k)
                elegidos = [j if j < i else j + 1 for j in elegidos]
                elegidos = [j for j in elegidos if j not in self.vecinos[i]]
                self.muestras.append(elegidos)

        self.reiniciar()

    def reiniciar(self):
        """Reinicia solo las posiciones y el reloj, no modifica las aristas."""
        self.posiciones = [
            [
                self._rng.uniform(110, self.ancho - 110),
                self._rng.uniform(135, self.alto - 90),
            ]
            for _ in range(self.n)
        ]
        self.iteracion = 0

    def avanzar(self):
        """Realiza una iteración simultánea de Eades y devuelve si hubo avance."""
        if self.iteracion >= self.max_iteraciones:
            return False

        fuerzas = [[0.0, 0.0] for _ in range(self.n)]

        # Atracción por cada arista: O(m).
        for u, v in self.aristas:
            dx = self.posiciones[v][0] - self.posiciones[u][0]
            dy = self.posiciones[v][1] - self.posiciones[u][1]
            d = max(math.hypot(dx, dy), 1e-6)
            magnitud = self.c1 * math.log(d / self.c2)
            fx = magnitud * dx / d
            fy = magnitud * dy / d
            fuerzas[u][0] += fx
            fuerzas[u][1] += fy
            fuerzas[v][0] -= fx
            fuerzas[v][1] -= fy

        # Repulsión de vértices no adyacentes.
        # Exacto: O(n²). Aproximado: O(n*k) con k fijo.
        for i in range(self.n):
            if self.exacto:
                candidatos = range(self.n)
                factor = 1.0
            else:
                candidatos = self.muestras[i]
                # Estima el efecto de todos los no vecinos con la muestra.
                no_vecinos = self.n - 1 - len(self.vecinos[i])
                factor = no_vecinos / len(candidatos) if candidatos else 0.0

            xi, yi = self.posiciones[i]
            for j in candidatos:
                if j == i or j in self.vecinos[i]:
                    continue
                dx = xi - self.posiciones[j][0]
                dy = yi - self.posiciones[j][1]
                d = max(math.hypot(dx, dy), 1.0)
                magnitud = factor * self.c3 / math.sqrt(d)
                fuerzas[i][0] += magnitud * dx / d
                fuerzas[i][1] += magnitud * dy / d

        # Posiciones simultáneas; desplazamiento acotado para estabilidad.
        temperatura = 1.2 + 7.8 * (1 - self.iteracion / self.max_iteraciones)
        siguientes = []
        for (x, y), (fx, fy) in zip(self.posiciones, fuerzas):
            dx = self.c4 * fx
            dy = self.c4 * fy
            norma = math.hypot(dx, dy)
            if norma > temperatura:
                dx *= temperatura / norma
                dy *= temperatura / norma
            siguientes.append([
                min(max(45, x + dx), self.ancho - 45),
                min(max(100, y + dy), self.alto - 45),
            ])

        self.posiciones = siguientes
        self.iteracion += 1
        return True
