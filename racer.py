import random
import sys
import pygame

pygame.init()

WIDTH, HEIGHT = 400, 600
FPS = 60
PLAYER_SPEED = 6
ENEMY_SPEED = 6
COIN_SPEED = 5
ROAD_LEFT = 60
ROAD_RIGHT = 340

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Practice 10 - Racer")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Verdana", 24)
big_font = pygame.font.SysFont("Verdana", 48)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (60, 60, 60)
GREEN = (0, 170, 80)
RED = (220, 40, 40)
BLUE = (40, 120, 240)
YELLOW = (255, 215, 0)


class Player(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((45, 80))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect(center=(WIDTH // 2, HEIGHT - 90))

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            self.rect.x += PLAYER_SPEED

        self.rect.left = max(self.rect.left, ROAD_LEFT)
        self.rect.right = min(self.rect.right, ROAD_RIGHT)


class Enemy(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((45, 80))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.reset_position()

    def reset_position(self):
        self.rect.x = random.randint(ROAD_LEFT, ROAD_RIGHT - self.rect.width)
        self.rect.y = random.randint(-600, -100)

    def update(self):
        self.rect.y += ENEMY_SPEED
        if self.rect.top > HEIGHT:
            self.reset_position()


class Coin(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((28, 28), pygame.SRCALPHA)
        pygame.draw.circle(self.image, YELLOW, (14, 14), 14)
        pygame.draw.circle(self.image, BLACK, (14, 14), 14, 2)
        self.rect = self.image.get_rect()
        self.reset_position()

    def reset_position(self):
        self.rect.x = random.randint(ROAD_LEFT + 5, ROAD_RIGHT - self.rect.width - 5)
        self.rect.y = random.randint(-700, -50)

    def update(self):
        self.rect.y += COIN_SPEED
        if self.rect.top > HEIGHT:
            self.reset_position()


def draw_road():
    screen.fill(GREEN)
    pygame.draw.rect(screen, GRAY, (ROAD_LEFT, 0, ROAD_RIGHT - ROAD_LEFT, HEIGHT))
    pygame.draw.line(screen, WHITE, (ROAD_LEFT, 0), (ROAD_LEFT, HEIGHT), 4)
    pygame.draw.line(screen, WHITE, (ROAD_RIGHT, 0), (ROAD_RIGHT, HEIGHT), 4)

    for y in range(0, HEIGHT, 80):
        pygame.draw.rect(screen, WHITE, (WIDTH // 2 - 4, y, 8, 45))


def game_over():
    text = big_font.render("GAME OVER", True, RED)
    screen.blit(text, text.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
    pygame.display.flip()
    pygame.time.wait(1500)


def main():
    coins_collected = 0

    player = Player()
    enemy = Enemy()
    coin = Coin()

    all_sprites = pygame.sprite.Group(player, enemy, coin)
    enemies = pygame.sprite.Group(enemy)
    coins = pygame.sprite.Group(coin)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        all_sprites.update()

        if pygame.sprite.spritecollideany(player, enemies):
            game_over()
            running = False

        if pygame.sprite.spritecollideany(player, coins):
            coins_collected += 1
            coin.reset_position()

        draw_road()
        all_sprites.draw(screen)

        coin_text = font.render(f"Coins: {coins_collected}", True, WHITE)
        screen.blit(coin_text, (WIDTH - coin_text.get_width() - 10, 10))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
