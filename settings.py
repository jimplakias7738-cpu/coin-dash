"""Ρυθμίσεις (σταθερές) του παιχνιδιού Coin Dash."""

WIDTH, HEIGHT = 800, 600
FPS = 60
TITLE = "Coin Dash"

# Χρώματα (R, G, B)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BG_COLOR = (25, 30, 50)
GRID_COLOR = (35, 42, 70)
PLAYER_COLOR = (80, 200, 120)
ENEMY_COLOR = (220, 70, 70)
COIN_COLOR = (255, 215, 0)
WIN_COLOR = (120, 230, 140)
LOSE_COLOR = (240, 100, 100)

# Παίκτης
PLAYER_SIZE = 40
PLAYER_SPEED = 5
START_LIVES = 3
INVINCIBLE_MS = 1500   # χρόνος προστασίας μετά από χτύπημα

# Νομίσματα
COIN_RADIUS = 12
COIN_VALUE = 10
NUM_COINS = 5

# Εχθροί
ENEMY_SIZE = 36
NUM_ENEMIES = 4
ENEMY_MIN_SPEED = 2
ENEMY_MAX_SPEED = 4

# Κανόνες νίκης
WIN_SCORE = 100
