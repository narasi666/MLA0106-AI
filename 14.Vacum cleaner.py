import pygame
import random
import sys

pygame.init()

ROWS, COLS = 5, 5
CELL = 100
WIDTH, HEIGHT = COLS * CELL, ROWS * CELL
FPS = 10

WHITE = (240, 240, 240)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
BROWN = (139, 69, 19)
BLUE = (0, 120, 255)
GRAY = (180, 180, 180)

screen = pygame.display.set_mode((WIDTH, HEIGHT + 80))
pygame.display.set_caption("🧹 Autonomous Vacuum Cleaner")
font = pygame.font.SysFont("arial", 24)

grid = [['.' for _ in range(COLS)] for _ in range(ROWS)]
for r, c in random.sample([(r, c) for r in range(ROWS) for c in range(COLS)], random.randint(5, 8)):
    grid[r][c] = 'D'

vac_r, vac_c = random.randint(0, ROWS - 1), random.randint(0, COLS - 1)
grid[vac_r][vac_c] = 'V'
moves = 0

def draw_grid():
    dirty = sum(row.count('D') for row in grid)

    for r in range(ROWS):
        for c in range(COLS):
            x, y = c * CELL, r * CELL
            pygame.draw.rect(screen, GRAY, (x, y, CELL, CELL), 1)

            if grid[r][c] == 'D':
                pygame.draw.circle(screen, BROWN, (x + 50, y + 50), 20)
            elif grid[r][c] == 'V':
                pygame.draw.rect(screen, BLUE, (x + 25, y + 25, 50, 50), border_radius=10)

    pygame.draw.rect(screen, WHITE, (0, HEIGHT, WIDTH, 80))
    screen.blit(font.render(f"Dirty Cells Left: {dirty}", True, BLACK), (20, HEIGHT + 10))
    screen.blit(font.render(f"Moves: {moves}", True, BLACK), (20, HEIGHT + 40))

def move_vacuum(dr, dc):
    global vac_r, vac_c, moves

    nr, nc = vac_r + dr, vac_c + dc
    if 0 <= nr < ROWS and 0 <= nc < COLS:
        grid[vac_r][vac_c] = '.'
        vac_r, vac_c = nr, nc
        grid[nr][nc] = 'V'
        moves += 1

clock = pygame.time.Clock()

running = True
while running:
    screen.fill(WHITE)
    draw_grid()
    pygame.display.flip()

    if sum(row.count('D') for row in grid) == 0:
        screen.fill(WHITE)
        screen.blit(font.render("✅ All cells are clean!", True, GREEN), (80, HEIGHT // 2 - 20))
        pygame.display.flip()
        pygame.time.wait(2500)
        running = False
        continue

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP: move_vacuum(-1, 0)
            if event.key == pygame.K_DOWN: move_vacuum(1, 0)
            if event.key == pygame.K_LEFT: move_vacuum(0, -1)
            if event.key == pygame.K_RIGHT: move_vacuum(0, 1)

    clock.tick(FPS)
