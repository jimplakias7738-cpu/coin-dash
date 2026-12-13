"""Η κλάση Coin: αντικείμενο συλλογής που δίνει πόντους."""
import random
import pygame
import settings as s


class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        size = s.COIN_RADIUS * 2
        self.image = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.circle(self.image, s.COIN_COLOR, (s.COIN_RADIUS, s.COIN_RADIUS), s.COIN_RADIUS)
        pygame.draw.circle(self.image, (200, 160, 0), (s.COIN_RADIUS, s.COIN_RADIUS), s.COIN_RADIUS, 2)
        pygame.draw.circle(self.image, (255, 240, 150), (s.COIN_RADIUS - 3, s.COIN_RADIUS - 3), 3)

        self.rect = self.image.get_rect()
        self.rect.x = random.randint(20, s.WIDTH - size - 20)
        self.rect.y = random.randint(20, s.HEIGHT - size - 20)
