import pygame
import random

pygame.init()

def reset_game(base_speed):
    obstacles = [300, 450, 600]
    collectible_x = 380
    player_x = 50
    player_y = 200
    x_change = 0
    y_change = 0
    score = 0
    obstacle_speed = base_speed
    active = True
    game_over = False

    return (obstacles, collectible_x, player_x, player_y,
            x_change, y_change, score, obstacle_speed,
            active, game_over)


def handle_events(active, game_over, game_over_timer, base_speed,
                  obstacles, collectible_x, player_x, player_y,
                  x_change, y_change, score, obstacle_speed):

    running = True

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and not active and (not game_over or pygame.time.get_ticks() - game_over_timer > 500):
            if event.key == pygame.K_SPACE:
                (obstacles, collectible_x, player_x, player_y,
                 x_change, y_change, score, obstacle_speed,
                 active, game_over) = reset_game(base_speed)

        elif event.type == pygame.KEYDOWN and active:
            if event.key == pygame.K_SPACE and y_change == 0:
                y_change = 15
            if event.key == pygame.K_RIGHT:
                x_change = 2
            if event.key == pygame.K_LEFT:
                x_change = -2

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT:
                x_change = 0
            if event.key == pygame.K_LEFT:
                x_change = 0

    return (running, active, game_over, obstacles, collectible_x,
            player_x, player_y, x_change, y_change, score,
            obstacle_speed)


def draw_screen(screen, font, background, white, black, green,
                red, orange, yellow, cyan, screen_width,
                score, high_score, active, game_over,
                game_over_timer, player_x, player_y,
                collectible_x, collectible_y, obstacles):

    screen.fill(background)

    if not active and not game_over:
        instruction_text = font.render('Tap Spacebar to Start', True, white, black)
        screen.blit(instruction_text, (80, 50))

        instruction_text2 = font.render(
            'Spacebar to Jump. Left/Right to Move', True, white, black
        )
        screen.blit(instruction_text2, (80, 90))

    if not active and game_over:
        over_text = font.render('GAME OVER!', True, red, black)
        screen.blit(over_text, (170, 30))

        final_score_text = font.render(
            f'Final Score: {score}   |   High Score: {high_score}',
            True, white, black
        )
        screen.blit(final_score_text, (105, 70))

        if pygame.time.get_ticks() - game_over_timer > 500:
            if (pygame.time.get_ticks() // 500) % 2 == 0:
                restart_text = font.render(
                    'Press Spacebar to Play Again', True, yellow, black
                )
                screen.blit(restart_text, (110, 110))

    if active:
        score_text = font.render(f'Score: {score}', True, white, black)
        screen.blit(score_text, (190, 250))

        high_score_text = font.render(
            f'Best: {high_score}', True, white, black
        )
        screen.blit(high_score_text, (190, 265))

    pygame.draw.rect(screen, white, [0, 220, screen_width, 5])

    player = pygame.draw.rect(
        screen, green, [player_x, player_y, 20, 20]
    )

    collectible = pygame.draw.rect(
        screen, cyan, [collectible_x, collectible_y, 15, 15]
    )

    obstacles_rects = [
        pygame.draw.rect(screen, red, [obstacles[0], 200, 20, 20]),
        pygame.draw.rect(screen, orange, [obstacles[1], 200, 20, 20]),
        pygame.draw.rect(screen, yellow, [obstacles[2], 200, 20, 20])
    ]

    return player, collectible, obstacles_rects



def update_game(active, game_over, game_over_timer, score,
                high_score, obstacles, collectible_x, collectible_y,
                player_x, player_y, x_change, y_change,
                gravity, base_speed, max_speed, obstacle_speed):

    if active:
        obstacle_speed = min(max_speed, base_speed + (score * 0.2))
        collectible_x -= obstacle_speed

        for i in range(len(obstacles)):
            obstacles[i] -= obstacle_speed

            if obstacles[i] < -20:
                obstacles[i] = random.randint(470, 570)

        player_x += x_change
        player_x = max(0, min(430, player_x))

        if y_change > 0 or player_y < 200:
            player_y -= y_change
            y_change -= gravity

        if player_y > 200:
            player_y = 200

        if player_y == 200 and y_change < 0:
            y_change = 0

        player = pygame.Rect(player_x, player_y, 20, 20)
        collectible = pygame.Rect(collectible_x, collectible_y, 15, 15)

        if player.colliderect(collectible):
            score += 1
            collectible_x = random.randint(470, 650)

        elif collectible_x < -20:
            collectible_x = random.randint(470, 650)

        for obstacle_x in obstacles:
            obstacle = pygame.Rect(obstacle_x, 200, 20, 20)

            if player.colliderect(obstacle):
                active = False
                game_over = True
                game_over_timer = pygame.time.get_ticks()

                if score > high_score:
                    high_score = score

                break

    return (active, game_over, game_over_timer, score,
            high_score, obstacles, collectible_x, player_x,
            player_y, x_change, y_change, obstacle_speed)


def main():

# game constants
    white = (255, 255,255)
    black = (0,0,0)
    green = (0, 255, 0)
    red = (255, 0, 0)
    orange = (255, 165, 0)
    yellow = (255, 255, 0)
    cyan = (0, 255, 255)

    screen_width = 450
    screen_height = 300


# variables
    score = 0
    high_score = 0
    player_x = 50
    player_y = 200
    x_change = 0
    y_change = 0
    gravity = 1

    obstacles = [300, 450, 600]
    collectible_x = 380
    collectible_y = 120
    base_speed = 3
    max_speed = 10
    obstacle_speed = base_speed
    active = False
    game_over = False
    game_over_timer = 0


    screen = pygame.display.set_mode([screen_width,screen_height])
    pygame.display.set_caption("Infinite Sidescroller - PFDA")
    background = black
    fps = 60
    font = pygame.font.Font('freesansbold.ttf', 16)
    timer = pygame.time.Clock()

# game loop
    running = True
    while running:
        timer.tick(fps)

        # handle events
        (running, active, game_over, obstacles, collectible_x,
         player_x, player_y, x_change, y_change, score,
         obstacle_speed) = handle_events(
            active, game_over, game_over_timer, base_speed,
            obstacles, collectible_x, player_x, player_y,
            x_change, y_change, score, obstacle_speed
        )

        # update game
        (active, game_over, game_over_timer, score,
         high_score, obstacles, collectible_x, player_x,
         player_y, x_change, y_change, obstacle_speed) = update_game(
            active, game_over, game_over_timer, score,
            high_score, obstacles, collectible_x, collectible_y,
            player_x, player_y, x_change, y_change,
            gravity, base_speed, max_speed, obstacle_speed
        )

        # draw screen
        draw_screen(
            screen, font, background, white, black, green,
            red, orange, yellow, cyan, screen_width,
            score, high_score, active, game_over,
            game_over_timer, player_x, player_y,
            collectible_x, collectible_y, obstacles
        )

        pygame.display.flip()
    pygame.quit()

if __name__ == "__main__":
    main()