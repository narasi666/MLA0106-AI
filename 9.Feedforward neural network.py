import pygame
import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def relu(x):
    return np.maximum(0, x)


class FeedforwardNN:
    def __init__(self, input_size, hidden_size, output_size):
        self.W1 = np.random.randn(input_size, hidden_size)
        self.b1 = np.zeros((1, hidden_size))
        self.W2 = np.random.randn(hidden_size, output_size)
        self.b2 = np.zeros((1, output_size))

    def forward(self, X):
        self.z1 = np.dot(X, self.W1) + self.b1
        self.a1 = relu(self.z1)
        self.z2 = np.dot(self.a1, self.W2) + self.b2
        self.a2 = sigmoid(self.z2)
        return self.a2

pygame.init()
WIDTH, HEIGHT = 600, 400
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neural Network Visualization")

FONT = pygame.font.SysFont("Arial", 18)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 100, 255)
GREEN = (50, 200, 100)


def draw_network(nn, X, outputs):
    WIN.fill(WHITE)

    layers = [len(X[0]), len(nn.a1[0]), len(outputs[0])]
    x_gap = WIDTH // (len(layers) + 1)

    positions = []
    for i, count in enumerate(layers):
        y_gap = HEIGHT // (count + 1)
        layer_pos = []
        for j in range(count):
            pos = (x_gap * (i + 1), y_gap * (j + 1))
            pygame.draw.circle(WIN, BLUE, pos, 25)
            layer_pos.append(pos)
        positions.append(layer_pos)

    
    for i in range(len(positions) - 1):
        for (x1, y1) in positions[i]:
            for (x2, y2) in positions[i + 1]:
                pygame.draw.line(WIN, BLACK, (x1, y1), (x2, y2), 2)

    
    for i, layer in enumerate(positions):
        for j, (x, y) in enumerate(layer):
            if i == 0: val = X[0][j]
            elif i == 1: val = nn.a1[0][j]
            else: val = outputs[0][j]

            text = FONT.render(f"{val:.2f}", True, GREEN)
            WIN.blit(text, (x - 20, y - 10))

    pygame.display.update()


def main():
    nn = FeedforwardNN(2, 2, 1)
    X = np.array([[0, 1]])  
    outputs = nn.forward(X)

    running = True
    clock = pygame.time.Clock()

    while running:
        clock.tick(30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        draw_network(nn, X, outputs)

    pygame.quit()


if __name__ == "__main__":
    main()
