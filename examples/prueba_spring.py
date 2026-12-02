"""Prueba no gráfica del motor Spring (no requiere pygame)."""

import math
from src.grafos.grafo import Grafo
from src.grafos.spring import SpringEades


def main():
    grafo = Grafo(False)
    for i in range(5):
        grafo.agregar_nodo(i)
    for u, v in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2)]:
        grafo.agregar_arista(u, v)

    for exacto in (True, False):
        motor = SpringEades(grafo, exacto=exacto, semilla=42, iteraciones=10)
        assert motor.n == 5
        assert motor.m == 6
        for _ in range(10):
            assert motor.avanzar()
            assert len(motor.posiciones) == motor.n
            assert all(math.isfinite(x) and math.isfinite(y)
                       for x, y in motor.posiciones)
        assert not motor.avanzar()
        print(f"Spring {'exacto' if exacto else 'aproximado'}: OK")

    print("Todas las pruebas Spring terminaron correctamente.")


if __name__ == "__main__":
    main()
