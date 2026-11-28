
# ==========================================
# SPY MISSION - SHADOW PROTOCOL
# WEEK 1 - MAIN GAME
# ==========================================

import pygame
import sys

from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    FPS,
    GAME_TITLE,
    GROUND_Y,
    BACKGROUND_COLOR,
    GROUND_COLOR,
    WHITE
)

from game.player import Player


# ==========================================
# Initialize Pygame
# ==========================================

pygame.init()

screen = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

pygame.display.set_caption(GAME_TITLE)

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 22)


# ==========================================
# Create Player
# ==========================================

player = Player(100, GROUND_Y - 65)


# ==========================================
# Game Loop
# ==========================================

running = True

while running:

    clock.tick(FPS)

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:

                running = False

    # Keyboard Input
    keys = pygame.key.get_pressed()

    # Update Player
    player.update(keys)

    # ======================================
    # Draw Background
    # ======================================

    screen.fill(BACKGROUND_COLOR)

    # Ground
    pygame.draw.rect(
        screen,
        GROUND_COLOR,
        (
            0,
            GROUND_Y,
            SCREEN_WIDTH,
            SCREEN_HEIGHT - GROUND_Y
        )
    )

    # Ground Line
    pygame.draw.line(
        screen,
        WHITE,
        (0, GROUND_Y),
        (SCREEN_WIDTH, GROUND_Y),
        2
    )

    # Draw Player
    player.draw(screen)

    # ======================================
    # Display Information
    # ======================================

    title_text = font.render(
        "SPY MISSION - SHADOW PROTOCOL",
        True,
        WHITE
    )

    screen.blit(
        title_text,
        (20, 20)
    )

    control_text = font.render(
        "A/D: Move | SPACE: Jump | SHIFT: Run | S: Crouch | ESC: Exit",
        True,
        WHITE
    )

    screen.blit(
        control_text,
        (20, 55)
    )

    # Update Display
    pygame.display.flip()


# ==========================================
# Quit Game
# ==========================================

pygame.quit()

sys.exit()
