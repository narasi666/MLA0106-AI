import pygame
import sys
import math

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Map Coloring Problem")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GREY = (200, 200, 200)

color_palette = [RED, GREEN, BLUE, YELLOW]
selected_color = None

nodes = {
    "A": (200, 150),
    "B": (400, 100),
    "C": (600, 150),
    "D": (300, 350),
    "E": (500, 350)
}


edges = [
    ("A", "B"), ("B", "C"),
    ("A", "D"), ("B", "D"), ("C", "E"),
    ("D", "E")
]

node_colors = {name: None for name in nodes}



def check_valid_coloring():
    for (n1, n2) in edges:
        if node_colors[n1] is not None and node_colors[n2] is not None:
            if node_colors[n1] == node_colors[n2]:
                return False  # Adjacent nodes have SAME color
    return None if None in node_colors.values() else True

def draw_game():
    screen.fill(WHITE)

    # Draw edges
    for (n1, n2) in edges:
        pygame.draw.line(screen, BLACK, nodes[n1], nodes[n2], 3)

    # Draw nodes
    for name, (x, y) in nodes.items():
        color = node_colors[name] if node_colors[name] else GREY
        pygame.draw.circle(screen, color, (x, y), 30)
        pygame.draw.circle(screen, BLACK, (x, y), 30, 2)

        font = pygame.font.SysFont(None, 28)
        text = font.render(name, True, BLACK)
        screen.blit(text, (x - 8, y - 10))

    # Draw color palette
    for i, color in enumerate(color_palette):
        pygame.draw.rect(screen, color, (50 + i * 70, 500, 50, 50))
        if selected_color == color:
            pygame.draw.rect(screen, BLACK, (50 + i * 70, 500, 50, 50), 3)

    # Show status
    status = check_valid_coloring()
    font = pygame.font.SysFont(None, 36)

    if status is None:
        msg = "Status: In Progress..."
        color = BLACK
    elif status is False:
        msg = "Status: ❌ Invalid Coloring!"
        color = RED
    else:
        msg = "Status: ✅ Valid Coloring!"
        color = GREEN

    text = font.render(msg, True, color)
    screen.blit(text, (300, 520))

    pygame.display.update()



running = True
while running:
    draw_game()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()

            
            for i, color in enumerate(color_palette):
                if 50 + i * 70 <= mx <= 100 + i * 70 and 500 <= my <= 550:
                    selected_color = color

            
            for name, (x, y) in nodes.items():
                if math.dist((mx, my), (x, y)) <= 30:
                    if selected_color:
                        node_colors[name] = selected_color

pygame.quit()
sys.exit()
