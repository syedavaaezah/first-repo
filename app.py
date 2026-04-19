import pygame
import random
import sys

# Settings
COLS, ROWS = 18, 18
CELL = 30
WIDTH, HEIGHT = COLS * CELL, ROWS * CELL
FPS = 10

# Colors
BG       = (240, 245, 240)
SNAKE_H  = ( 29, 158, 117)
SNAKE_B  = ( 93, 202, 165)
FOOD_CLR = (216,  90,  48)
TEXT_CLR = ( 50,  50,  50)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")
clock  = pygame.time.Clock()
font   = pygame.font.SysFont("Arial", 22)

def place_food(snake):
    while True:
        pos = (random.randint(0, COLS-1), random.randint(0, ROWS-1))
        if pos not in snake:
            return pos

def draw(snake, food, score):
    screen.fill(BG)
    for i, (x, y) in enumerate(snake):
        color = SNAKE_H if i == 0 else SNAKE_B
        rect = pygame.Rect(x*CELL+2, y*CELL+2, CELL-4, CELL-4)
        pygame.draw.rect(screen, color, rect, border_radius=6)
    fx, fy = food
    pygame.draw.circle(screen, FOOD_CLR,
                       (fx*CELL + CELL//2, fy*CELL + CELL//2), CELL//2 - 3)
    screen.blit(font.render(f"Score: {score}", True, TEXT_CLR), (8, 8))
    pygame.display.flip()

def main():
    snake   = [(9,9), (8,9), (7,9)]
    dx, dy  = 1, 0
    food    = place_food(set(snake))
    score   = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP    and dy != 1:  dx,dy =  0,-1
                if event.key == pygame.K_DOWN  and dy != -1: dx,dy =  0, 1
                if event.key == pygame.K_LEFT  and dx != 1:  dx,dy = -1, 0
                if event.key == pygame.K_RIGHT and dx != -1: dx,dy =  1, 0

        hx, hy = snake[0][0] + dx, snake[0][1] + dy

        # Wall or self collision → game over
        if not (0 <= hx < COLS and 0 <= hy < ROWS) or (hx, hy) in snake:
            screen.blit(font.render("Game Over!", True, (200,50,50)),
                        (WIDTH//2 - 60, HEIGHT//2))
            pygame.display.flip()
            pygame.time.wait(2000)
            return

        snake.insert(0, (hx, hy))
        if (hx, hy) == food:
            score += 1
            food = place_food(set(snake))
        else:
            snake.pop()

        draw(snake, food, score)
        clock.tick(FPS)

if __name__ == "__main__":
    main()