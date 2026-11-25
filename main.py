import pygame

pygame.init()

# Screen size
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Player
PLAYER_WIDTH = 40
PLAYER_HEIGHT = 60
PLAYER_SPEED = 5
JUMP_FORCE = -12

# Enemy
ENEMY_WIDTH = 40
ENEMY_HEIGHT = 40
ENEMY_SPEED = 2

# Ground
GROUND_Y = SCREEN_HEIGHT - 120

# Platforms (x, y, width, height)
PLATFORM_HEIGHT = 20
PLATFORMS = [
    pygame.Rect(200, 400, 150, PLATFORM_HEIGHT),
    pygame.Rect(420, 320, 150, PLATFORM_HEIGHT),
    pygame.Rect(600, 400, 150, PLATFORM_HEIGHT),
]

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Hercules Game")
clock = pygame.time.Clock()

# Player
player_x = 100
player_y = GROUND_Y - PLAYER_HEIGHT
velocity_y = 0
on_ground = False
is_attacking = False
attack_timer = 0

# Enemy
enemy_x = 700
enemy_y = GROUND_Y - ENEMY_HEIGHT
enemy_alive = True

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z and not is_attacking:
                is_attacking = True
                attack_timer = 15  # attack lasts 15 frames

    # Player controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT]:
        player_x += PLAYER_SPEED
    if keys[pygame.K_SPACE] and on_ground:
        velocity_y = JUMP_FORCE

    # Gravity
    velocity_y += 0.5
    player_y += velocity_y

    # Ground
    on_ground = False
    if player_y >= GROUND_Y - PLAYER_HEIGHT:
        player_y = GROUND_Y - PLAYER_HEIGHT
        velocity_y = 0
        on_ground = True

    # Platforms
    for platform in PLATFORMS:
        if (velocity_y > 0 and
                player_x + PLAYER_WIDTH > platform.x and
                player_x < platform.x + platform.width and
                player_y + PLAYER_HEIGHT >= platform.y and
                player_y + PLAYER_HEIGHT <= platform.y + PLATFORM_HEIGHT):
            player_y = platform.y - PLAYER_HEIGHT
            velocity_y = 0
            on_ground = True

    # Attack
    if is_attacking:
        attack_timer -= 1
        if attack_timer <= 0:
            is_attacking = False

    # Enemy movement
    if enemy_alive:
        enemy_x -= ENEMY_SPEED

        # Attack zone - rectangle in front of the player
        attack_rect = pygame.Rect(player_x + PLAYER_WIDTH, player_y,
                                  50, PLAYER_HEIGHT)
        enemy_rect = pygame.Rect(enemy_x, enemy_y,
                                 ENEMY_WIDTH, ENEMY_HEIGHT)

        # Hit detection
        if is_attacking and attack_rect.colliderect(enemy_rect):
            enemy_alive = False

        # Enemy reached the edge - respawn
        if enemy_x < -ENEMY_WIDTH:
            enemy_x = SCREEN_WIDTH
            enemy_alive = True

    # Draw
    screen.fill((135, 206, 235))  # sky

    pygame.draw.rect(screen, (34, 139, 34),
                     (0, GROUND_Y, SCREEN_WIDTH, SCREEN_HEIGHT))  # ground

    pygame.draw.rect(screen, (210, 180, 140),
                     (player_x, player_y, PLAYER_WIDTH, PLAYER_HEIGHT))  # player

    # Attack - yellow rectangle in front of the player
    if is_attacking:
        pygame.draw.rect(screen, (255, 255, 0),
                         (player_x + PLAYER_WIDTH, player_y, 50, PLAYER_HEIGHT))

    # Enemy
    if enemy_alive:
        pygame.draw.rect(screen, (180, 50, 50),
                         (enemy_x, enemy_y, ENEMY_WIDTH, ENEMY_HEIGHT))

    # Platforms
    for platform in PLATFORMS:
        pygame.draw.rect(screen, (139, 90, 43), platform)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
