import pygame

WIDTH = 600
HEIGHT = 400

WHITE = (255, 255, 255)
BROWN = (160, 110, 70)

def draw():
    screen.fill(WHITE)
    screen.draw.filled_circle((300, 200), 80, BROWN)  # head

    # ears with pygame
    pygame.draw.ellipse(screen.surface, BROWN, pygame.Rect(200, 120, 80, 64))
    pygame.draw.ellipse(screen.surface, BROWN, pygame.Rect(320, 120, 80, 64))
