import pygame
import sys

# --- Settings ---
WIDTH, HEIGHT = 640, 480
FPS = 60
PLAYER_SPEED = 5

# --- Initialize ---
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Top-Down Template")
clock = pygame.time.Clock()

# --- Colors ---
WHITE = (255, 255, 255)
BLUE = (50, 50, 255)
RED = (255, 50, 50)

# --- Player ---
player_size = 40
player_rect = pygame.Rect(WIDTH//2, HEIGHT//2, player_size, player_size)

# --- Simple obstacles ---
obstacles = [
    pygame.Rect(200, 150, 100, 50),
    pygame.Rect(400, 300, 150, 75)
]

# --- Game Loop ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    
    # --- Input ---
    keys = pygame.key.get_pressed()
    dx = dy = 0
    if keys[pygame.K_LEFT]:
        dx = -PLAYER_SPEED
    if keys[pygame.K_RIGHT]:
        dx = PLAYER_SPEED
    if keys[pygame.K_UP]:
        dy = -PLAYER_SPEED
    if keys[pygame.K_DOWN]:
        dy = PLAYER_SPEED
    
    # --- Move Player with collision ---
    player_rect.x += dx
    for obs in obstacles:
        if player_rect.colliderect(obs):
            if dx > 0:
                player_rect.right = obs.left
            if dx < 0:
                player_rect.left = obs.right
    player_rect.y += dy
    for obs in obstacles:
        if player_rect.colliderect(obs):
            if dy > 0:
                player_rect.bottom = obs.top
            if dy < 0:
                player_rect.top = obs.bottom

    # --- Draw ---
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, player_rect)
    for obs in obstacles:
        pygame.draw.rect(screen, RED, obs)

    pygame.display.flip()
    clock.tick(FPS)
