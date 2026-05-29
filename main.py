import pygame
import sys
import random

pygame.init()

# Pantalla
ANCHO, ALTO = 800, 500
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pong Pro")

# Colores
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)

# Paletas
paleta_ancho = 10
paleta_alto = 100

jugador = pygame.Rect(30, ALTO//2 - paleta_alto//2, paleta_ancho, paleta_alto)
cpu = pygame.Rect(ANCHO - 40, ALTO//2 - paleta_alto//2, paleta_ancho, paleta_alto)

# Pelota
pelota = pygame.Rect(ANCHO//2, ALTO//2, 15, 15)
vel_x = 5
vel_y = 5

# Reloj
clock = pygame.time.Clock()

# CPU settings (IA mejorada)
vel_cpu = 4
error_cpu = 0

while True:
    clock.tick(60)

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Jugador (mouse)
    mouse_y = pygame.mouse.get_pos()[1]
    jugador.y = mouse_y - paleta_alto//2

    # =========================
    # IA PRO CPU
    # =========================

    # cambia error constantemente para evitar patrones
    error_cpu += random.randint(-2, 2)
    error_cpu = max(-25, min(25, error_cpu))  # limita el error

    objetivo = pelota.centery + error_cpu

    if cpu.centery < objetivo:
        cpu.y += vel_cpu
    elif cpu.centery > objetivo:
        cpu.y -= vel_cpu

    # limitar pantalla CPU
    if cpu.top < 0:
        cpu.top = 0
    if cpu.bottom > ALTO:
        cpu.bottom = ALTO

    # =========================
    # MOVIMIENTO PELOTA
    # =========================

    pelota.x += vel_x
    pelota.y += vel_y

    # Rebote arriba/abajo
    if pelota.top <= 0 or pelota.bottom >= ALTO:
        vel_y *= -1

    # Colisión con paletas
    if pelota.colliderect(jugador) or pelota.colliderect(cpu):
        vel_x *= -1

    # Reset si se sale
    if pelota.left <= 0 or pelota.right >= ANCHO:
        pelota.center = (ANCHO//2, ALTO//2)
        vel_x *= -1
        error_cpu = 0  # reinicia el “estado mental” del CPU

    # =========================
    # DIBUJO
    # =========================

    ventana.fill(NEGRO)

    pygame.draw.rect(ventana, BLANCO, jugador)
    pygame.draw.rect(ventana, BLANCO, cpu)
    pygame.draw.ellipse(ventana, BLANCO, pelota)
    pygame.draw.aaline(ventana, BLANCO, (ANCHO//2, 0), (ANCHO//2, ALTO))

    pygame.display.flip()