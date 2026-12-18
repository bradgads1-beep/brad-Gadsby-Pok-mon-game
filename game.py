import pygame, random

pygame.init()

# Screen resolution
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400

pokemon_team = []
team_count = 0
switch_timer = 0
catch_animation = 0
next_pokemon = 0
player_slide = 0
ball_x = 190
ball_y = 210
battle_end = False
team_lost = False
enemy_faint = 0
player_faint = 0
team_hp = []
active_pokemon = 0
trainer_battle = False
grunt_team = ["brimgar", "brimachu"]
enemy_index = 0
grunt_defeated = False
grunt = pygame.Rect(174, 123, 12, 14)
cave_entrance = pygame.Rect(176, 112, 9, 15)
cave_guard = pygame.Rect(168, 110, 25, 33)
cave_back = pygame.Rect(90, 170, 20, 60)
cave_exit = pygame.Rect(505, 170, 20, 60)
town2_exit = pygame.Rect(0, 170, 20, 60)
secret_door = pygame.Rect(390, 325, 20, 20)       # Bottom house door in town 2
secret_entrance = pygame.Rect(215, 250, 25, 25)  # Lever house entrance in town 2
lever_word = ""
lever_message = False
lever_house = False
brimmingno_unlocked = False
brimmingno_claimed = False
secret_exit = pygame.Rect(270, 355, 60, 35)       # Exit back to town 2
world_msg = ""
world_timer = 0
wild_pokemon = "brimachu"
yoyoyoyo = 0
LOCATIONS = {
    "bedroom": ("bedroom", 440, 310, 25),
    "town": ("town", 200, 160, 9),
    "pallet town": ("town", 200, 160, 9),
    "lab": ("lab", 300, 335, 25),
    "route": ("route", 520, 90, 9),
    "route 1": ("route", 520, 90, 9),
    "cave": ("cave", 150, 195, 25),
    "town2": ("town2", 200, 200, 9),
    "brimilton": ("town2", 200, 200, 9),
    "secret": ("secret", 270, 300, 25),
    "lever": ("secret", 270, 300, 25),
}


def teleport_to(name):
    global area, player_x, player_y, player_size, lever_house, lever_message, lever_word, world_msg, world_timer
    key = name.strip().lower()
    if key not in LOCATIONS:
        world_msg = f"Unknown place: {name}"
        world_timer = 180
        return

    new_area, x, y, size = LOCATIONS[key]
    area = new_area
    player_x = x
    player_y = y
    player_size = size
    lever_house = key == "lever"
    lever_message = False
    lever_word = ""
    world_msg = f"Teleported to {key}!"
    world_timer = 180


# Pokemon HP
wild_pokemon_hp = 100
player_hp = 100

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
brimachu = pygame.image.load("brimachu.jpeg").convert()
pokeball = pygame.image.load("08FB10F6-D8F0-4D64-B992-7EBADB049579.jpeg").convert()
pokeball = pygame.transform.scale(pokeball, (24, 24))
brimgar = pygame.image.load("brimgar.jpeg").convert()

brimgar = pygame.transform.scale(brimgar, (80, 80))
brimturtle = pygame.transform.scale(brimturtle, (80, 80))
brimander = pygame.transform.scale(brimander, (80, 80))
brimcidueye = pygame.transform.scale(brimcidueye, (80, 80))
brimachu = pygame.transform.scale(brimachu, (80, 80))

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

# New cave and town photos
cave_background = pygame.image.load("cave.jpeg").convert()
cave_background = pygame.transform.scale(cave_background, (600, 400))
town2_background = pygame.image.load("town2.png").convert()
town2_background = pygame.transform.scale(town2_background, (600, 400))
brimkip = pygame.image.load("brimkip.jpeg").convert()
brimkip = pygame.transform.scale(brimkip, (80, 80))
brimshrew = pygame.image.load("brimshrew.jpeg").convert()
brimshrew = pygame.transform.scale(brimshrew, (80, 80))

secret_photo = pygame.image.load("C65C799F-9DF6-4E0E-A56D-C577CFCFA729.jpeg").convert()
secret_photo = pygame.transform.scale(secret_photo, (120, 120))
brimmingno = pygame.transform.scale(secret_photo, (80, 80))
lever_background = pygame.image.load("lever.jpeg").convert()
lever_background = pygame.transform.scale(lever_background, (600, 400))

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
yoyoyoyo = 1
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
teleport_mode = False
teleport_input = ""

# ---------------- MAIN GAME LOOP ----------------

while running:

    if world_timer > 0:
        world_timer -= 1

    # Catch message timer
    if catch_timer > 0:
        catch_timer -= 1

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Teleport text box input
        if not fight and event.type == pygame.KEYDOWN:
            if teleport_mode:
                if event.key == pygame.K_RETURN:
                    teleport_to(teleport_input)
                    teleport_input = ""
                    teleport_mode = False
                elif event.key == pygame.K_ESCAPE:
                    teleport_input = ""
                    teleport_mode = False
                elif event.key == pygame.K_BACKSPACE:
                    teleport_input = teleport_input[:-1]
                elif event.unicode and event.unicode.isprintable():
                    teleport_input += event.unicode
                continue
            elif event.key == pygame.K_t:
                teleport_mode = True
                teleport_input = ""
                continue

        # Secret lever word
        if area == "secret" and lever_house and event.type == pygame.KEYDOWN:
            if lever_message:
                if event.key == pygame.K_SPACE:
                    lever_message = False
                    lever_word = ""
            elif event.unicode and event.unicode.isalpha():
                lever_word += event.unicode.lower()
                lever_word = lever_word[-5:]
                if lever_word == "lever":
                    brimmingno_unlocked = True
                    lever_message = True
                    lever_word = ""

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
                    team_hp.append(100)
                    team_count += 1

                    starter_chosen = True
                    choosing_starter = False

                    professor_msg = f"You chose {starter_pokemon}!"

        # Continue after fainting or the end of a battle
        if fight and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if battle_end:
                    fight = False
                    battle_end = False
                    catch_animation = 0
                    switch_timer = 0
                    player_slide = 0
                    if team_lost:
                        for i in range(team_count):
                            team_hp[i] = 100
                        area = "town"
                        player_x, player_y = 398, 180
                        team_lost = False
                    enemy_faint = 0
                    player_faint = 0
                elif enemy_faint >= 80:
                    if trainer_battle and enemy_index == 0:
                        enemy_index = 1
                        wild_pokemon = grunt_team[1]
                        wild_pokemon_hp = 100
                        enemy_faint = 0
                        player_turn = True
                        battle_msg = "Grunt sent out Brimachu!"
                    else:
                        battle_end = True
                        if trainer_battle:
                            grunt_defeated = True
                            battle_msg = "You defeated the grunt!"
                        else:
                            battle_msg = "You won the wild battle!"
                elif player_faint >= 80:
                    for i in range(team_count):
                        if team_hp[i] > 0:
                            active_pokemon = i
                            player_faint = 0
                            player_turn = True
                            player_slide = 80
                            switch_timer = 41
                            forced_switch = True
                            next_pokemon = i
                            battle_msg = f"Go, {pokemon_team[i]}!"
                            break
                    else:
                        battle_end = True
                        team_lost = True
                        battle_msg = "Your team fainted!"

        # BATTLE INPUTS
        if fight and player_turn and animation_finished and not battle_end and enemy_faint == 0 and player_faint == 0 and switch_timer == 0 and catch_animation == 0:
            action = ""
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    action = "attack"
                elif event.key == pygame.K_2:
                    action = "run"
                elif event.key == pygame.K_3:
                    action = "catch"
                elif event.key == pygame.K_4:
                    action = "switch"
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                if 350 <= y <= 390:
                    if 10 <= x <= 140:
                        action = "attack"
                    elif 155 <= x <= 285:
                        action = "run"
                    elif 300 <= x <= 430:
                        action = "catch"
                    elif 445 <= x <= 590:
                        action = "switch"
            if action == "attack":
                wild_pokemon_hp -= 40
                if wild_pokemon_hp < 0:
                    wild_pokemon_hp = 0
                player_turn = False
                fight_timer = 60
                battle_msg = "You attacked!"
            elif action == "run":
                if trainer_battle:
                    battle_msg = "You cannot run from a trainer!"
                else:
                    battle_end = True
                    battle_msg = "You got away safely!"
            elif action == "catch":
                if trainer_battle:
                    battle_msg = "You cannot catch that Pokemon!"
                else:
                    catch_animation = 1
                    battle_msg = "You threw a Pokeball!"
            elif action == "switch":
                switched = False
                for i in range(team_count):
                    if i > active_pokemon and team_hp[i] > 0:
                        next_pokemon = i
                        switched = True
                        break
                if not switched:
                    for i in range(team_count):
                        if i < active_pokemon and team_hp[i] > 0:
                            next_pokemon = i
                            switched = True
                            break
                if switched:
                    battle_msg = "Come back!"
                    switch_timer = 1
                    forced_switch = False
                else:
                    battle_msg = "No other Pokemon available!"

    keys = pygame.key.get_pressed()

    if fight:
        if not battle_end:
            if catch_animation > 0:
                catch_animation += 1
                if catch_animation <= 40:
                    ball_x = 190 + catch_animation * 5
                    ball_y = 210 - catch_animation * 2
                elif catch_animation <= 160:
                    ball_x = 390
                    ball_y = 145
                    if 55 <= catch_animation <= 65 or 90 <= catch_animation <= 100 or 125 <= catch_animation <= 135:
                        ball_x = 384
                    elif 66 <= catch_animation <= 75 or 101 <= catch_animation <= 110 or 136 <= catch_animation <= 145:
                        ball_x = 396
                    battle_msg = "..."
                else:
                    pokemon_team.append(wild_pokemon)
                    team_hp.append(100)
                    team_count += 1
                    battle_end = True
                    battle_msg = f"Caught {wild_pokemon}!"
            elif switch_timer > 0:
                switch_timer += 1
                if switch_timer <= 40:
                    player_slide = switch_timer * 2
                elif switch_timer == 41:
                    active_pokemon = next_pokemon
                    player_slide = 80
                    battle_msg = f"Go, {pokemon_team[active_pokemon]}!"
                elif switch_timer <= 81:
                    player_slide -= 2
                else:
                    switch_timer = 0
                    player_slide = 0
                    if forced_switch:
                        player_turn = True
                    else:
                        player_turn = False
                        fight_timer = 60
            elif wild_pokemon_hp == 0:
                if enemy_faint < 80:
                    enemy_faint += 2
                battle_msg = f"{wild_pokemon} fainted!"
            elif team_hp[active_pokemon] == 0:
                if player_faint < 80:
                    player_faint += 2
                battle_msg = f"{pokemon_team[active_pokemon]} fainted!"
            elif animation_finished and not player_turn:
                if fight_timer > 0:
                    fight_timer -= 1
                else:
                    team_hp[active_pokemon] -= 20
                    if team_hp[active_pokemon] < 0:
                        team_hp[active_pokemon] = 0
                    player_turn = True
                    battle_msg = "Enemy attacked! Your turn."
                    if team_hp[active_pokemon] == 0:
                        player_turn = False

        screen.fill(WHITE)

        # Enemy Pokemon
        if enemy_faint < 80 and catch_animation <= 40:
            if wild_pokemon == "brimturtle":
                screen.blit(brimturtle, (350, 80 + enemy_faint))
            elif wild_pokemon == "brimander":
                screen.blit(brimander, (350, 80 + enemy_faint))
            elif wild_pokemon == "brimcidueye":
                screen.blit(brimcidueye, (350, 80 + enemy_faint))
            elif wild_pokemon == "brimachu":
                screen.blit(brimachu, (350, 80 + enemy_faint))
            elif wild_pokemon == "brimgar":
                screen.blit(brimgar, (350, 80 + enemy_faint))
            elif wild_pokemon == "brimkip":
                screen.blit(brimkip, (350, 80 + enemy_faint))
            elif wild_pokemon == "brimshrew":
                screen.blit(brimshrew, (350, 80 + enemy_faint))

        pygame.draw.rect(screen, WHITE, (350, 160, 80, 80))

        # Your current Pokemon
        if player_faint < 80 and player_slide < 80:
            if pokemon_team[active_pokemon] == "brimturtle":
                screen.blit(brimturtle, (150, 170 + player_faint + player_slide))
            elif pokemon_team[active_pokemon] == "brimander":
                screen.blit(brimander, (150, 170 + player_faint + player_slide))
            elif pokemon_team[active_pokemon] == "brimcidueye":
                screen.blit(brimcidueye, (150, 170 + player_faint + player_slide))
            elif pokemon_team[active_pokemon] == "brimachu":
                screen.blit(brimachu, (150, 170 + player_faint + player_slide))
            elif pokemon_team[active_pokemon] == "brimkip":
                screen.blit(brimkip, (150, 170 + player_faint + player_slide))
            elif pokemon_team[active_pokemon] == "brimshrew":
                screen.blit(brimshrew, (150, 170 + player_faint + player_slide))
            elif pokemon_team[active_pokemon] == "brimmingno":
                screen.blit(brimmingno, (150, 170 + player_faint + player_slide))

        pygame.draw.rect(screen, WHITE, (150, 250, 80, 80))

        # Pokeball animation
        if catch_animation > 0:
            screen.blit(pokeball, (ball_x - 12, ball_y - 12))

        # Enemy health bar
        draw_text(wild_pokemon, 20, 65)
        pygame.draw.rect(screen, GRAY, (20, 100, 200, 15))
        hp_color = GREEN
        if wild_pokemon_hp <= 20:
            hp_color = RED
        elif wild_pokemon_hp <= 50:
            hp_color = YELLOW
        pygame.draw.rect(screen, hp_color, (20, 100, wild_pokemon_hp * 2, 15))
        pygame.draw.rect(screen, BLACK, (20, 100, 200, 15), 2)
        draw_text(f"HP: {wild_pokemon_hp}/100", 20, 120)

        # Your health bar
        player_hp = team_hp[active_pokemon]
        draw_text(pokemon_team[active_pokemon], 330, 205)
        pygame.draw.rect(screen, GRAY, (330, 240, 200, 15))
        hp_color = GREEN
        if player_hp <= 20:
            hp_color = RED
        elif player_hp <= 50:
            hp_color = YELLOW
        pygame.draw.rect(screen, hp_color, (330, 240, player_hp * 2, 15))
        pygame.draw.rect(screen, BLACK, (330, 240, 200, 15), 2)
        draw_text(f"HP: {player_hp}/100", 330, 260)

        # Original trainer animation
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

        if trainer_battle:
            draw_text("Brim Bronze Grunt", 10, 10)
        else:
            draw_text("Wild battle", 10, 10)
        draw_text(battle_msg, 10, 310)
        if battle_end or enemy_faint >= 80 or player_faint >= 80:
            draw_text("Press SPACE to continue", 10, 355)
        elif animation_finished and enemy_faint == 0 and player_faint == 0 and switch_timer == 0 and catch_animation == 0:
            draw_text("1 Attack", 10, 355)
            draw_text("2 Run", 155, 355)
            draw_text("3 Catch", 300, 355)
            draw_text("4 Switch", 445, 355)

    # ---------------- WORLD ----------------

    else:

        # Move player
        if not won and not teleport_mode and not (area == "secret" and lever_house and lever_message):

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

            # Cave entrance and guard
            if grunt_defeated:
                grunt.x = 190
                grunt.y = 132
                draw_text("Cave open!", 10, 70)
            else:
                draw_text("Brim Bronze Grunt", 10, 70)
            pygame.draw.rect(screen, (165, 105, 55), grunt)
            pygame.draw.rect(screen, BLACK, grunt, 2)

            # Enter town
            if player.colliderect(route_sign):

                area = "town"

                player_x = 260
                player_y = 45

            elif grunt_defeated and player.colliderect(cave_entrance):
                area = "cave"
                player_x, player_y = 150, 195

            elif starter_chosen and not grunt_defeated and player.colliderect(cave_guard):
                player_x, player_y = 176, 146
                trainer_battle = True
                enemy_index = 0
                wild_pokemon = grunt_team[0]
                wild_pokemon_hp = 100
                for i in range(team_count):
                    if team_hp[i] > 0:
                        active_pokemon = i
                        break
                fight = True
                player_turn = True
                fight_timer = 0
                battle_msg = "Grunt challenges you!"
                animation_timer = 0
                trainer_x = 120
                animation_finished = False

            # Wild Pokemon encounters
            elif starter_chosen:

                for wall in walls:

                    if player.colliderect(wall):

                        if random.randint(1, 500) == 1:

                            wild_pokemon = random.choice([
                                "brimachu",
                                "brimander",
                                "brimcidueye",
                                "brimturtle"
                            ])

                            trainer_battle = False
                            wild_pokemon_hp = 100
                            for i in range(team_count):
                                if team_hp[i] > 0:
                                    active_pokemon = i
                                    break
                            fight = True
                            player_turn = True
                            fight_timer = 0

                            battle_msg = f"Wild {wild_pokemon} appeared!"

                            # Restart trainer animation
                            animation_timer = 0
                            trainer_x = 120
                            animation_finished = False
                            break

            draw_text("Route 1", 10, 10)

        # ---------------- CAVE ----------------

        elif area == "cave":
            screen.blit(cave_background, (0, 0))
            draw_text("Cave", 10, 10, WHITE)
            draw_text("Route 1", 10, 140, WHITE)
            draw_text("Brimilton town", 450, 140, WHITE)

            if player.colliderect(cave_back):
                area = "route"
                player_x, player_y = 176, 146

            elif player.colliderect(cave_exit):
                area = "town2"
                player_x, player_y = 35, 195

            elif starter_chosen and (keys[pygame.K_LEFT] or keys[pygame.K_RIGHT] or keys[pygame.K_UP] or keys[pygame.K_DOWN]):
                if random.randint(1, 350) == 1:
                    wild_pokemon = random.choice(["brimkip", "brimshrew"])
                    trainer_battle = False
                    wild_pokemon_hp = 100
                    for i in range(team_count):
                        if team_hp[i] > 0:
                            active_pokemon = i
                            break
                    fight = True
                    player_turn = True
                    fight_timer = 0
                    battle_msg = f"Wild {wild_pokemon} appeared!"
                    animation_timer = 0
                    trainer_x = 120
                    animation_finished = False

        # ---------------- NEXT TOWN ----------------

        elif area == "town2":
            screen.blit(town2_background, (0, 0))
            draw_text("Brimilton", 10, 50, WHITE)
            draw_text("Cave", 10, 140, WHITE)

            # Bottom house door trigger (adjust x, y, w, h to match your town2.png door)
            if player.colliderect(town2_exit):
                area = "cave"
                player_x, player_y = 480, 195

            elif player.colliderect(secret_door) or player.colliderect(secret_entrance):
                lever_house = player.colliderect(secret_entrance)
                lever_word = ""
                lever_message = False
                area = "secret"
                player_size = 25
                player_x, player_y = 225, 250

        # ---------------- SECRET ----------------

        elif area == "secret":
            player_size = 25
            if lever_house:
                screen.blit(lever_background, (0, 0))
            else:
                screen.fill(WHITE)

                # Center the 120x120 secret photo on the 600x400 screen
                photo_x = (SCREEN_WIDTH - 120) // 2
                photo_y = 50
                if not brimmingno_claimed:
                    screen.blit(secret_photo, (photo_x, photo_y))

                # Claim Brimmingno after activating the lever
                if brimmingno_unlocked and not brimmingno_claimed:
                    if player.colliderect(pygame.Rect(photo_x, photo_y, 120, 120)):
                        pokemon_team.append("brimmingno")
                        team_hp.append(100)
                        team_count += 1
                        brimmingno_claimed = True
                        world_msg = "Brimmingno joined your team!"
                        world_timer = 240

                draw_text("⌌@⌌⌏⌌!⌌⌏⌌!⌌⌏⌌@⌌⌏⌌@⌌⌏⌌!⌌⌏⌌!⌌⌏⌌@⌌⌏⌌!⌌⌏⌌@⌌⌏⌌?⌌⌏⌌?⌌⌏⌌?⌌⌏⌌!⌌⌏⌌?⌌⌏⌌@⌌⌏⌌!⌌⌏⌌@⌌⌏⌌@⌌⌏⌌?⌌⌏⌌!⌌⌏⌌@⌌⌏⌌?⌌⌏⌌@⌌⌏⌌!⌌⌏⌌!⌌⌏⌌?⌌⌏⌌@⌌⌏⌌!⌌⌏⌌@⌌⌏⌌?⌌⌏⌌@⌌⌏⌌!⌌⌏⌌?⌌⌏⌌@⌌⌏⌌?⌌⌏⌌!⌌⌏⌌@⌌⌏⌌?⌌⌏⌌!⌌⌏⌌@⌌⌏⌌?⌌⌏⌌!⌌⌏⌌?⌌⌏⌌@⌌⌏", 0, 20)
                draw_text("⌌@⌌⌏⌌!⌌⌏⌌!⌌⌏⌌@⌌⌏⌌@⌌⌏⌌!⌌⌏⌌!⌌⌏⌌@⌌⌏⌌!⌌⌏⌌@⌌⌏⌌?⌌⌏⌌?⌌⌏⌌?⌌⌏⌌!⌌⌏⌌?⌌⌏⌌@⌌⌏⌌!⌌⌏⌌@⌌⌏⌌@⌌⌏⌌?⌌⌏⌌!⌌⌏⌌@⌌⌏⌌?⌌⌏⌌@⌌⌏⌌!⌌⌏⌌!⌌⌏⌌?⌌⌏⌌@⌌⌏⌌!⌌⌏⌌@⌌⌏⌌?⌌⌏⌌@⌌⌏⌌!⌌⌏⌌?⌌⌏⌌@⌌⌏⌌?⌌⌏⌌!⌌⌏⌌@⌌⌏⌌?⌌⌏⌌!⌌⌏⌌@⌌⌏⌌?⌌⌏⌌!⌌⌏⌌?⌌⌏⌌@⌌⌏", 0, 250)
            # Visible exit back to town 2
            draw_text("EXIT", secret_exit.x + 5, secret_exit.y + 5, BLACK)

            if player.colliderect(secret_exit) or keys[pygame.K_ESCAPE]:
                area = "town2"
                player_size = 9
                if lever_house:
                    player_x = 215
                    player_y = 285
                else:
                    player_x = 400
                    player_y = 370
                lever_house = False
                lever_message = False
                lever_word = ""

        # ---------------- PALET TOWN ----------------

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

            # Check door transitions
            player_rect = pygame.Rect(player_x, player_y, player_size, player_size)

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

                    draw_text("Get your starter first!", 150, 315, RED)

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

                        professor_msg = "Your Pokemon have been healed!"
                    for i in range(team_count):
                        team_hp[i] = 100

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
                player_y = 130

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

        if area == "secret" and lever_house and lever_message:
            pygame.draw.rect(screen, BLACK, (10, 265, 580, 125))
            pygame.draw.rect(screen, WHITE, (10, 265, 580, 125), 3)
            draw_text("@!@@!????!@@ he is free,", 25, 280, WHITE)
            draw_text("claim him, claim us@@!!??!??!!@@@", 25, 315, WHITE)
            draw_text("Press SPACE", 25, 350, WHITE)

        if world_timer > 0:
            draw_text(world_msg, 15, 290)

        # Caught Pokemon message
        if catch_timer > 0:

            draw_text(
                f"Caught! Team: {', '.join(pokemon_team)}",
                40,
                50)

        if world_timer > 0 and world_msg:
            pygame.draw.rect(screen, WHITE, (10, 360, 420, 32))
            pygame.draw.rect(screen, BLACK, (10, 360, 420, 32), 2)
            draw_text(world_msg, 18, 365, BLACK)
    
        if teleport_mode:
            pygame.draw.rect(screen, WHITE, (80, 160, 440, 80))
            pygame.draw.rect(screen, BLACK, (80, 160, 440, 80), 3)
            draw_text("Teleport to (Enter / Esc):", 95, 172, BLACK)
            draw_text(teleport_input + "_", 95, 205, BLUE)
    # Update display
    pygame.display.flip()

    # Limit game to 60 FPS
    clock.tick(60)

pygame.quit()