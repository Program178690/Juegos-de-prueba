import pygame
import sys
import random
import time

pygame.init()

# -------------------------
# CONFIG
# -------------------------
ANCHO, ALTO = 800, 500

ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pong Pro")

BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)

fuente_score = pygame.font.SysFont("Arial", 50)
fuente_titulo = pygame.font.SysFont("Arial", 60, bold=True)
fuente_texto = pygame.font.SysFont("Arial", 30)

clock = pygame.time.Clock()

PUNTOS_GANAR = 5

# -------------------------
# ESTADOS
# -------------------------
MENU = "menu"
JUGANDO = "jugando"
FIN = "fin"

estado = MENU

# -------------------------
# TIEMPO
# -------------------------
inicio = time.time()

# -------------------------
# PALETAS
# -------------------------
paleta_ancho = 10
paleta_alto = 100

jugador = pygame.Rect(
    30,
    ALTO // 2 - paleta_alto // 2,
    paleta_ancho,
    paleta_alto
)

cpu = pygame.Rect(
    ANCHO - 40,
    ALTO // 2 - paleta_alto // 2,
    paleta_ancho,
    paleta_alto
)

# -------------------------
# PELOTA
# -------------------------
pelota = pygame.Rect(
    ANCHO // 2,
    ALTO // 2,
    15,
    15
)

vel_base = 5
vel_x = vel_base * random.choice([-1, 1])
vel_y = vel_base * random.choice([-1, 1])

# -------------------------
# SCORE
# -------------------------
score_jugador = 0
score_cpu = 0

# -------------------------
# CPU
# -------------------------
vel_cpu_base = 4
error_cpu = 0

ganador = ""


# -------------------------
# FUNCIONES
# -------------------------
def calcular_velocidad():
    tiempo = time.time() - inicio

    nivel_tiempo = int(tiempo // 10)

    velocidad = vel_base + nivel_tiempo

    return min(velocidad, 14)


def reset_pelota(direccion):
    global vel_x, vel_y

    velocidad = calcular_velocidad()

    pelota.center = (ANCHO // 2, ALTO // 2)

    vel_x = velocidad * direccion
    vel_y = velocidad * random.choice([-1, 1])


def reiniciar_partida():
    global score_jugador
    global score_cpu
    global inicio
    global error_cpu
    global estado

    score_jugador = 0
    score_cpu = 0

    inicio = time.time()
    error_cpu = 0

    jugador.centery = ALTO // 2
    cpu.centery = ALTO // 2

    reset_pelota(random.choice([-1, 1]))

    estado = JUGANDO


def dibujar_linea_central():
    segmento = 20
    espacio = 15

    y = 0

    while y < ALTO:
        pygame.draw.line(
            ventana,
            BLANCO,
            (ANCHO // 2, y),
            (ANCHO // 2, y + segmento),
            3
        )

        y += segmento + espacio


# -------------------------
# LOOP
# -------------------------
while True:

    clock.tick(60)

    # -------------------------
    # EVENTOS
    # -------------------------
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:

            # MENU
            if estado == MENU:

                if evento.key == pygame.K_SPACE:
                    reiniciar_partida()

            # FIN
            elif estado == FIN:

                if evento.key == pygame.K_r:
                    reiniciar_partida()

                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

    # -------------------------
    # JUEGO
    # -------------------------
    if estado == JUGANDO:

        mouse_y = pygame.mouse.get_pos()[1]

        jugador.y = mouse_y - paleta_alto // 2

        jugador.y = max(
            0,
            min(ALTO - paleta_alto, jugador.y)
        )

        velocidad = calcular_velocidad()

        velocidad_cpu = vel_cpu_base + velocidad // 2

        error_cpu += random.randint(-2, 2)

        error_cpu = max(
            -35,
            min(35, error_cpu)
        )

        objetivo = pelota.centery + error_cpu

        if cpu.centery < objetivo:
            cpu.y += velocidad_cpu

        elif cpu.centery > objetivo:
            cpu.y -= velocidad_cpu

        cpu.y = max(
            0,
            min(ALTO - paleta_alto, cpu.y)
        )

        pelota.x += vel_x
        pelota.y += vel_y

        vel_x = velocidad if vel_x > 0 else -velocidad
        vel_y = velocidad if vel_y > 0 else -velocidad

        # Rebotes
        if pelota.top <= 0 or pelota.bottom >= ALTO:
            vel_y *= -1

        if pelota.colliderect(jugador):
            vel_x *= -1

        if pelota.colliderect(cpu):
            vel_x *= -1

        # Puntos
        if pelota.left <= 0:

            score_cpu += 1

            if score_cpu >= PUNTOS_GANAR:
                ganador = "CPU"
                estado = FIN

            else:
                reset_pelota(1)

        if pelota.right >= ANCHO:

            score_jugador += 1

            if score_jugador >= PUNTOS_GANAR:
                ganador = "JUGADOR"
                estado = FIN

            else:
                reset_pelota(-1)

    # -------------------------
    # DIBUJO
    # -------------------------
    ventana.fill(NEGRO)

    # MENU
    if estado == MENU:

        titulo = fuente_titulo.render(
            "PONG PRO",
            True,
            BLANCO
        )

        texto = fuente_texto.render(
            "Presiona ESPACIO para comenzar",
            True,
            BLANCO
        )

        ventana.blit(
            titulo,
            (
                ANCHO // 2 - titulo.get_width() // 2,
                170
            )
        )

        ventana.blit(
            texto,
            (
                ANCHO // 2 - texto.get_width() // 2,
                280
            )
        )

    # JUEGO
    elif estado == JUGANDO:

        pygame.draw.rect(
            ventana,
            BLANCO,
            jugador
        )

        pygame.draw.rect(
            ventana,
            BLANCO,
            cpu
        )

        pygame.draw.ellipse(
            ventana,
            BLANCO,
            pelota
        )

        dibujar_linea_central()

        marcador = fuente_score.render(
            f"{score_jugador}   |   {score_cpu}",
            True,
            BLANCO
        )

        ventana.blit(
            marcador,
            (
                ANCHO // 2 - marcador.get_width() // 2,
                20
            )
        )

    # FIN
    elif estado == FIN:

        if ganador == "JUGADOR":
            titulo = fuente_titulo.render(
                ">>> VICTORIA <<<",
                True,
                BLANCO
            )

        else:
            titulo = fuente_titulo.render(
                ">>> DERROTA <<<",
                True,
                BLANCO
            )

        score_text = fuente_texto.render(
            f"Jugador: {score_jugador}   CPU: {score_cpu}",
            True,
            BLANCO
        )

        reinicio = fuente_texto.render(
            "R = Reiniciar",
            True,
            BLANCO
        )

        salir = fuente_texto.render(
            "ESC = Salir",
            True,
            BLANCO
        )

        ventana.blit(
            titulo,
            (
                ANCHO // 2 - titulo.get_width() // 2,
                150
            )
        )

        ventana.blit(
            score_text,
            (
                ANCHO // 2 - score_text.get_width() // 2,
                240
            )
        )

        ventana.blit(
            reinicio,
            (
                ANCHO // 2 - reinicio.get_width() // 2,
                310
            )
        )

        ventana.blit(
            salir,
            (
                ANCHO // 2 - salir.get_width() // 2,
                360
            )
        )

    pygame.display.flip()