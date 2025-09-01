import pygame
import sys
import mini_minecraft

pygame.init()

# Ekran boyutları
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 400
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Ayarlar Menüsü")

clock = pygame.time.Clock()

# Renkler
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
GREEN = (100, 200, 100)

# Global multiplayer değişkeni
multiplayer = False

# Buton sınıfı
class Button:
    def __init__(self, text, x, y, w, h, action=None):
        self.rect = pygame.Rect(x, y, w, h)
        self.color = GRAY
        self.text = text
        self.action = action
        self.font = pygame.font.SysFont(None, 32)

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect, border_radius=8)
        text_surf = self.font.render(self.text, True, BLACK)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def click(self):
        if self.action:
            self.action()

def toggle_multiplayer():
    global multiplayer
    multiplayer = not multiplayer

def start_game():
    mini_minecraft.main_game()

def quit_game():
    pygame.quit()
    sys.exit()

def main_menu():
    global multiplayer

    # Butonlar
    start_button = Button("Oyunu Başlat", 150, 100, 200, 50, start_game)
    multiplayer_button = Button("Multiplayer: Kapalı", 150, 180, 200, 50, toggle_multiplayer)
    quit_button = Button("Çıkış", 150, 260, 200, 50, quit_game)

    buttons = [start_button, multiplayer_button, quit_button]

    running = True
    while running:
        screen.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for button in buttons:
                    if button.rect.collidepoint(event.pos):
                        button.click()

        # Multiplayer butonunun metnini güncelle
        multiplayer_button.text = "Multiplayer: Açık" if multiplayer else "Multiplayer: Kapalı"

        # Çizimler
        for button in buttons:
            button.draw(screen)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main_menu()
