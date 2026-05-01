import sys
import pygame

pygame.init()

WIDTH, HEIGHT = 900, 600
TOOLBAR_HEIGHT = 70
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Practice 10 - Paint")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Verdana", 18)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (210, 210, 210)
DARK_GRAY = (90, 90, 90)
RED = (230, 50, 50)
GREEN = (40, 180, 80)
BLUE = (50, 100, 230)
YELLOW = (240, 210, 40)

COLORS = [BLACK, RED, GREEN, BLUE, YELLOW]
COLOR_KEYS = [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5]

canvas = pygame.Surface((WIDTH, HEIGHT - TOOLBAR_HEIGHT))
canvas.fill(WHITE)

current_color = BLACK
current_tool = "pencil"
brush_size = 6
eraser_size = 25

start_pos = None
is_drawing = False


def canvas_position(mouse_pos):
    return mouse_pos[0], mouse_pos[1] - TOOLBAR_HEIGHT


def draw_toolbar():
    pygame.draw.rect(screen, GRAY, (0, 0, WIDTH, TOOLBAR_HEIGHT))

    text = font.render(
        "Tools: P Pencil | E Eraser | R Rectangle | C Circle | S Save | 1-5 Colors",
        True,
        BLACK,
    )
    screen.blit(text, (10, 8))

    tool_text = font.render(f"Current tool: {current_tool}     Current color:", True, BLACK)
    screen.blit(tool_text, (10, 38))

    x = 360
    for i, color in enumerate(COLORS):
        rect = pygame.Rect(x + i * 40, 35, 28, 28)
        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, DARK_GRAY, rect, 2)
        if color == current_color:
            pygame.draw.rect(screen, BLACK, rect.inflate(6, 6), 3)


def draw_preview(mouse_pos):
    if not is_drawing or start_pos is None:
        return

    if current_tool not in ("rectangle", "circle"):
        return

    current_pos = canvas_position(mouse_pos)
    sx, sy = start_pos
    ex, ey = current_pos

    if current_tool == "rectangle":
        rect = pygame.Rect(min(sx, ex), min(sy, ey), abs(ex - sx), abs(ey - sy))
        preview_rect = rect.move(0, TOOLBAR_HEIGHT)
        pygame.draw.rect(screen, current_color, preview_rect, 2)

    elif current_tool == "circle":
        radius = int(((ex - sx) ** 2 + (ey - sy) ** 2) ** 0.5)
        pygame.draw.circle(screen, current_color, (sx, sy + TOOLBAR_HEIGHT), radius, 2)


def main():
    global current_color, current_tool, start_pos, is_drawing

    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_p:
                    current_tool = "pencil"
                elif event.key == pygame.K_e:
                    current_tool = "eraser"
                elif event.key == pygame.K_r:
                    current_tool = "rectangle"
                elif event.key == pygame.K_c:
                    current_tool = "circle"
                elif event.key == pygame.K_s:
                    pygame.image.save(canvas, "paint_output.png")

                for key, color in zip(COLOR_KEYS, COLORS):
                    if event.key == key:
                        current_color = color
                        if current_tool == "eraser":
                            current_tool = "pencil"

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if mouse_pos[1] > TOOLBAR_HEIGHT:
                    is_drawing = True
                    start_pos = canvas_position(mouse_pos)

            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                if is_drawing and start_pos is not None:
                    end_pos = canvas_position(mouse_pos)
                    sx, sy = start_pos
                    ex, ey = end_pos

                    if current_tool == "rectangle":
                        rect = pygame.Rect(min(sx, ex), min(sy, ey), abs(ex - sx), abs(ey - sy))
                        pygame.draw.rect(canvas, current_color, rect, 2)

                    elif current_tool == "circle":
                        radius = int(((ex - sx) ** 2 + (ey - sy) ** 2) ** 0.5)
                        pygame.draw.circle(canvas, current_color, start_pos, radius, 2)

                is_drawing = False
                start_pos = None

        if pygame.mouse.get_pressed()[0] and mouse_pos[1] > TOOLBAR_HEIGHT:
            pos = canvas_position(mouse_pos)
            if current_tool == "pencil":
                pygame.draw.circle(canvas, current_color, pos, brush_size)
            elif current_tool == "eraser":
                pygame.draw.circle(canvas, WHITE, pos, eraser_size)

        screen.fill(WHITE)
        screen.blit(canvas, (0, TOOLBAR_HEIGHT))
        draw_toolbar()
        draw_preview(mouse_pos)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
