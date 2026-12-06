"""Pygame: python -m examples.visualizar_fr --modelo malla --n 100 --modo barnes_hut"""
import argparse
import math
import random
from pathlib import Path

import pygame

from src.grafos.fruchterman_reingold import FruchtermanReingold
from src.grafos.generadores import (
    grafoMalla, grafoErdosRenyi, grafoGilbert, grafoGeografico,
    grafoBarabasiAlbert, grafoDorogovtsevMendes,
)

MODELOS = ("malla", "erdos_renyi", "gilbert", "geografico", "barabasi_albert", "dorogovtsev_mendes")
ANCHO, ALTO = 1280, 800
FONDO, LINEA, NODO, BLANCO = (13, 21, 37), (60, 88, 120), (95, 210, 247), (232, 242, 252)


def generar_grafo(modelo, n):
    if modelo == "malla":
        return grafoMalla(10, 10) if n == 100 else grafoMalla(20, 25)
    if modelo == "erdos_renyi":
        return grafoErdosRenyi(n, 4 * n)
    if modelo == "gilbert":
        return grafoGilbert(n, min(0.30, 8 / (n - 1)))
    if modelo == "geografico":
        return grafoGeografico(n, math.sqrt(12 / (math.pi * (n - 1))))
    if modelo == "barabasi_albert":
        return grafoBarabasiAlbert(n, 3)
    if modelo == "dorogovtsev_mendes":
        return grafoDorogovtsevMendes(n)
    raise ValueError(modelo)


def ejecutar(modelo, n, modo, theta, semilla):
    random.seed(semilla)
    grafo = generar_grafo(modelo, n)
    simulador = FruchtermanReingold(grafo, semilla=semilla, modo=modo,
                                   theta=theta, iteraciones=300)
    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption(f"Proyecto 6 | Fruchterman-Reingold | {modelo} | {n}")
    reloj = pygame.time.Clock()
    fuente = pygame.font.SysFont("consolas", 20)
    fuente_chica = pygame.font.SysFont("consolas", 16)
    ruta = Path("output/proyecto6/capturas")
    ruta.mkdir(parents=True, exist_ok=True)
    pausado = False
    etiquetas = False
    cuadricula = False
    activo = True
    
    while activo:
        guardar = False
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                activo = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key in (pygame.K_ESCAPE, pygame.K_q):
                    activo = False
                elif evento.key == pygame.K_SPACE:
                    pausado = not pausado
                elif evento.key == pygame.K_r:
                    simulador.reiniciar()
                    pausado = False
                elif evento.key == pygame.K_b:
                    simulador.cambiar_modo("exacto" if simulador.modo == "barnes_hut" else "barnes_hut")
                    pausado = False
                elif evento.key == pygame.K_l:
                    etiquetas = not etiquetas
                elif evento.key == pygame.K_t:
                    cuadricula = not cuadricula
                elif evento.key == pygame.K_s:
                    guardar = True

        if not pausado:
            simulador.avanzar()

        pantalla.fill(FONDO)
        if cuadricula and simulador.arbol is not None:
            pila = [simulador.arbol]
            while pila:
                nodo = pila.pop()
                if nodo.masa == 0:
                    continue
                rect = pygame.Rect(int(nodo.cx - nodo.mitad), int(nodo.cy - nodo.mitad),
                                   max(1, int(2 * nodo.mitad)), max(1, int(2 * nodo.mitad)))
                pygame.draw.rect(pantalla, (50, 71, 95), rect, 1)
                if nodo.hijos:
                    pila.extend(nodo.hijos)

        for u, v in simulador.aristas:
            a, b = simulador.posiciones[u], simulador.posiciones[v]
            pygame.draw.line(pantalla, LINEA, (int(a[0]), int(a[1])),
                             (int(b[0]), int(b[1])), 1)
        radio = 4 if n == 100 else 2
        for i, (x, y) in enumerate(simulador.posiciones):
            pygame.draw.circle(pantalla, NODO, (int(x), int(y)), radio)
            if etiquetas and n == 100:
                etiqueta = fuente_chica.render(str(simulador.ids[i]), True, BLANCO)
                pantalla.blit(etiqueta, (int(x) + 5, int(y) + 4))

        pygame.draw.rect(pantalla, (22, 35, 57), (0, 0, ANCHO, 89))
        modo_texto = "BARNES-HUT" if simulador.modo == "barnes_hut" else "EXACTO"
        encabezado = f"PROYECTO 6 | FR {modo_texto} | {modelo} | {n} nodos, {simulador.m} aristas"
        pantalla.blit(fuente.render(encabezado, True, BLANCO), (18, 12))
        info = (f"Iteracion: {simulador.iteracion}/{simulador.max_iteraciones} | "
                f"Repulsiones evaluadas: {simulador.interacciones_repulsivas} | theta: {simulador.theta:.2f}")
        pantalla.blit(fuente_chica.render(info, True, (168, 194, 216)), (18, 50))
        ayuda = "ESPACIO pausa | R reiniciar | B alternar modo | T quadtree | L etiquetas | S captura | ESC salir"
        pantalla.blit(fuente_chica.render(ayuda, True, (168, 194, 216)), (18, ALTO - 27))
        pygame.display.flip()

        if guardar:
            nombre = f"{modelo}_{n}_{simulador.modo}.png"
            destino = ruta / nombre
            pygame.image.save(pantalla, str(destino))
            print(f"Captura guardada: {destino}")
        reloj.tick(60)
    pygame.quit()


def main():
    parser = argparse.ArgumentParser(description="Proyecto 6: Fruchterman-Reingold con Pygame")
    parser.add_argument("--modelo", choices=MODELOS, default="malla")
    parser.add_argument("--n", type=int, choices=(100, 500), default=100)
    parser.add_argument("--modo", choices=("exacto", "barnes_hut"), default="barnes_hut")
    parser.add_argument("--theta", type=float, default=0.7)
    parser.add_argument("--semilla", type=int, default=42)
    args = parser.parse_args()
    ejecutar(args.modelo, args.n, args.modo, args.theta, args.semilla)


if __name__ == "__main__":
    main()
