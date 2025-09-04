import pygame
import sys

# Initialize pygame
pygame.init()

# Screen setup
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Custom Event Example")

# Colors
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)

# Sprites (rectangles for simplicity)
sprite1 = pygame.Rect(150, 150, 50, 50)
sprite2 = pygame.Rect(300, 150, 50, 50)

# Starting colors
sprite1_color = RED
sprite2_color = BLUE

# Define custom event
CHANGE_COLOR = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR, 1000)  # Trigger every 1000 ms

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Custom event handling
        if event.type == CHANGE_COLOR:
            # Swap colors
            if sprite1_color == RED:
                sprite1_color = GREEN
                sprite2_color = BLUE
            else:
                sprite1_color = RED
                sprite2_color = GREEN

    # Draw
    screen.fill(WHITE)
    pygame.draw.rect(screen, sprite1_color, sprite1)
    pygame.draw.rect(screen, sprite2_color, sprite2)
    pygame.display.flip()

# Quit
pygame.quit()
sys.exit()
