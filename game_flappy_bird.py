import gymnasium as gym
import flappy_bird_gymnasium

import pygame

# Create environment
env = gym.make("FlappyBird-v0", render_mode="human")

state, info = env.reset()
done = False

# Initialize pygame
pygame.init()

# Gym has already created the display window
screen = pygame.display.get_surface()

while not done:

    # Default action:
    # 0 = do nothing
    # 1 = flap
    action = 0

    # Handle keyboard events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            done = True

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                action = 1

    # Take action in environment
    state, reward, terminated, truncated, info = env.step(action)

    # Episode finished?
    done = terminated or truncated

    # Render game
    env.render()

# Cleanup
env.close()
pygame.quit()