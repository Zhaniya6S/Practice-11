"""
SNAKE GAME - Extended Version
Practice 11 Features:
1. Randomly generating food with different weights (1, 2, 3 points)
2. Foods that disappear after a timer (5 seconds)
"""

import pygame
import random
import sys
import time

pygame.init()

WIDTH = 600
HEIGHT = 400
CELL_SIZE = 40
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE

INITIAL_SPEED = 4
FOODS_PER_LEVEL = 3
FOOD_LIFESPAN = 5

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 150, 0)
BLUE = (0, 0, 255)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)
BROWN = (139, 69, 19)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
PINK = (255, 192, 203)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game - Extended Version")
clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 24)
font_large = pygame.font.SysFont("Arial", 48)


class Snake:
    def __init__(self):
        center_x = GRID_WIDTH // 2
        center_y = GRID_HEIGHT // 2
        
        self.body = [
            [center_x, center_y],
            [center_x - 1, center_y],
            [center_x - 2, center_y]
        ]
        self.direction = "RIGHT"
        self.grow_flag = False
    
    def move(self):
        head = self.body[0].copy()
        
        if self.direction == "RIGHT":
            head[0] += 1
        elif self.direction == "LEFT":
            head[0] -= 1
        elif self.direction == "UP":
            head[1] -= 1
        elif self.direction == "DOWN":
            head[1] += 1
        
        self.body.insert(0, head)
        
        if not self.grow_flag:
            self.body.pop()
        else:
            self.grow_flag = False
    
    def grow(self):
        self.grow_flag = True
    
    def check_collision(self):
        head = self.body[0]
        
        if (head[0] < 0 or head[0] >= GRID_WIDTH or 
            head[1] < 0 or head[1] >= GRID_HEIGHT):
            return True
        
        for segment in self.body[1:]:
            if head == segment:
                return True
        
        return False
    
    def change_direction(self, new_dir):
        opposites = {"RIGHT": "LEFT", "LEFT": "RIGHT", "UP": "DOWN", "DOWN": "UP"}
        if new_dir != opposites.get(self.direction):
            self.direction = new_dir
    
    def draw(self, surface):
        for i, segment in enumerate(self.body):
            x = segment[0] * CELL_SIZE
            y = segment[1] * CELL_SIZE
            color = DARK_GREEN if i == 0 else GREEN
            
            pygame.draw.rect(surface, color, (x, y, CELL_SIZE - 2, CELL_SIZE - 2))
            pygame.draw.rect(surface, BLACK, (x, y, CELL_SIZE - 2, CELL_SIZE - 2), 2)
        
        head = self.body[0]
        head_x = head[0] * CELL_SIZE
        head_y = head[1] * CELL_SIZE
        eye_size = 5
        
        if self.direction == "RIGHT":
            pygame.draw.circle(surface, WHITE, (head_x + 30, head_y + 12), eye_size)
            pygame.draw.circle(surface, WHITE, (head_x + 30, head_y + 28), eye_size)
            pygame.draw.circle(surface, BLACK, (head_x + 32, head_y + 12), 2)
            pygame.draw.circle(surface, BLACK, (head_x + 32, head_y + 28), 2)
        elif self.direction == "LEFT":
            pygame.draw.circle(surface, WHITE, (head_x + 10, head_y + 12), eye_size)
            pygame.draw.circle(surface, WHITE, (head_x + 10, head_y + 28), eye_size)
            pygame.draw.circle(surface, BLACK, (head_x + 8, head_y + 12), 2)
            pygame.draw.circle(surface, BLACK, (head_x + 8, head_y + 28), 2)
        elif self.direction == "UP":
            pygame.draw.circle(surface, WHITE, (head_x + 12, head_y + 10), eye_size)
            pygame.draw.circle(surface, WHITE, (head_x + 28, head_y + 10), eye_size)
            pygame.draw.circle(surface, BLACK, (head_x + 12, head_y + 8), 2)
            pygame.draw.circle(surface, BLACK, (head_x + 28, head_y + 8), 2)
        elif self.direction == "DOWN":
            pygame.draw.circle(surface, WHITE, (head_x + 12, head_y + 30), eye_size)
            pygame.draw.circle(surface, WHITE, (head_x + 28, head_y + 30), eye_size)
            pygame.draw.circle(surface, BLACK, (head_x + 12, head_y + 32), 2)
            pygame.draw.circle(surface, BLACK, (head_x + 28, head_y + 32), 2)


class Food:
    def __init__(self, snake_body):
        self.value = random.choice([1, 2, 3])
        self.spawn_time = time.time()
        self.position = [0, 0]
        self.randomize_position(snake_body)
    
    def randomize_position(self, snake_body):
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if [x, y] not in snake_body:
                self.position = [x, y]
                break
        self.spawn_time = time.time()
        self.value = random.choice([1, 2, 3])
    
    def is_expired(self):
        return time.time() - self.spawn_time > FOOD_LIFESPAN
    
    def draw(self, surface):
        x = self.position[0] * CELL_SIZE
        y = self.position[1] * CELL_SIZE
        center_x = x + CELL_SIZE // 2
        center_y = y + CELL_SIZE // 2
        
        if self.value == 1:
            color = BROWN
            inner_color = (200, 120, 50)
            size = 12
        elif self.value == 2:
            color = ORANGE
            inner_color = (255, 200, 100)
            size = 14
        else:
            color = PINK
            inner_color = (255, 150, 200)
            size = 16
        
        pygame.draw.circle(surface, color, (center_x, center_y), size)
        pygame.draw.circle(surface, inner_color, (center_x, center_y), size - 3)
        pygame.draw.circle(surface, color, (center_x, center_y), size, 2)
        
        font_val = pygame.font.SysFont("Arial", 14, bold=True)
        text = font_val.render(str(self.value), True, WHITE)
        text_rect = text.get_rect(center=(center_x, center_y))
        surface.blit(text, text_rect)
        
        remaining = max(0, FOOD_LIFESPAN - (time.time() - self.spawn_time))
        percent = remaining / FOOD_LIFESPAN
        bar_width = 30
        bar_height = 4
        bar_x = x + (CELL_SIZE - bar_width) // 2
        bar_y = y - 8
        pygame.draw.rect(surface, GRAY, (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(surface, RED, (bar_x, bar_y, bar_width * percent, bar_height))


def show_game_over(score, level):
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(180)
    overlay.fill(BLACK)
    screen.blit(overlay, (0, 0))
    
    game_over_text = font_large.render("GAME OVER!", True, RED)
    score_text = font.render(f"Score: {score}", True, WHITE)
    level_text = font.render(f"Level: {level}", True, GREEN)
    restart_text = font.render("Press SPACE to restart", True, LIGHT_GRAY)
    quit_text = font.render("Press ESC to quit", True, LIGHT_GRAY)
    
    screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2 - 80))
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 - 20))
    screen.blit(level_text, (WIDTH//2 - level_text.get_width()//2, HEIGHT//2 + 10))
    screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 60))
    screen.blit(quit_text, (WIDTH//2 - quit_text.get_width()//2, HEIGHT//2 + 90))
    
    pygame.display.update()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return True
                if event.key == pygame.K_ESCAPE:
                    return False
    return False


def reset_game():
    global snake, food, score, level, speed, foods_eaten
    snake = Snake()
    food = Food(snake.body)
    score = 0
    level = 1
    speed = INITIAL_SPEED
    foods_eaten = 0


snake = Snake()
food = Food(snake.body)
score = 0
level = 1
speed = INITIAL_SPEED
foods_eaten = 0
running = True
game_over = False

print("=== SNAKE GAME - EXTENDED ===")
print(f"Grid: {GRID_WIDTH} x {GRID_HEIGHT} cells")
print("Controls: Arrow keys ← ↑ ↓ →")
print("ESC - exit")
print("NEW: Foods have different weights (1, 2, 3 points)")
print(f"NEW: Foods disappear after {FOOD_LIFESPAN} seconds!")
print(f"Speed: {speed} (1-9 to change)")

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            
            if not game_over:
                if event.key == pygame.K_1:
                    speed = 2
                    print(f"Speed: {speed}")
                elif event.key == pygame.K_2:
                    speed = 3
                    print(f"Speed: {speed}")
                elif event.key == pygame.K_3:
                    speed = 4
                    print(f"Speed: {speed}")
                elif event.key == pygame.K_4:
                    speed = 5
                    print(f"Speed: {speed}")
                elif event.key == pygame.K_5:
                    speed = 6
                    print(f"Speed: {speed}")
                elif event.key == pygame.K_6:
                    speed = 8
                    print(f"Speed: {speed}")
                elif event.key == pygame.K_7:
                    speed = 10
                    print(f"Speed: {speed}")
                elif event.key == pygame.K_8:
                    speed = 12
                    print(f"Speed: {speed}")
                elif event.key == pygame.K_9:
                    speed = 15
                    print(f"Speed: {speed}")
                
                if event.key == pygame.K_RIGHT:
                    snake.change_direction("RIGHT")
                elif event.key == pygame.K_LEFT:
                    snake.change_direction("LEFT")
                elif event.key == pygame.K_UP:
                    snake.change_direction("UP")
                elif event.key == pygame.K_DOWN:
                    snake.change_direction("DOWN")
    
    if not game_over:
        snake.move()
        
        if snake.check_collision():
            game_over = True
        
        if food.is_expired():
            food.randomize_position(snake.body)
            print(f"Food expired! New food value: {food.value}")
        
        if snake.body[0] == food.position:
            score += food.value
            foods_eaten += 1
            snake.grow()
            food.randomize_position(snake.body)
            print(f"Ate +{food.value}! Total: {score}")
            
            if foods_eaten >= FOODS_PER_LEVEL:
                level += 1
                speed += 0.5
                foods_eaten = 0
                print(f"★ Level {level}! Speed: {speed:.1f}")
        
        screen.fill(BLACK)
        
        for x in range(0, WIDTH, CELL_SIZE):
            pygame.draw.line(screen, (40, 40, 40), (x, 0), (x, HEIGHT))
        for y in range(0, HEIGHT, CELL_SIZE):
            pygame.draw.line(screen, (40, 40, 40), (0, y), (WIDTH, y))
        
        snake.draw(screen)
        food.draw(screen)
        
        score_text = font.render(f"Score: {score}", True, WHITE)
        level_text = font.render(f"Level: {level}", True, GREEN)
        next_text = font.render(f"Next: {FOODS_PER_LEVEL - foods_eaten}", True, BLUE)
        speed_text = font.render(f"Speed: {int(speed)}", True, ORANGE)
        
        pygame.draw.rect(screen, BLACK, (5, 5, 150, 100))
        pygame.draw.rect(screen, GRAY, (5, 5, 150, 100), 2)
        
        screen.blit(score_text, (10, 10))
        screen.blit(level_text, (10, 35))
        screen.blit(next_text, (10, 60))
        screen.blit(speed_text, (10, 85))
        
        food_info = font.render(f"Food: +{food.value}", True, ORANGE)
        screen.blit(food_info, (WIDTH - 110, 10))
        
        hint_text = font.render("1-9: Speed", True, LIGHT_GRAY)
        screen.blit(hint_text, (WIDTH - 110, HEIGHT - 30))
        
        pygame.draw.rect(screen, WHITE, (0, 0, WIDTH, HEIGHT), 3)
    
    else:
        if show_game_over(score, level):
            reset_game()
            game_over = False
        else:
            running = False
    
    pygame.display.update()
    clock.tick(speed)

pygame.quit()
sys.exit()