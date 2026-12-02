import pygame, random

pygame.init()

# Set screen resolution
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400

# Create the game window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Simple Maze Game")

# Set up colours
WHITE = (255, 255, 255)
BLUE = (0, 0, 200)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)
BROWN = (137, 81, 42)

# Set up the player
player_x = 30
player_y = 30
player_size = 25
speed = 1.5

# Text function
def draw_text(text, x, y, color=BLACK):
    font = pygame.font.SysFont(None, 36)
    message = font.render(text, True, color)
    screen.blit(message, (x, y))

# Create the grass patches / walls
walls = [
    pygame.Rect(0, 80, 250, 80),
    pygame.Rect(350, 120, 250, 200),
    pygame.Rect(0, 280, 250, 80),
]

# Set up the game
clock = pygame.time.Clock()
running = True
won = False
fight = False

# Main game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if fight:
        # Draw the fight screen
        screen.fill(WHITE)
        fightwalls = [
            pygame.Rect(150, 200, 50, 50),
            pygame.Rect(350, 100, 50, 50)
        ]
        for fw in fightwalls:
            pygame.draw.rect(screen, BLUE, fw)
        #draw_text("A wild encounter! (Press SPACE to flee)", 50, 20)

        #if keys[pygame.K_SPACE]:
            #fight = False

    else:
        if not won:
            # Move player
            if keys[pygame.K_LEFT]:
                player_x -= speed
            if keys[pygame.K_RIGHT]:
                player_x += speed
            if keys[pygame.K_UP]:
                player_y -= speed
            if keys[pygame.K_DOWN]:
                player_y += speed

            # Keep the player inside the screen
            player_x = max(0, min(player_x, SCREEN_WIDTH - player_size))
            player_y = max(0, min(player_y, SCREEN_HEIGHT - player_size))

            # Update the player rectangle
            player = pygame.Rect(player_x, player_y, player_size, player_size)

            # Check for random encounters in the green areas
            for wall in walls:
                if player.colliderect(wall):
                    if random.randint(1, 600) == 1: 
                        fight = True

        # Draw the background
        screen.fill(BROWN)

        # Draw the green areas
        for wall in walls:
            pygame.draw.rect(screen, GREEN, wall)

        # Draw the player
        pygame.draw.rect(screen, RED, player)

        # Display text in each corner
        draw_text("palet town", 10, 10)
        draw_text("route 2", 475, 360)

        # Display the winning message
        if won:
            draw_text("YOU WIN!", 220, 180)

    # Update the display
    pygame.display.flip()

    # Limit the game to 60 FPS
    clock.tick(60)

pygame.quit()
