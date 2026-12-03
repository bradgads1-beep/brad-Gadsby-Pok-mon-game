import pygame, random

pygame.init()

# Set screen resolution
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400
pokemon_team = []
wild_pokemon = "brimachu"

# pokemon hp
wild_pokemon_hp = 100
player_hp = 100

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


fight_timer = 0
player_turn = True
battle_msg = "Your turn! Press 1 or click blue box"

has_clicked = False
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

        # Handle turn-based player inputs
        if fight and player_turn:
            attacked = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                has_clicked = True
                x, y = pygame.mouse.get_pos()
                print(x, y)
                if 146 <= x <= 232 and 360 <= y <= 380:
                    attacked = True
                if 294 <= x <= 342 and 360 <= y <= 380:
                    fight = False
                    wild_pokemon_hp = 100
                    player_hp = 100
                if 441 <= x <= 525 and 358 <= y <= 385:
                    pokemon_team.append(wild_pokemon)
                    
                        
                    fight = False
                    wild_pokemon_hp = 100
                    player_hp = 100
                    player_turn = True
            if event.type == pygame.KEYDOWN and event.key == pygame.K_1:
                attacked = True

            if attacked:
                wild_pokemon_hp -= 40
                player_turn = False
                fight_timer = 120  # 2 second delay before enemy attacks
                battle_msg = "You attacked! Enemy's turn..."

    keys = pygame.key.get_pressed()

    if fight:
        # Handle enemy turn after timer finishes
        if not player_turn and wild_pokemon_hp > 0:
            if fight_timer > 0:
                fight_timer -= 1
            else:
                player_hp -= 20
                player_turn = True
                battle_msg = "Enemy attacked! Your turn (Press attack)"

        # Draw the fight screen
        screen.fill(WHITE)
        fightwalls = [
            pygame.Rect(150, 200, 50, 50),
            pygame.Rect(350, 100, 50, 50)
        ]
        for fw in fightwalls:
            pygame.draw.rect(screen, BLUE, fw)
      #  draw_text(f"Wild {wild_pokemon}!", 50, 20)
        draw_text(battle_msg, 50, 20)
        draw_text("ATTACK", 141, 359)
        draw_text("RUN", 292, 359)
        draw_text("CATCH", 401, 358)

        if wild_pokemon_hp <= 0:
            fight = False
            wild_pokemon_hp = 100
            player_hp = 100
            player_turn = True

        if player_hp <= 0:
            fight = False
            wild_pokemon_hp = 100
            player_hp = 100
            player_turn = True
            player_x = 30
            player_y = 30

        draw_text(f"Your HP: {player_hp}", 45, 265)
        draw_text(f"{wild_pokemon} HP: {wild_pokemon_hp}", 45, 300)
        
        for i in pokemon_team:
            pokmeon_team_string += i + " "
        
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
                    if random.randint(1, 400) == 1:
                        wild_pokemon = random.choice(["brimachu", "brimander", "Brimsidueye", "brimtirtle"])
                        fight = True
                        player_turn = True
                        fight_timer = 0
                        battle_msg = f"Wild {wild_pokemon} appeared!"

        # Draw the background
        screen.fill(BROWN)

        # Draw the green areas
        for wall in walls:
            pygame.draw.rect(screen, GREEN, wall)

        # Draw the player
        pygame.draw.rect(screen, RED, player)

        # Display text in each corner
        draw_text("palet town", 10, 10)
       # draw_text(f"Team: {', '.join(pokemon_team)}", 10, 40)
        draw_text("route 2", 475, 360)
        if catch_timer >=0:
        draw_text(f"Caught! Team: {pokmeon_team_string}", 40,50) = None
    # Update the display
    pygame.display.flip()

    # Limit the game to 60 FPS
    clock.tick(60)

pygame.quit()
