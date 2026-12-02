"""Visualización interactiva con pygame de Spring Eades (exacto o aproximado).

Ejemplo: python -m examples.visualizar_spring --modelo malla --n 100
"""

import argparse
import math
import random
from pathlib import Path

import pygame

from src.grafos.generadores import (
    grafoMalla,
    grafoErdosRenyi,
    grafoGilbert,
    grafoGeografico,
    grafoBarabasiAlbert,
    grafoDorogovtsevMendes,
)
from src.grafos.spring import SpringEades


MODELOS = (
    "malla",
    "erdos_renyi",
    "gilbert",
    "geografico",
    "barabasi_albert",
    "dorogovtsev_mendes",
)
ANCHO, ALTO = 1280, 800
FONDO = (14, 23, 39)
ARISTAS = (56, 82, 111)
NODOS = (105, 215, 247)
TEXTO = (230, 239, 248)
SECUNDARIO = (157, 178, 199)


def generar_grafo(modelo, n):
    if modelo == "malla":
        return grafoMalla(10, 10) if n == 100 else grafoMalla(20, 25)
    if modelo == "erdos_renyi":
        return grafoErdosRenyi(n, 4 * n)
    if modelo == "gilbert":
        return grafoGilbert(n, min(0.30, 8 / (n - 1)))
    if modelo == "geografico":
        r = math.sqrt(12 / (math.pi * (n - 1)))
        return grafoGeografico(n, r)
    if modelo == "barabasi_albert":
        return grafoBarabasiAlbert(n, 3)
    if modelo == "dorogovtsev_mendes":
        return grafoDorogovtsevMendes(n)
    raise ValueError(f"Modelo desconocido: {modelo}")


def ejecutar(modelo, n, exacto=False, semilla=42):
    # Conservar reproducibilidad del grafo generado.
    random.seed(semilla)
    grafo = generar_grafo(modelo, n)
    disposicion = SpringEades(
        grafo,
        ancho=ANCHO,
        alto=ALTO,
        semilla=semilla,
        exacto=exacto,
        iteraciones=300,
        muestras=32,
    )

    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption(f"Proyecto 5 | Spring Eades | {modelo} | {n} nodos")
    reloj = pygame.time.Clock()
    fuente = pygame.font.SysFont("consolas", 21)
    fuente_pequena = pygame.font.SysFont("consolas", 16)

    pausado = False
    etiquetas = False
    activo = True
    cuadro = 0
    ruta = Path("output/proyecto5/capturas")
    ruta.mkdir(parents=True, exist_ok=True)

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
                    disposicion.reiniciar()
                    pausado = False
                elif evento.key == pygame.K_l:
                    etiquetas = not etiquetas
                elif evento.key == pygame.K_s:
                    # La captura se guardará después de dibujar este cuadro.
                    guardar = True
                else:
                    continue
        # Una iteración cada 2 cuadros (~30 iteraciones/s a 60 FPS).
        if not pausado and cuadro % 2 == 0:
            disposicion.avanzar()
        cuadro += 1

        pantalla.fill(FONDO)
        for u, v in disposicion.aristas:
            a = disposicion.posiciones[u]
            b = disposicion.posiciones[v]
            pygame.draw.line(
                pantalla, ARISTAS,
                (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), 1
            )

        radio = 4 if n == 100 else 2
        for i, (x, y) in enumerate(disposicion.posiciones):
            pygame.draw.circle(pantalla, NODOS, (int(x), int(y)), radio)
            if etiquetas and n == 100:
                imagen = fuente_pequena.render(str(disposicion.ids[i]), True, TEXTO)
                pantalla.blit(imagen, (int(x) + 5, int(y) + 4))

        pygame.draw.rect(pantalla, (23, 36, 57), (0, 0, ANCHO, 87))
        titulo = f"SPRING EADES  |  {modelo}  |  {n} nodos, {disposicion.m} aristas"
        pantalla.blit(fuente.render(titulo, True, TEXTO), (20, 14))
        modo = "EXACTO O(n²+m)" if exacto else "APROXIMADO O(n+m) por iteracion"
        avance = f"{modo}  |  iteracion {disposicion.iteracion}/{disposicion.max_iteraciones}"
        pantalla.blit(fuente_pequena.render(avance, True, SECUNDARIO), (20, 48))
        ayuda = "ESPACIO pausa   R reiniciar   S captura   L etiquetas (100)   ESC salir"
        pantalla.blit(fuente_pequena.render(ayuda, True, SECUNDARIO), (20, ALTO - 26))
        pygame.display.flip()

        if guardar:
            nombre = f"{modelo}_{n}.png"
            destino = ruta / nombre
            pygame.image.save(pantalla, str(destino))
            print(f"Captura guardada: {destino}")
            guardar = False

        reloj.tick(60)

    pygame.quit()


def main():
    parser = argparse.ArgumentParser(description="Proyecto 5: Spring Eades con pygame")
    parser.add_argument("--modelo", choices=MODELOS, default="malla")
    parser.add_argument("--n", type=int, choices=(100, 500), default=100)
    parser.add_argument("--exacto", action="store_true",
                        help="Calcula todas las repulsiones: O(n²+m) por iteración")
    parser.add_argument("--semilla", type=int, default=42)
    args = parser.parse_args()
    ejecutar(args.modelo, args.n, args.exacto, args.semilla)


if __name__ == "__main__":
    main()
