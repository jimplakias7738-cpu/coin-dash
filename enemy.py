"""Η κλάση Enemy: εχθρός που αναπηδά στα όρια της οθόνης."""
import random
import pygame
import settings as s


class Enemy(pygame.sprite.Sprite):
    def __init__(self, avoid_rect=None):
        super().__init__()
        self.image = pygame.Surface((s.ENEMY_SIZE, s.ENEMY_SIZE), pygame.SRCALPHA)
        pygame.draw.rect(self.image, s.ENEMY_COLOR, self.image.get_rect(), border_radius=6)
        # θυμωμένα φρύδια
        pygame.draw.line(self.image, s.BLACK, (6, 10), (15, 15), 3)
        pygame.draw.line(self.image, s.BLACK, (30, 10), (21, 15), 3)
        pygame.draw.circle(self.image, s.WHITE, (12, 20), 4)
        pygame.draw.circle(self.image, s.WHITE, (24, 20), 4)

        self.rect = self.image.get_rect()
        self._random_position(avoid_rect)

        # Τυχαία ταχύτητα και κατεύθυνση
        self.vx = random.choice([-1, 1]) * random.randint(s.ENEMY_MIN_SPEED, s.ENEMY_MAX_SPEED)
        self.vy = random.choice([-1, 1]) * random.randint(s.ENEMY_MIN_SPEED, s.ENEMY_MAX_SPEED)

    def _random_position(self, avoid_rect):
        """Τοποθέτηση σε τυχαίο σημείο, μακριά από τον παίκτη."""
        while True:
            self.rect.x = random.randint(0, s.WIDTH - s.ENEMY_SIZE)
            self.rect.y = random.randint(0, s.HEIGHT - s.ENEMY_SIZE)
            if avoid_rect is None or not self.rect.colliderect(avoid_rect.inflate(250, 250)):
                break

    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy

        # Αναπήδηση στα όρια
        if self.rect.left <= 0 or self.rect.right >= s.WIDTH:
            self.vx = -self.vx
        if self.rect.top <= 0 or self.rect.bottom >= s.HEIGHT:
            self.vy = -self.vy
        self.rect.clamp_ip(pygame.Rect(0, 0, s.WIDTH, s.HEIGHT))
