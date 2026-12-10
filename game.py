import pygame, random

pygame.init()

# Screen resolution
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400

pokemon_team = []
wild_pokemon = "brimachu"

# Pokemon HP
wild_pokemon_hp = 100
wild_pokemon_max_hp = 100
player_hp = 100
player_max_hp = 100

# Game window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pokemon Game")

# Colours
WHITE = (255, 255, 255)
BLUE = (0, 0, 200)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)
BROWN = (137, 81, 42)
GRAY = (150, 150, 150)
DARK_GREEN = (0, 100, 0)
YELLOW = (255, 220, 80)
LIGHT_BROWN = (210, 180, 140)
LIGHT_BLUE = (150, 200, 255)
PURPLE = (130, 70, 180)

# Trainer animation images
trainer1 = pygame.image.load("image1.jpeg").convert()
trainer2 = pygame.image.load("image 2.jpeg").convert()
trainer3 = pygame.image.load("image 3.jpeg").convert()
trainer4 = pygame.image.load("image 4.jpeg").convert()

trainer1 = pygame.transform.scale(trainer1, (100, 150))
trainer2 = pygame.transform.scale(trainer2, (100, 150))
trainer3 = pygame.transform.scale(trainer3, (100, 150))
trainer4 = pygame.transform.scale(trainer4, (100, 150))

# Starter Pokemon images
brimturtle = pygame.image.load("brimturtle.jpg").convert()
brimander = pygame.image.load("brimander.jpg").convert()
brimcidueye = pygame.image.load("brimcidueye.jpg").convert()
brimachu = pygame.image.load("A899EE08-313D-49BD-B107-42B4DACF130E_4_5005_c.jpeg").convert()
brimgar = pygame.image.load("F32EC198-FB63-4F79-B84D-C6CAB1475D62_4_5005_c.jpeg").convert()

brimturtle = pygame.transform.scale(brimturtle, (80, 80))
brimander = pygame.transform.scale(brimander, (80, 80))
brimcidueye = pygame.transform.scale(brimcidueye, (80, 80))
brimachu = pygame.transform.scale(brimachu, (80, 80))
brimgar = pygame.transform.scale(brimgar, (100, 100))

# Bedroom background
bedroom_background = pygame.image.load("Screenshot_6-12-2026_151749_i.pinimg.com.jpeg").convert()
bedroom_background = pygame.transform.scale(bedroom_background, (600, 400))

# Lab background
lab_background = pygame.image.load("Screenshot_6-12-2026_144413_images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com.jpeg").convert()
lab_background = pygame.transform.scale(lab_background, (600, 400))

# Town background (replace "town_map.png" with your actual filename)
town_background = pygame.image.load("4ED87885-C800-4980-9ABE-362E895ECC9D_4_5005_c.jpeg").convert()
town_background = pygame.transform.scale(town_background, (600, 400))

route_one_background = pygame.image.load("4ED79C3E-5341-4C92-89D6-4CE47DFD632F.jpeg").convert()
route_one_background = pygame.transform.scale(route_one_background, (600, 400))

# Smaller Pokemon images for the lab desk
lab_water = pygame.transform.scale(brimturtle, (34, 34))
lab_fire = pygame.transform.scale(brimander, (34, 34))
lab_grass = pygame.transform.scale(brimcidueye, (34, 34))

# Starter variables
starter_chosen = False
choosing_starter = False
starter_pokemon = ""
professor_msg = ""

# Starter rectangles
water_starter = pygame.Rect(212, 170, 34, 34)
fire_starter = pygame.Rect(247, 170, 34, 34)
grass_starter = pygame.Rect(282, 170, 34, 34)

# Professor collision rectangle
professor = pygame.Rect(350, 110, 30, 57)

# Route 1 trainer block
route_trainer = pygame.Rect(40, 190, 24, 24)
trainer_team = [("brimachu", 100), ("brimgar", 140)]
trainer_pokemon_index = 0
trainer_battle = False
trainer_defeated = False

# Trainer animation variables
animation_timer = 0
trainer_x = 120
trainer_y = 100
animation_finished = False

# Battle variables
catch_timer = 0
fight_timer = 0
player_turn = True
battle_msg = "Your turn! Press 1 or click blue box"

has_clicked = False

# Player starting position beside the bed
player_x = 440
player_y = 310
player_size = 25
speed = 1.5

# Start inside bedroom
area = "bedroom"

# Text function
def draw_text(text, x, y, color=BLACK):
    font = pygame.font.SysFont(None, 36)
    message = font.render(text, True, color)
    screen.blit(message, (x, y))


# Route grass patches
walls = [
    pygame.Rect(0, 80, 250, 80),
    pygame.Rect(350, 120, 250, 200),
    pygame.Rect(0, 280, 250, 80),
]

# Town buildings
house1 = pygame.Rect(100, 70, 120, 100)
house2 = pygame.Rect(350, 70, 120, 100)

# Outside doors
house1_door = pygame.Rect(145, 115, 30, 55)
house2_door = pygame.Rect(395, 115, 30, 55)

# Bedroom stairs
bedroom_door = pygame.Rect(480, 110, 100, 55)

# Lab exit
lab_door = pygame.Rect(280, 380, 70, 20)

# Signs
route_sign = pygame.Rect(500, 10, 90, 40)
town_sign = pygame.Rect(10, 330, 120, 40)

# Game variables
clock = pygame.time.Clock()
running = True
won = False
fight = False

# ---------------- MAIN GAME LOOP ----------------

while running:

    # Catch message timer
    if catch_timer > 0:
        catch_timer -= 1

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # ---------------- STARTER SELECTION ----------------

        if area == "lab" and choosing_starter and not starter_chosen:

            if event.type == pygame.MOUSEBUTTONDOWN:

                x, y = pygame.mouse.get_pos()

                # Choose Brimturtle
                if 212 <= x <= 245 and 170 <= y <= 203:

                    starter_pokemon = "brimturtle"

                # Choose Brimander
                elif 247 <= x <= 280 and 170 <= y <= 203:

                    starter_pokemon = "brimander"

                # Choose Brimcidueye
                elif 282 <= x <= 315 and 170 <= y <= 203:

                    starter_pokemon = "brimcidueye"

                # Add starter to team
                if starter_pokemon != "":

                    pokemon_team.append(starter_pokemon)

                    starter_chosen = True
                    choosing_starter = False

                    professor_msg = f"You chose {starter_pokemon}!"

        # BATTLE INPUTS

        if fight and player_turn and animation_finished:

            attacked = False

            if fight_timer > 0:
                fight_timer -= 1

            if event.type == pygame.MOUSEBUTTONDOWN:

                has_clicked = True
                x, y = pygame.mouse.get_pos()

                print(x, y)

                # Attack
                if 141 <= x <= 240 and 355 <= y <= 385:

                    attacked = True

                # Run
                if 292 <= x <= 350 and 355 <= y <= 385:

                    if trainer_battle:
                        battle_msg = "Can't run from a trainer!"
                    else:
                        fight = False
                        wild_pokemon_hp = wild_pokemon_max_hp
                        player_hp = player_max_hp

                # Catch
                if 401 <= x <= 525 and 355 <= y <= 385:

                    if trainer_battle:
                        battle_msg = "Can't catch trainer Pokemon!"
                    else:
                        pokemon_team.append(wild_pokemon)

                        catch_timer = 300

                        fight = False
                        wild_pokemon_hp = wild_pokemon_max_hp
                        player_hp = player_max_hp
                        player_turn = True

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_1:
                    attacked = True

            if attacked:

                wild_pokemon_hp = max(0, wild_pokemon_hp - 40)

                player_turn = False
                fight_timer = 120

                battle_msg = "You attacked! Enemy's turn..."

    keys = pygame.key.get_pressed()

    # BATTLE

    if fight:

        # Enemy turn
        if not player_turn and wild_pokemon_hp > 0:

            if fight_timer > 0:

                fight_timer -= 1

            else:

                player_hp = max(0, player_hp - 20)
                player_turn = True

                battle_msg = "Enemy attacked! Your turn"

        # Battle background
        screen.fill(WHITE)

        # Wild / Trainer Pokemon images
        if wild_pokemon == "brimturtle":

            screen.blit(brimturtle, (350, 80))

        elif wild_pokemon == "brimander":

            screen.blit(brimander, (350, 80))

        elif wild_pokemon == "brimcidueye":

            screen.blit(brimcidueye, (350, 80))

        elif wild_pokemon == "brimachu":
            screen.blit(brimachu, (350, 80))

        elif wild_pokemon == "brimgar":
            screen.blit(brimgar, (340, 70))

        else:

            pygame.draw.rect(screen, BLUE, (350, 100, 50, 50))

        # Your starter Pokemon
        if starter_pokemon == "brimturtle":

            screen.blit(brimturtle, (150, 170))

        elif starter_pokemon == "brimander":

            screen.blit(brimander, (150, 170))

        elif starter_pokemon == "brimcidueye":

            screen.blit(brimcidueye, (150, 170))

        # TRAINER ANIMATION

        if not animation_finished:

            animation_timer += 1

            if animation_timer <= 20:

                screen.blit(trainer1, (trainer_x, trainer_y))

            elif animation_timer <= 40:

                screen.blit(trainer2, (trainer_x, trainer_y))

            elif animation_timer <= 60:

                screen.blit(trainer3, (trainer_x, trainer_y))

            elif animation_timer <= 80:

                screen.blit(trainer4, (trainer_x, trainer_y))

            else:

                trainer_x -= 5

                screen.blit(trainer4, (trainer_x, trainer_y))

                if trainer_x <= -100:

                    animation_finished = True

        # Battle text
        draw_text(battle_msg, 50, 20)

        # Battle buttons
        if animation_finished:

            draw_text("ATTACK", 141, 359)
            draw_text("RUN", 292, 359)
            draw_text("CATCH", 401, 358)

        # Enemy Pokemon fainted
        if wild_pokemon_hp <= 0:

            if trainer_battle and trainer_pokemon_index + 1 < len(trainer_team):

                trainer_pokemon_index += 1
                wild_pokemon, wild_pokemon_max_hp = trainer_team[trainer_pokemon_index]
                wild_pokemon_hp = wild_pokemon_max_hp
                player_turn = True
                fight_timer = 0
                battle_msg = f"Trainer sent out {wild_pokemon}!"

            else:

                if trainer_battle:
                    trainer_defeated = True

                fight = False
                trainer_battle = False
                wild_pokemon_hp = wild_pokemon_max_hp
                player_hp = player_max_hp
                player_turn = True

        # Player Pokemon fainted
        if player_hp <= 0:

            fight = False
            trainer_battle = False
            wild_pokemon_hp = wild_pokemon_max_hp
            player_hp = player_max_hp
            player_turn = True

            player_x = 30
            player_y = 30

        # Health bars
        player_ratio = max(0, min(player_hp / player_max_hp, 1))
        enemy_ratio = max(0, min(wild_pokemon_hp / wild_pokemon_max_hp, 1))

        player_bar_color = GREEN if player_ratio > 0.5 else (YELLOW if player_ratio > 0.2 else RED)
        enemy_bar_color = GREEN if enemy_ratio > 0.5 else (YELLOW if enemy_ratio > 0.2 else RED)

        # Player HP bar
        pygame.draw.rect(screen, GRAY, (45, 245, 160, 16))
        pygame.draw.rect(screen, player_bar_color, (45, 245, int(160 * player_ratio), 16))
        pygame.draw.rect(screen, BLACK, (45, 245, 160, 16), 2)

        # Enemy HP bar
        pygame.draw.rect(screen, GRAY, (330, 185, 160, 16))
        pygame.draw.rect(screen, enemy_bar_color, (330, 185, int(160 * enemy_ratio), 16))
        pygame.draw.rect(screen, BLACK, (330, 185, 160, 16), 2)

        # Pokemon HP text
        draw_text(f"Your HP: {player_hp}/{player_max_hp}", 45, 265)
        draw_text(f"{wild_pokemon} HP: {wild_pokemon_hp}/{wild_pokemon_max_hp}", 330, 205)

    # ---------------- WORLD ----------------

    else:

        # Move player
        if not won:

            if keys[pygame.K_LEFT]:
                player_x -= speed

            if keys[pygame.K_RIGHT]:
                player_x += speed

            if keys[pygame.K_UP]:
                player_y -= speed

            if keys[pygame.K_DOWN]:
                player_y += speed

        # Keep player inside screen
        player_x = max(0, min(player_x, SCREEN_WIDTH - player_size))
        player_y = max(0, min(player_y, SCREEN_HEIGHT - player_size))

        # Player rectangle
        player = pygame.Rect(
            player_x,
            player_y,
            player_size,
            player_size
        )

        # ---------------- BEDROOM ----------------

        if area == "bedroom":

            # Draw bedroom photo
            screen.blit(bedroom_background, (0, 0))

            # Walk onto the stairs to enter town
            if player.colliderect(bedroom_door):

                area = "town"

                player_x = 148
                player_y = 145

        # ---------------- ROUTE 1 ----------------

        elif area == "route":

            screen.blit(route_one_background, (0, 0))

            # Town sign
            pygame.draw.rect(screen, WHITE, route_sign)
            pygame.draw.rect(screen, BLACK, route_sign, 2)

            draw_text("TOWN", 510, 17, BLACK)

            # Trainer block at the end of Route 1
            pygame.draw.rect(screen, PURPLE, route_trainer)
            pygame.draw.rect(screen, BLACK, route_trainer, 2)

            if player.colliderect(route_trainer):

                player_x = max(0, min(player_x, SCREEN_WIDTH - player_size))

                if starter_chosen and not trainer_defeated:

                    trainer_battle = True
                    trainer_pokemon_index = 0
                    wild_pokemon, wild_pokemon_max_hp = trainer_team[0]
                    wild_pokemon_hp = wild_pokemon_max_hp
                    player_hp = player_max_hp
                    fight = True
                    player_turn = True
                    fight_timer = 0
                    battle_msg = f"Brim Bronze Grunt sent out {wild_pokemon}!"

                    animation_timer = 0
                    trainer_x = 120
                    animation_finished = False

            # Enter town
            elif player.colliderect(route_sign):

                area = "town"

                player_x = 30
                player_y = 30

            # Wild Pokemon encounters
            elif starter_chosen:

                for wall in walls:

                    if player.colliderect(wall):

                        if random.randint(1, 500) == 1:

                            trainer_battle = False
                            wild_pokemon_max_hp = 100
                            wild_pokemon_hp = 100
                            player_hp = player_max_hp

                            wild_pokemon = random.choice([
                                "brimachu",
                                "brimander",
                                "brimcidueye",
                                "brimturtle"
                            ])

                            fight = True
                            player_turn = True
                            fight_timer = 0

                            battle_msg = f"Wild {wild_pokemon} appeared!"

                            # Restart trainer animation
                            animation_timer = 0
                            trainer_x = 120
                            animation_finished = False

            draw_text("Route 1", 10, 10)

        # PALET TOWN

        elif area == "town":

            player_size = 9
            screen.blit(town_background, (0, 0))

            # Town buildings (solid walls so player can't walk through them)
            house1 = pygame.Rect(120, 72, 102, 48)    # Top-left red house
            house2 = pygame.Rect(342, 72, 102, 48)    # Top-right blue house
            lab_building = pygame.Rect(282, 132, 198, 64) # Large brown lab building

            # Outside doors (triggers to enter buildings)
            house1_door = pygame.Rect(142, 112, 22, 12)   # Red house door
            house2_door = pygame.Rect(364, 112, 22, 12)   # Blue house door
           # lab_door_outside = pygame.Rect(350, 188, 22, 12) # Lab door

            # Signs
            town_sign = pygame.Rect(210, 10, 100, 30)      # Wooden sign bottom-left
            flower_sign = pygame.Rect(102, 180, 22, 16)   # Small gray sign by flowers

            # Water, trees, and fence boundaries (optional solid walls)
            town_walls = [
                house1,
                house2,
                lab_building,
                pygame.Rect(0, 0, 600, 35),       # Top tree line
                pygame.Rect(0, 0, 55, 400),       # Left tree line
                pygame.Rect(545, 0, 55, 400),     # Right tree line
                pygame.Rect(0, 260, 165, 140),    # Bottom-left water
                pygame.Rect(245, 260, 355, 140),  # Bottom-right water & island
                pygame.Rect(245, 198, 225, 12),   # White fence below lab
            ]

            screen.blit(town_background, (0, 0))

            # Check door transitions
            player_rect = pygame.Rect(player_x, player_y, player_size, player_size)

            if player_rect.colliderect(house1_door):
                area = "bedroom"
                player_x, player_y = 480, 170  # Spawn near bedroom stairs

           # elif player_rect.colliderect(lab_door_outside):
             #   area = "lab"
                #player_x, player_y = 300, 340  # Spawn near lab exit

            draw_text("LAB", 370, 55, BLACK)

            # Route sign
            pygame.draw.rect(screen, WHITE, town_sign)
            pygame.draw.rect(screen, BLACK, town_sign, 2)

            draw_text("palet town", 15, 335, WHITE)

            # Enter bedroom
            if player.colliderect(house1_door):

                area = "bedroom"

                # Spawn beside the stairs
                player_x = 500
                player_y = 200
                player_size = 25

            # Enter lab
            elif player.colliderect(house2_door):

                area = "lab"
                player_size = 25
                player_x = 300
                player_y = 335

                professor_msg = ""

            # Enter route
            elif player.colliderect(town_sign):

                if starter_chosen:

                    area = "route"
                    player_size = 9
                    player_x = 520
                    player_y = 90

                else:

                    draw_text("Get your starter first!", 150, 315)

            draw_text("route 1", 220, 10)

        # ---------------- POKEMON LAB ----------------

        elif area == "lab":

            # Lab background photo
            screen.blit(lab_background, (0, 0))

            # Water starter
            if starter_pokemon != "brimturtle":

                screen.blit(lab_water, (212, 170))

            # Fire starter
            if starter_pokemon != "brimander":

                screen.blit(lab_fire, (247, 170))

            # Grass starter
            if starter_pokemon != "brimcidueye":

                screen.blit(lab_grass, (282, 170))

            # Professor body
            pygame.draw.rect(
                screen, WHITE, (350, 127, 30, 40)
            )

            # Professor head
            pygame.draw.circle(screen, LIGHT_BROWN, (365, 122), 12)

            # Talk to professor
            if player.colliderect(professor):

                if not starter_chosen:

                    choosing_starter = True

                    professor_msg = "Choose your starter Pokemon!"

                else:

                    if professor_msg == "":

                        professor_msg = "Good luck on your adventure!"

            # Highlight starter Pokemon
            if choosing_starter and not starter_chosen:

                pygame.draw.rect(screen, YELLOW, water_starter, 3)
                pygame.draw.rect(screen, YELLOW, fire_starter, 3)
                pygame.draw.rect(screen, YELLOW, grass_starter, 3)

            # Professor dialogue box
            if professor_msg != "":

                pygame.draw.rect(
                    screen, WHITE, (10, 285, 580, 65)
                )

                pygame.draw.rect(
                    screen, BLACK, (10, 285, 580, 65), 3
                )

                draw_text(professor_msg, 25, 295)

                if choosing_starter:

                    draw_text("Click a Pokemon to choose it.", 25, 320)

            # Invisible lab exit
            if player.colliderect(lab_door):

                area = "town"

                player_x = 398
                player_y = 180

                choosing_starter = False
                professor_msg = ""

        # Update player rectangle after teleporting
        player = pygame.Rect(
            player_x,
            player_y,
            player_size,
            player_size
        )

        # Draw player
        pygame.draw.rect(screen, RED, player)

        # Caught Pokemon message
        if catch_timer > 0:

            draw_text(
                f"Caught! Team: {', '.join(pokemon_team)}",
                40,
                50)

    # Update display
    pygame.display.flip()

    # Limit game to 60 FPS
    clock.tick(60)

pygame.quit()