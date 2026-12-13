"""Η κλάση Game: κύριος βρόχος, διαχείριση συμβάντων, συγκρούσεων και καταστάσεων."""
import sys
import pygame
import settings as s
from player import Player
from enemy import Enemy
from collectible import Coin

# Καταστάσεις παιχνιδιού
PLAYING, PAUSED, WON, LOST = "playing", "paused", "won", "lost"


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((s.WIDTH, s.HEIGHT))
        pygame.display.set_caption(s.TITLE)
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 32)
        self.big_font = pygame.font.SysFont(None, 72)
        self.best_score = 0
        self.reset()

    def reset(self):
        """Αρχικοποίηση (ή επανεκκίνηση) ενός γύρου."""
        self.state = PLAYING
        self.score = 0
        self.player = Player(s.WIDTH // 2, s.HEIGHT // 2)
        # Ομάδες sprites: δομές δεδομένων για εύκολη διαχείριση/συγκρούσεις
        self.coins = pygame.sprite.Group([Coin() for _ in range(s.NUM_COINS)])
        self.enemies = pygame.sprite.Group(
            [Enemy(self.player.rect) for _ in range(s.NUM_ENEMIES)]
        )
        self.all_sprites = pygame.sprite.Group(self.player, *self.coins, *self.enemies)

    # ---------- Συμβάντα ----------
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.quit()
                elif event.key == pygame.K_p and self.state in (PLAYING, PAUSED):
                    self.state = PAUSED if self.state == PLAYING else PLAYING
                elif event.key == pygame.K_r and self.state in (WON, LOST):
                    self.reset()

    # ---------- Λογική ----------
    def update(self):
        if self.state != PLAYING:
            return

        self.player.update()
        self.enemies.update()

        # Σύγκρουση παίκτη - νομισμάτων (dokill=True: το νόμισμα χάνεται)
        collected = pygame.sprite.spritecollide(self.player, self.coins, True)
        for coin in collected:
            self.all_sprites.remove(coin)
            self.score += s.COIN_VALUE
            new_coin = Coin()
            self.coins.add(new_coin)
            self.all_sprites.add(new_coin)

        # Σύγκρουση παίκτη - εχθρών
        if pygame.sprite.spritecollide(self.player, self.enemies, False):
            self.player.hit()

        # Συνθήκες νίκης / ήττας
        if self.score >= s.WIN_SCORE:
            self.state = WON
        elif self.player.lives <= 0:
            self.state = LOST
        self.best_score = max(self.best_score, self.score)

    # ---------- Σχεδίαση ----------
    def draw_text(self, text, font, color, center=None, topleft=None, topright=None):
        surf = font.render(text, True, color)
        rect = surf.get_rect()
        if center:
            rect.center = center
        if topleft:
            rect.topleft = topleft
        if topright:
            rect.topright = topright
        self.screen.blit(surf, rect)

    def draw_background(self):
        self.screen.fill(s.BG_COLOR)
        for x in range(0, s.WIDTH, 50):
            pygame.draw.line(self.screen, s.GRID_COLOR, (x, 0), (x, s.HEIGHT))
        for y in range(0, s.HEIGHT, 50):
            pygame.draw.line(self.screen, s.GRID_COLOR, (0, y), (s.WIDTH, y))

    def draw_hud(self):
        self.draw_text(f"Score: {self.score}/{s.WIN_SCORE}", self.font, s.WHITE, topleft=(15, 10))
        self.draw_text(f"Best: {self.best_score}", self.font, s.COIN_COLOR, topleft=(15, 40))
        self.draw_text(f"Lives: {self.player.lives}", self.font, s.ENEMY_COLOR, topright=(s.WIDTH - 15, 10))

    def draw_overlay(self, title, color, subtitle):
        overlay = pygame.Surface((s.WIDTH, s.HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        self.screen.blit(overlay, (0, 0))
        self.draw_text(title, self.big_font, color, center=(s.WIDTH // 2, s.HEIGHT // 2 - 30))
        self.draw_text(subtitle, self.font, s.WHITE, center=(s.WIDTH // 2, s.HEIGHT // 2 + 35))

    def draw(self):
        self.draw_background()
        self.all_sprites.draw(self.screen)
        self.draw_hud()
        if self.state == PAUSED:
            self.draw_overlay("PAUSED", s.WHITE, "Press P to resume")
        elif self.state == WON:
            self.draw_overlay("YOU WIN!", s.WIN_COLOR, f"Final score: {self.score}  |  R = restart, ESC = quit")
        elif self.state == LOST:
            self.draw_overlay("GAME OVER", s.LOSE_COLOR, f"Final score: {self.score}  |  R = restart, ESC = quit")
        pygame.display.flip()

    # ---------- Κύριος βρόχος ----------
    def run(self):
        while True:
            self.clock.tick(s.FPS)
            self.handle_events()
            self.update()
            self.draw()

    @staticmethod
    def quit():
        pygame.quit()
        sys.exit()
