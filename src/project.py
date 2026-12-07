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
