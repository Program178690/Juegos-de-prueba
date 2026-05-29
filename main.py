import pygame
import sys
import random
import time

pygame.init()

# Pantalla
ANCHO, ALTO = 800, 500
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pong Pro - Time Difficulty")

# Colores
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)

fuente = pygame.font.SysFont("Arial", 30)

# Tiempo inicio
inicio = time.time()

# Paletas
paleta_ancho = 10
paleta_alto = 100

jugador = pygame.Rect(30, ALTO//2 - paleta_alto//2, paleta_ancho, paleta_alto)
cpu = pygame.Rect(ANCHO - 40, ALTO//2 - paleta_alto//2, paleta_ancho, paleta_alto)

# Pelota
pelota = pygame.Rect(ANCHO//2, ALTO//2, 15, 15)

vel_base = 5
vel_x = vel_base * random.choice([-1, 1])
vel_y = vel_base * random.choice([-1, 1])

# Score
score_jugador = 0
score_cpu = 0

clock = pygame.time.Clock()

# CPU
vel_cpu_base = 4
error_cpu = 0


# -------------------------
# DIFICULTAD POR TIEMPO
# -------------------------
def calcular_velocidad():
    tiempo = time.time() - inicio
    nivel_tiempo = int(tiempo // 10)  # sube cada 10 segundos

    velocidad = vel_base + nivel_tiempo

    # CAP para evitar caos infinito
    return min(velocidad, 14)


def reset_pelota(direccion):
    global vel_x, vel_y

    velocidad = calcular_velocidad()
    pelota.center = (ANCHO//2, ALTO//2)

    vel_x = velocidad * direccion
    vel_y = velocidad * random.choice([-1, 1])


while True:
    clock.tick(60)

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Jugador (mouse control)
    mouse_y = pygame.mouse.get_pos()[1]
    jugador.y = mouse_y - paleta_alto//2

    # Velocidad global actual
    velocidad = calcular_velocidad()

    # CPU adaptativa (acompaña velocidad del juego)
    velocidad_cpu = vel_cpu_base + velocidad // 2

    error_cpu += random.randint(-2, 2)
    error_cpu = max(-35, min(35, error_cpu))

    objetivo = pelota.centery + error_cpu

    if cpu.centery < objetivo:
        cpu.y += velocidad_cpu
    elif cpu.centery > objetivo:
        cpu.y -= velocidad_cpu

    cpu.y = max(0, min(ALTO - paleta_alto, cpu.y))

    # Movimiento pelota
    pelota.x += vel_x
    pelota.y += vel_y

    # Mantener dirección pero actualizar intensidad
    vel_x = velocidad if vel_x > 0 else -velocidad
    vel_y = velocidad if vel_y > 0 else -velocidad

    # Rebote arriba/abajo
    if pelota.top <= 0 or pelota.bottom >= ALTO:
        vel_y *= -1

    # Colisiones
    if pelota.colliderect(jugador) or pelota.colliderect(cpu):
        vel_x *= -1

    # Puntuación
    if pelota.left <= 0:
        score_cpu += 1
        reset_pelota(1)

    if pelota.right >= ANCHO:
        score_jugador += 1
        reset_pelota(-1)

    # Dibujar
    ventana.fill(NEGRO)

    pygame.draw.rect(ventana, BLANCO, jugador)
    pygame.draw.rect(ventana, BLANCO, cpu)
    pygame.draw.ellipse(ventana, BLANCO, pelota)
    pygame.draw.aaline(ventana, BLANCO, (ANCHO//2, 0), (ANCHO//2, ALTO))

    texto = fuente.render(f"{score_jugador} - {score_cpu}", True, BLANCO)
    ventana.blit(texto, (ANCHO//2 - 40, 20))

    pygame.display.flip()