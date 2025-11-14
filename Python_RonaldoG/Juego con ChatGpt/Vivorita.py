import pygame
import random
import sys

# Inicializar Pygame
pygame.init()

# Configuración de pantalla
WIDTH, HEIGHT = 600, 400
BLOCK = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Vivorita - Snake")

# Colores
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
WHITE = (255, 255, 255)

# Fuente
font = pygame.font.SysFont("Arial", 25)

clock = pygame.time.Clock()


def draw_snake(snake_list):
    for x, y in snake_list:
        pygame.draw.rect(screen, GREEN, (x, y, BLOCK, BLOCK))


def message(text, color, y_offset=0):
    msg = font.render(text, True, color)
    screen.blit(msg, (WIDTH // 2 - msg.get_width() // 2, HEIGHT // 2 + y_offset))


def main():
    # Posición inicial
    x = WIDTH // 2
    y = HEIGHT // 2
    dx, dy = 0, 0

    snake = []
    snake_length = 1

    # Comida
    food_x = random.randrange(0, WIDTH - BLOCK, BLOCK)
    food_y = random.randrange(0, HEIGHT - BLOCK, BLOCK)

    running = True
    game_over = False

    while running:
        while game_over:
            screen.fill(BLACK)
            message("¡Perdiste!", RED, -30)
            message("Presiona C para continuar o Q para salir", WHITE, 20)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    game_over = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        running = False
                        game_over = False
                    if event.key == pygame.K_c:
                        main()

        # Eventos del juego
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and dx == 0:
                    dx = -BLOCK
                    dy = 0
                elif event.key == pygame.K_RIGHT and dx == 0:
                    dx = BLOCK
                    dy = 0
                elif event.key == pygame.K_UP and dy == 0:
                    dy = -BLOCK
                    dx = 0
                elif event.key == pygame.K_DOWN and dy == 0:
                    dy = BLOCK
                    dx = 0

        # Movimiento
        x += dx
        y += dy

        # Verificar si se sale de pantalla
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            game_over = True

        # Dibujar comida
        screen.fill(BLACK)
        pygame.draw.rect(screen, RED, (food_x, food_y, BLOCK, BLOCK))

        # Actualizar cuerpo de la serpiente
        snake.append((x, y))
        if len(snake) > snake_length:
            snake.pop(0)

        # Colisión con sí misma
        if len(snake) != len(set(snake)):
            game_over = True

        draw_snake(snake)

        # Comer comida
        if x == food_x and y == food_y:
            snake_length += 1
            food_x = random.randrange(0, WIDTH - BLOCK, BLOCK)
            food_y = random.randrange(0, HEIGHT - BLOCK, BLOCK)

        # Actualizar pantalla
        pygame.display.update()
        clock.tick(10)  # Velocidad

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
