"""Pruebas sin Pygame: python -m examples.prueba_fr"""
import math
import random
from src.grafos.grafo import Grafo
from src.grafos.generadores import grafoMalla, grafoErdosRenyi
from src.grafos.fruchterman_reingold import FruchtermanReingold


def verificar(simulador, pasos=10):
    inicial = [p[:] for p in simulador.posiciones]
    for _ in range(pasos):
        assert simulador.avanzar()
    assert simulador.iteracion == pasos
    assert all(math.isfinite(x) and math.isfinite(y)
               for x, y in simulador.posiciones)
    assert simulador.posiciones != inicial
    return simulador.interacciones_repulsivas


def main():
    # Comprobar ambos algoritmos sobre los mismos nodos y posiciones iniciales.
    for n, grafo in ((100, grafoMalla(10, 10)), (500, grafoMalla(20, 25))):
        exacto = FruchtermanReingold(grafo, modo="exacto", semilla=42)
        bh = FruchtermanReingold(grafo, modo="barnes_hut", semilla=42)
        assert exacto.posiciones == bh.posiciones
        c_exact = verificar(exacto, 3)
        c_bh = verificar(bh, 3)
        assert c_exact == n * (n - 1) // 2
        assert c_bh < c_exact * 2  # BH cuenta interacciones dirigidas; debe ahorrar.
        print(f"Malla {n}: exacto {c_exact} pares, Barnes-Hut {c_bh} aproximaciones | OK")

    random.seed(42)
    grafo = grafoErdosRenyi(100, 400)
    bh = FruchtermanReingold(grafo, modo="barnes_hut", semilla=42)
    verificar(bh)
    bh.cambiar_modo("exacto")
    assert bh.iteracion == 0
    verificar(bh)
    print("Erdos-Renyi 100: cambio de modo y fuerzas finitas | OK")

    # Resistencia a vértices superpuestos y vértices aislados.
    grafo = Grafo()
    for i in range(4):
        grafo.agregar_nodo(i)
    for modo in ("exacto", "barnes_hut"):
        s = FruchtermanReingold(grafo, modo=modo)
        s.posiciones[1] = s.posiciones[0][:]
        s.avanzar()
        assert all(math.isfinite(z) for p in s.posiciones for z in p)
    print("Nodos aislados y posiciones coincidentes | OK")
    print("Todas las pruebas del Proyecto 6 terminaron correctamente.")


if __name__ == "__main__":
    main()
