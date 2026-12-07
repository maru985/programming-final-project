import pygame
import random

pygame.init()


screen_width = 450
screen_height = 300

# game constants
white = (255, 255,255)
black = (0,0,0)
green = (0, 255, 0)


# variables
score = 0
player_x = 50
player_y = 200
y_change = 0
gravity = 1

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
    screen.fill(background)
    floor = pygame.draw.rect(screen, white, [0, 220, screen_width, 5])
    player = pygame.draw.rect(screen, green, [player_x, player_y, 20, 20])

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and y_change == 0:
                y_change = 15

    if y_change > 0 or player_y < 200:
        player_y -= y_change
        y_change -= gravity
    if player_y > 200:
        player_y = 200
    if player_y == 200 and y_change < 0:
        y_change = 0

    pygame.display.flip()
pygame.quit()

