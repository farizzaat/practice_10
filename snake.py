import random
import sys
import pygame

pygame.init()

WIDTH, HEIGHT = 600, 400
CELL = 20
FPS_START = 8
FOODS_PER_LEVEL = 4

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Practice 10 - Snake")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Verdana", 22)
big_font = pygame.font.SysFont("Verdana", 44)

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 120, 0)
RED = (220, 40, 40)
GRAY = (80, 80, 80)


def random_food_position(snake_body):
    while True:
        x = random.randrange(CELL, WIDTH - CELL, CELL)
        y = random.randrange(CELL, HEIGHT - CELL, CELL)
        if (x, y) not in snake_body:
            return x, y


def draw_wall():
    pygame.draw.rect(screen, GRAY, (0, 0, WIDTH, CELL))
    pygame.draw.rect(screen, GRAY, (0, HEIGHT - CELL, WIDTH, CELL))
    pygame.draw.rect(screen, GRAY, (0, 0, CELL, HEIGHT))
    pygame.draw.rect(screen, GRAY, (WIDTH - CELL, 0, CELL, HEIGHT))


def show_game_over(score):
    text = big_font.render("GAME OVER", True, RED)
    score_text = font.render(f"Final score: {score}", True, WHITE)
    screen.blit(text, text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 25)))
    screen.blit(score_text, score_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30)))
    pygame.display.flip()
    pygame.time.wait(1500)


def main():
    snake = [(100, 100), (80, 100), (60, 100)]
    direction = (CELL, 0)
    next_direction = direction

    score = 0
    level = 1
    speed = FPS_START
    food = random_food_position(snake)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                # Prevent immediate reverse movement.
                elif event.key == pygame.K_UP and direction != (0, CELL):
                    next_direction = (0, -CELL)
                elif event.key == pygame.K_DOWN and direction != (0, -CELL):
                    next_direction = (0, CELL)
                elif event.key == pygame.K_LEFT and direction != (CELL, 0):
                    next_direction = (-CELL, 0)
                elif event.key == pygame.K_RIGHT and direction != (-CELL, 0):
                    next_direction = (CELL, 0)

        direction = next_direction
        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])

        hit_wall = (
            new_head[0] < CELL or new_head[0] >= WIDTH - CELL or
            new_head[1] < CELL or new_head[1] >= HEIGHT - CELL
        )

        hit_self = new_head in snake

        if hit_wall or hit_self:
            show_game_over(score)
            break

        snake.insert(0, new_head)

        if new_head == food:
            score += 1
            if score % FOODS_PER_LEVEL == 0:
                level += 1
                speed += 2
            food = random_food_position(snake)
        else:
            snake.pop()

        screen.fill(BLACK)
        draw_wall()

        pygame.draw.rect(screen, RED, (food[0], food[1], CELL, CELL))

        for i, block in enumerate(snake):
            color = DARK_GREEN if i == 0 else GREEN
            pygame.draw.rect(screen, color, (block[0], block[1], CELL, CELL))

        info = font.render(f"Score: {score}   Level: {level}", True, WHITE)
        screen.blit(info, (10, 10))

        pygame.display.flip()
        clock.tick(speed)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
