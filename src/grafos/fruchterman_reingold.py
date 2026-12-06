"""Fruchterman-Reingold (1991) exacto y aceleración Barnes-Hut.

Complejidad esperada por iteración:
- exacto: O(n² + m)
- Barnes-Hut: O(n log n + m) en configuraciones espaciales típicas;
  el peor caso puede llegar a O(n² + m).

Las fuerzas son las de Fruchterman-Reingold, no las gravitacionales de
Barnes-Hut. El quadtree aproxima únicamente las repulsiones entre vértices.
"""

from __future__ import annotations

import math
import random


class _Cuadrante:
    __slots__ = ("cx", "cy", "mitad", "masa", "mx", "my", "indice", "hijos", "indices")

    def __init__(self, cx, cy, mitad):
        self.cx, self.cy, self.mitad = cx, cy, mitad
        self.masa = 0
        self.mx = 0.0
        self.my = 0.0
        self.indice = None
        self.hijos = None
        self.indices = None  # solo para hojas demasiado pequeñas / coincidentes

    def contiene(self, x, y):
        return abs(x - self.cx) <= self.mitad and abs(y - self.cy) <= self.mitad

    def _cuadrante(self, x, y):
        return (1 if x >= self.cx else 0) + (2 if y >= self.cy else 0)

    def _crear_hijos(self):
        h = self.mitad / 2
        self.hijos = [
            _Cuadrante(self.cx + (h if j & 1 else -h),
                       self.cy + (h if j & 2 else -h), h)
            for j in range(4)
        ]

    def insertar(self, indice, posiciones):
        x, y = posiciones[indice]
        masa_previa = self.masa
        self.masa += 1
        self.mx = (self.mx * masa_previa + x) / self.masa
        self.my = (self.my * masa_previa + y) / self.masa

        if self.indices is not None:
            self.indices.append(indice)
            return

        if self.hijos is not None:
            j = self._cuadrante(x, y)
            self.hijos[j].insertar(indice, posiciones)
            return

        if self.indice is None:
            self.indice = indice
            return

        anterior = self.indice
        self.indice = None
        if self.mitad < 1e-5:
            self.indices = [anterior, indice]
            return

        self._crear_hijos()
        ax, ay = posiciones[anterior]
        self.hijos[self._cuadrante(ax, ay)].insertar(anterior, posiciones)
        self.hijos[self._cuadrante(x, y)].insertar(indice, posiciones)


def _construir_arbol(posiciones):
    if not posiciones:
        return None
    min_x = min(p[0] for p in posiciones)
    max_x = max(p[0] for p in posiciones)
    min_y = min(p[1] for p in posiciones)
    max_y = max(p[1] for p in posiciones)
    lado = max(max_x - min_x, max_y - min_y, 1.0)
    arbol = _Cuadrante((min_x + max_x) / 2, (min_y + max_y) / 2, lado / 2 + 1)
    for indice in range(len(posiciones)):
        arbol.insertar(indice, posiciones)
    return arbol


class FruchtermanReingold:
    """Calcula posiciones para un objeto Grafo sin modificarlo.

    La elección del modo no altera ni los nodos ni las aristas.
    """

    def __init__(self, grafo, ancho=1280, alto=800, semilla=42,
                 iteraciones=300, modo="barnes_hut", theta=0.7):
        if grafo.dirigido:
            raise ValueError("Esta implementación requiere un grafo no dirigido")
        if not grafo.nodos:
            raise ValueError("El grafo está vacío")
        if modo not in ("exacto", "barnes_hut"):
            raise ValueError("modo debe ser 'exacto' o 'barnes_hut'")
        if theta <= 0:
            raise ValueError("theta debe ser positivo")
        if iteraciones < 1:
            raise ValueError("iteraciones debe ser positivo")
        self.ids = list(grafo.nodos)
        self.n = len(self.ids)
        index = {identificador: i for i, identificador in enumerate(self.ids)}
        self.aristas = [(index[a.origen.id], index[a.destino.id]) for a in grafo.aristas]
        self.m = len(self.aristas)
        self.ancho, self.alto = ancho, alto
        self.semilla = semilla
        self.modo = modo
        self.theta = theta
        self.max_iteraciones = iteraciones
        self.k = math.sqrt((ancho - 100) * (alto - 160) / self.n)
        self.arbol = None
        self.interacciones_repulsivas = 0
        self.reiniciar()

    def reiniciar(self):
        rng = random.Random(self.semilla)
        self.posiciones = [
            [rng.uniform(65, self.ancho - 65), rng.uniform(110, self.alto - 50)]
            for _ in range(self.n)
        ]
        self.iteracion = 0
        self.arbol = None
        self.interacciones_repulsivas = 0

    def cambiar_modo(self, modo):
        if modo not in ("exacto", "barnes_hut"):
            raise ValueError("Modo desconocido")
        self.modo = modo
        self.reiniciar()  # conserva el mismo grafo y las mismas posiciones iniciales

    def _repulsion(self, i, xj, yj, masa, desplazamientos):
        dx = self.posiciones[i][0] - xj
        dy = self.posiciones[i][1] - yj
        d2 = max(dx * dx + dy * dy, 1.0)
        factor = masa * self.k * self.k / d2
        desplazamientos[i][0] += dx * factor
        desplazamientos[i][1] += dy * factor
        self.interacciones_repulsivas += 1

    def _repulsion_arbol(self, i, nodo, desplazamientos):
        if nodo.masa == 0:
            return
        if nodo.indices is not None:
            for j in nodo.indices:
                if j != i:
                    self._repulsion(i, *self.posiciones[j], 1, desplazamientos)
            return
        if nodo.hijos is None:
            if nodo.indice != i:
                self._repulsion(i, *self.posiciones[nodo.indice], 1, desplazamientos)
            return

        x, y = self.posiciones[i]
        d = max(math.hypot(x - nodo.mx, y - nodo.my), 1e-6)
        # Nunca aproximar un cuadrante que contiene el propio vértice.
        if not nodo.contiene(x, y) and (2 * nodo.mitad) / d < self.theta:
            self._repulsion(i, nodo.mx, nodo.my, nodo.masa, desplazamientos)
        else:
            for hijo in nodo.hijos:
                if hijo.masa:
                    self._repulsion_arbol(i, hijo, desplazamientos)

    def avanzar(self):
        """Realiza exactamente una iteración; devuelve False al finalizar."""
        if self.iteracion >= self.max_iteraciones:
            return False

        desplazamientos = [[0.0, 0.0] for _ in range(self.n)]
        self.interacciones_repulsivas = 0

        if self.modo == "exacto":
            for i in range(self.n):
                for j in range(i + 1, self.n):
                    dx = self.posiciones[i][0] - self.posiciones[j][0]
                    dy = self.posiciones[i][1] - self.posiciones[j][1]
                    d2 = max(dx * dx + dy * dy, 1.0)
                    factor = self.k * self.k / d2
                    fx, fy = dx * factor, dy * factor
                    desplazamientos[i][0] += fx
                    desplazamientos[i][1] += fy
                    desplazamientos[j][0] -= fx
                    desplazamientos[j][1] -= fy
                    self.interacciones_repulsivas += 1
            self.arbol = None
        else:
            self.arbol = _construir_arbol(self.posiciones)
            for i in range(self.n):
                self._repulsion_arbol(i, self.arbol, desplazamientos)

        # Misma atracción O(m) en ambos métodos: f_a(d) = d²/k.
        for u, v in self.aristas:
            dx = self.posiciones[u][0] - self.posiciones[v][0]
            dy = self.posiciones[u][1] - self.posiciones[v][1]
            d = max(math.hypot(dx, dy), 1e-6)
            factor = d / self.k  # (d²/k) / d
            fx, fy = dx * factor, dy * factor
            desplazamientos[u][0] -= fx
            desplazamientos[u][1] -= fy
            desplazamientos[v][0] += fx
            desplazamientos[v][1] += fy

        # Enfriamiento lineal; se limita el desplazamiento pero no la fuerza.
        t = max(0.4, 20 * (1 - self.iteracion / self.max_iteraciones))
        for i in range(self.n):
            fx, fy = desplazamientos[i]
            norma = math.hypot(fx, fy)
            if norma:
                paso = min(t, norma) / norma
                x, y = self.posiciones[i]
                self.posiciones[i] = [
                    min(max(35, x + fx * paso), self.ancho - 35),
                    min(max(100, y + fy * paso), self.alto - 35),
                ]

        self.iteracion += 1
        return True
