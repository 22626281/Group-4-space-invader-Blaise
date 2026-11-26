
import pygame

def check_collision(player_bullets, enemies, score):
    """ 
    this checks for collisions between player bullets and enemies
     it also increases the score when an enemy is hit
     """
    
    # Check for collision between bullets and enemies
    collisions = pygame.sprite.groupcollide(player_bullets, 
                                            enemies, True, True)

    #Increases score by 10 for each enemy destroyed
    for enemy_list in collisions.value():
        score += len(enemy_list) * 10
       
    return score

# Creating a frame to test the collision detection function
import pygame
pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders collision detection test")

running = True
while running:
     for event in pygame.event.get():
            if event.type == pygame.QUIT:
                 running = False


                 screen.fill("Blue")
                 pygame.display.update()

pygame.quit()