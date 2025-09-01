import pygame
from pygame.locals import *
import sys
import ayarlar

pygame.init()

# Ekran boyutları
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Mini Minecraft")

clock = pygame.time.Clock()

# Renkler
WHITE = (255, 255, 255)
GREEN = (100, 200, 100)
BLUE = (50, 50, 255)
RED = (200, 50, 50)

# Yerçekimi
GRAVITY = 0.5

# Oyuncu sınıfı
class Player(pygame.sprite.Sprite):
    def __init__(self, x=100, y=500, color=BLUE, controls=None):
        super().__init__()
        self.image = pygame.Surface((40, 60))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.vel_y = 0
        self.on_ground = False
        self.controls = controls or {}

    def update(self, keys):
        dx, dy = 0, 0

        # Yatay hareket
        if self.controls.get("left") and keys[self.controls["left"]]:
            dx = -5
        if self.controls.get("right") and keys[self.controls["right"]]:
            dx = 5

        # Zıplama
        if self.controls.get("jump") and keys[self.controls["jump"]] and self.on_ground:
            self.vel_y = -10
            self.on_ground = False

        # Yerçekimi uygula
        self.vel_y += GRAVITY
        dy += self.vel_y

        # Zemin kontrolü
        if self.rect.bottom + dy >= SCREEN_HEIGHT - 50:
            dy = (SCREEN_HEIGHT - 50) - self.rect.bottom
            self.on_ground = True
            self.vel_y = 0

        # Hareket uygula
        self.rect.x += dx
        self.rect.y += dy


# Çimen zemini
ground_rect = pygame.Rect(0, SCREEN_HEIGHT - 50, SCREEN_WIDTH, 50)

def main_game():
    global screen

    running = True

    # Oyuncu kontrolleri
    p1_controls = {"left": K_a, "right": K_d, "jump": K_SPACE}
    p2_controls = {"left": K_LEFT, "right": K_RIGHT, "jump": K_UP}

    # Oyuncular
    players = [Player(200, 500, BLUE, p1_controls)]
    if ayarlar.multiplayer:
        players.append(Player(500, 500, RED, p2_controls))

    all_sprites = pygame.sprite.Group(players)

    while running:
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    return  # ESC → oyundan çık ve menüye dön
                elif event.key == K_f:
                    return  # F → ayarlar penceresine dön

        # Güncelle
        all_sprites.update(keys)

        # Çizimler
        screen.fill(WHITE)
        pygame.draw.rect(screen, GREEN, ground_rect)
        all_sprites.draw(screen)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()
