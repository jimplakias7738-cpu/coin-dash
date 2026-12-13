"""Η κλάση Player: ο χαρακτήρας που ελέγχει ο παίκτης."""
import pygame
import settings as s


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((s.PLAYER_SIZE, s.PLAYER_SIZE), pygame.SRCALPHA)
        pygame.draw.rect(self.image, s.PLAYER_COLOR, self.image.get_rect(), border_radius=10)
        # "μάτια" για να φαίνεται σαν χαρακτήρας
        pygame.draw.circle(self.image, s.WHITE, (13, 15), 5)
        pygame.draw.circle(self.image, s.WHITE, (27, 15), 5)
        pygame.draw.circle(self.image, s.BLACK, (14, 15), 2)
        pygame.draw.circle(self.image, s.BLACK, (28, 15), 2)

        self.rect = self.image.get_rect(center=(x, y))
        self.speed = s.PLAYER_SPEED
        self.lives = s.START_LIVES
        self.invincible_until = 0

    def is_invincible(self):
        return pygame.time.get_ticks() < self.invincible_until

    def hit(self):
        """Καλείται όταν ο παίκτης χτυπά εχθρό. Χάνει μία ζωή."""
        if not self.is_invincible():
            self.lives -= 1
            self.invincible_until = pygame.time.get_ticks() + s.INVINCIBLE_MS

    def update(self):
        """Κίνηση με βέλη ή WASD, και περιορισμός μέσα στην οθόνη."""
        keys = pygame.key.get_pressed()
        dx = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])
        dy = (keys[pygame.K_DOWN] or keys[pygame.K_s]) - (keys[pygame.K_UP] or keys[pygame.K_w])

        # Κανονικοποίηση ώστε η διαγώνια κίνηση να μην είναι πιο γρήγορη
        if dx and dy:
            dx *= 0.7071
            dy *= 0.7071

        self.rect.x += round(dx * self.speed)
        self.rect.y += round(dy * self.speed)
        self.rect.clamp_ip(pygame.Rect(0, 0, s.WIDTH, s.HEIGHT))

        # Αναβοσβήσιμο όσο ο παίκτης είναι "άτρωτος"
        if self.is_invincible() and (pygame.time.get_ticks() // 100) % 2 == 0:
            self.image.set_alpha(80)
        else:
            self.image.set_alpha(255)
