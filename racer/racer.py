"""
RACER GAME - Extended Version
Practice 11 Features:
1. Randomly generating coins with different weights
2. Increase enemy speed when player earns N coins (every 5 coins)
"""

import pygame
import sys
import random
from pygame.locals import *

pygame.init()

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
FPS = 60
INITIAL_SPEED = 5
COINS_FOR_LEVEL_UP = 5

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (220, 50, 50)
GREEN = (50, 200, 50)
YELLOW = (255, 220, 50)
GOLD = (255, 200, 0)
BLUE = (50, 150, 255)
ORANGE = (255, 140, 0)
LIGHT_GRAY = (180, 180, 190)
DARK_GRAY = (60, 60, 70)
BRONZE = (205, 127, 50)
SILVER = (192, 192, 192)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("RACER GAME - Collect Coins!")
clock = pygame.time.Clock()

font_small = pygame.font.SysFont("Arial", 16)
font_medium = pygame.font.SysFont("Arial", 24)
font_large = pygame.font.SysFont("Arial", 40)

speed = INITIAL_SPEED
score = 0
coins_collected = 0
total_weight = 0
level = 1
debug_mode = False
invincible_frames = 0


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.player_width = 220
        self.player_height = 100
        
        player_loaded = False
        player_images = ["Player.png", "Player_small.png", "player.png", "car.png"]
        
        for img in player_images:
            try:
                self.image = pygame.image.load(img)
                self.image = pygame.transform.scale(self.image, (self.player_width, self.player_height))
                print(f"✓ Загружено изображение игрока: {img}")
                player_loaded = True
                break
            except:
                continue
        
        if not player_loaded:
            self.image = pygame.Surface((self.player_width, self.player_height), pygame.SRCALPHA)
            self.create_wide_car()
            print("✓ Создана машина")
        
        self.rect = self.image.get_rect()
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 20
        self.speed = 5
        self.collision_rect = pygame.Rect(0, 0, 60, 70)
    
    def create_wide_car(self):
        pygame.draw.rect(self.image, (0, 180, 0), (20, 12, 180, 75))
        pygame.draw.rect(self.image, (0, 210, 0), (20, 12, 180, 40))
        pygame.draw.rect(self.image, (0, 150, 0), (60, 5, 100, 30))
        pygame.draw.rect(self.image, (135, 206, 235), (75, 15, 18, 15))
        pygame.draw.rect(self.image, (135, 206, 235), (125, 15, 18, 15))
        pygame.draw.circle(self.image, (30, 30, 30), (45, 82), 22)
        pygame.draw.circle(self.image, (30, 30, 30), (175, 82), 22)
        pygame.draw.circle(self.image, (80, 80, 80), (45, 82), 14)
        pygame.draw.circle(self.image, (80, 80, 80), (175, 82), 14)
        pygame.draw.line(self.image, GOLD, (45, 48), (175, 48), 6)
        pygame.draw.rect(self.image, WHITE, (100, 65, 30, 18))
        pygame.draw.circle(self.image, (255, 255, 150), (200, 30), 10)
        pygame.draw.circle(self.image, (255, 255, 150), (200, 60), 10)
        pygame.draw.circle(self.image, (255, 50, 50), (20, 30), 8)
        pygame.draw.circle(self.image, (255, 50, 50), (20, 60), 8)
    
    def move(self):
        keys = pygame.key.get_pressed()
        if keys[K_LEFT] and self.rect.left > -50:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.right < SCREEN_WIDTH + 50:
            self.rect.x += self.speed
        
        if self.rect.left < -50:
            self.rect.left = -50
        if self.rect.right > SCREEN_WIDTH + 50:
            self.rect.right = SCREEN_WIDTH + 50
        
        self.collision_rect.centerx = self.rect.centerx
        self.collision_rect.centery = self.rect.centery
    
    def draw(self, surface):
        surface.blit(self.image, self.rect)
        if debug_mode:
            pygame.draw.rect(surface, (255, 255, 0), self.collision_rect, 2)


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.enemy_size = 70
        
        enemy_loaded = False
        enemy_images = ["Enemy.png", "Enemy_small.png", "enemy.png", "police.png"]
        
        for img in enemy_images:
            try:
                self.image = pygame.image.load(img)
                self.image = pygame.transform.scale(self.image, (self.enemy_size, self.enemy_size))
                print(f"✓ Загружено изображение врага: {img}")
                enemy_loaded = True
                break
            except:
                continue
        
        if not enemy_loaded:
            self.image = pygame.Surface((self.enemy_size, self.enemy_size))
            self.image.fill(RED)
            pygame.draw.rect(self.image, DARK_GRAY, (15, 15, 40, 40))
            print("✓ Создан враг")
        
        self.rect = self.image.get_rect()
        self.collision_rect = pygame.Rect(0, 0, 50, 55)
        self.reset_position()
    
    def reset_position(self):
        self.rect.x = random.randint(15, SCREEN_WIDTH - 15 - self.rect.width)
        self.rect.y = -self.rect.height - random.randint(100, 300)
        self.collision_rect.centerx = self.rect.centerx
        self.collision_rect.centery = self.rect.centery
    
    def move(self):
        global score
        self.rect.y += speed
        self.collision_rect.centerx = self.rect.centerx
        self.collision_rect.centery = self.rect.centery
        
        if self.rect.top > SCREEN_HEIGHT:
            score += 1
            self.reset_position()
    
    def draw(self, surface):
        surface.blit(self.image, self.rect)
        if debug_mode:
            pygame.draw.rect(surface, (255, 0, 0), self.collision_rect, 2)


class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.value = random.choice([1, 2, 3])
        self.size = 25 + (self.value - 1) * 5
        
        coin_loaded = False
        coin_images = ["Coin.png", "Coin_small.png", "coin.png", "gold.png"]
        
        for img in coin_images:
            try:
                self.image = pygame.image.load(img)
                self.image = pygame.transform.scale(self.image, (self.size, self.size))
                print(f"✓ Загружено изображение монеты: {img}")
                coin_loaded = True
                break
            except:
                continue
        
        if not coin_loaded:
            self.image = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
            self.draw_coin()
        
        self.rect = self.image.get_rect()
        self.reset_position()
    
    def draw_coin(self):
        if self.value == 1:
            color = BRONZE
        elif self.value == 2:
            color = SILVER
        else:
            color = GOLD
        
        center = (self.size // 2, self.size // 2)
        radius = self.size // 2 - 2
        pygame.draw.circle(self.image, color, center, radius)
        pygame.draw.circle(self.image, YELLOW if self.value == 3 else WHITE, center, radius - 3)
        font_val = pygame.font.SysFont("Arial", self.size // 2, bold=True)
        text = font_val.render(str(self.value), True, BLACK)
        text_rect = text.get_rect(center=center)
        self.image.blit(text, text_rect)
    
    def reset_position(self):
        self.rect.x = random.randint(15, SCREEN_WIDTH - self.size - 15)
        self.rect.y = random.randint(-500, -50)
    
    def move(self):
        self.rect.y += speed
        if self.rect.top > SCREEN_HEIGHT:
            self.reset_position()
            self.value = random.choice([1, 2, 3])
            self.size = 25 + (self.value - 1) * 5
            self.image = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
            self.draw_coin()
            self.rect = self.image.get_rect()
            self.rect.x = random.randint(15, SCREEN_WIDTH - self.size - 15)
            self.rect.y = random.randint(-500, -50)
    
    def draw(self, surface):
        surface.blit(self.image, self.rect)


class Background:
    def __init__(self):
        bg_loaded = False
        bg_images = ["AnimatedStreet.png", "AnimatedStreet_small.png", "road.png", "background.png"]
        
        for img in bg_images:
            try:
                self.image = pygame.image.load(img)
                self.image = pygame.transform.scale(self.image, (SCREEN_WIDTH, SCREEN_HEIGHT))
                print(f"✓ Загружено изображение дороги: {img}")
                bg_loaded = True
                break
            except:
                continue
        
        if not bg_loaded:
            self.image = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            self.create_road()
            print("✓ Создана дорога")
        
        self.y1 = 0
        self.y2 = -SCREEN_HEIGHT
        self.speed = 3
    
    def create_road(self):
        self.image.fill((50, 50, 60))
        for y in range(0, SCREEN_HEIGHT, 50):
            pygame.draw.rect(self.image, (255, 255, 200), (SCREEN_WIDTH//2 - 3, y, 6, 25))
        pygame.draw.rect(self.image, DARK_GRAY, (0, 0, 30, SCREEN_HEIGHT))
        pygame.draw.rect(self.image, DARK_GRAY, (SCREEN_WIDTH-30, 0, 30, SCREEN_HEIGHT))
        pygame.draw.line(self.image, LIGHT_GRAY, (30, 0), (30, SCREEN_HEIGHT), 2)
        pygame.draw.line(self.image, LIGHT_GRAY, (SCREEN_WIDTH-30, 0), (SCREEN_WIDTH-30, SCREEN_HEIGHT), 2)
    
    def update(self):
        self.y1 += self.speed
        self.y2 += self.speed
        if self.y1 >= SCREEN_HEIGHT:
            self.y1 = -SCREEN_HEIGHT
        if self.y2 >= SCREEN_HEIGHT:
            self.y2 = -SCREEN_HEIGHT
    
    def draw(self, surface):
        surface.blit(self.image, (0, self.y1))
        surface.blit(self.image, (0, self.y2))


def draw_ui():
    stats_surface = pygame.Surface((130, 100))
    stats_surface.set_alpha(200)
    stats_surface.fill(BLACK)
    screen.blit(stats_surface, (5, 5))
    
    score_text = font_small.render(f"Score: {score}", True, GOLD)
    coins_text = font_small.render(f"Coins: {coins_collected}", True, YELLOW)
    weight_text = font_small.render(f"Weight: {total_weight}", True, ORANGE)
    level_text = font_small.render(f"Level: {level}", True, BLUE)
    
    screen.blit(score_text, (12, 10))
    screen.blit(coins_text, (12, 28))
    screen.blit(weight_text, (12, 46))
    screen.blit(level_text, (12, 64))
    
    right_panel = pygame.Surface((100, 60))
    right_panel.set_alpha(200)
    right_panel.fill(BLACK)
    screen.blit(right_panel, (SCREEN_WIDTH - 105, 5))
    
    speed_text = font_small.render(f"Speed: {int(speed)}", True, ORANGE)
    speed_rect = speed_text.get_rect()
    speed_rect.right = SCREEN_WIDTH - 10
    speed_rect.top = 10
    screen.blit(speed_text, speed_rect)
    
    pygame.draw.rect(screen, DARK_GRAY, (SCREEN_WIDTH - 100, 35, 90, 8))
    
    coins_needed = COINS_FOR_LEVEL_UP - (coins_collected % COINS_FOR_LEVEL_UP)
    if coins_needed == 0:
        coins_needed = COINS_FOR_LEVEL_UP
    progress = (coins_collected % COINS_FOR_LEVEL_UP) / COINS_FOR_LEVEL_UP * 100
    pygame.draw.rect(screen, GOLD, (SCREEN_WIDTH - 100, 35, progress * 0.9, 8))
    
    next_text = font_small.render(f"Next: {coins_needed}", True, WHITE)
    next_rect = next_text.get_rect()
    next_rect.right = SCREEN_WIDTH - 10
    next_rect.top = 48
    screen.blit(next_text, next_rect)


def show_game_over():
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    overlay.set_alpha(180)
    overlay.fill(RED)
    screen.blit(overlay, (0, 0))
    
    texts = [
        (font_large.render("GAME OVER!", True, WHITE), SCREEN_HEIGHT // 2 - 80),
        (font_medium.render(f"Score: {score}", True, GOLD), SCREEN_HEIGHT // 2 - 30),
        (font_medium.render(f"Coins: {coins_collected}", True, YELLOW), SCREEN_HEIGHT // 2),
        (font_medium.render(f"Weight: {total_weight}", True, ORANGE), SCREEN_HEIGHT // 2 + 30),
        (font_small.render(f"Level: {level}", True, WHITE), SCREEN_HEIGHT // 2 + 60),
        (font_small.render("SPACE = Restart  ESC = Quit", True, LIGHT_GRAY), SCREEN_HEIGHT // 2 + 110)
    ]
    
    for text, y_pos in texts:
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_pos))
        screen.blit(text, text_rect)
    
    pygame.display.update()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == QUIT:
                return False
            if event.type == KEYDOWN:
                if event.key == K_SPACE:
                    return True
                if event.key == K_ESCAPE:
                    return False
    return False


def reset_game():
    global speed, score, coins_collected, total_weight, level, player, enemy, coin, background, invincible_frames
    speed = INITIAL_SPEED
    score = 0
    coins_collected = 0
    total_weight = 0
    level = 1
    invincible_frames = 60
    player = Player()
    enemy = Enemy()
    coin = Coin()
    background = Background()


reset_game()
running = True
game_over = False

print("\n" + "="*40)
print("=== RACER GAME - EXTENDED ===")
print("Controls: ← → arrows to move")
print("D - DEBUG MODE")
print("ESC - exit")
print("="*40 + "\n")

while running:
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                running = False
            if event.key == K_d:
                debug_mode = not debug_mode
                print(f"Debug mode: {'ON' if debug_mode else 'OFF'}")
    
    if not game_over:
        background.update()
        player.move()
        enemy.move()
        coin.move()
        
        if invincible_frames > 0:
            invincible_frames -= 1
        
        if invincible_frames <= 0:
            if player.collision_rect.colliderect(enemy.collision_rect):
                game_over = True
                print("💥 COLLISION! Game Over!")
        
        if pygame.sprite.collide_rect(player, coin):
            coins_collected += 1
            total_weight += coin.value
            print(f"💰 Coin +{coin.value}! Total: {coins_collected} coins, {total_weight} weight")
            coin.reset_position()
            invincible_frames = 30
        
        if coins_collected > 0 and coins_collected % COINS_FOR_LEVEL_UP == 0:
            level += 1
            speed += 1.5
            print(f"★ LEVEL UP! Lvl {level}, Speed: {speed:.1f}")
            coins_collected = 0
        
        background.draw(screen)
        player.draw(screen)
        enemy.draw(screen)
        coin.draw(screen)
        draw_ui()
        
        if debug_mode:
            debug_info = font_small.render("DEBUG: Yellow=Player Red=Enemy", True, WHITE)
            screen.blit(debug_info, (10, SCREEN_HEIGHT - 20))
            fps_text = font_small.render(f"FPS: {int(clock.get_fps())}", True, WHITE)
            screen.blit(fps_text, (SCREEN_WIDTH - 65, SCREEN_HEIGHT - 20))
    
    else:
        if show_game_over():
            reset_game()
            game_over = False
        else:
            running = False
    
    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
sys.exit()