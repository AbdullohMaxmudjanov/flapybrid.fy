import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)

car_width = 50
car_height = 100
x = 375
y = 500
speed = 10

fuel = 100 
fuel_decrease = 0.1  
fuel_increase = 20  

score = 0

obstacle_width = 50
obstacle_height = 100
obstacles = []

fuel_width = 30
fuel_height = 30
fuels = []

font = pygame.font.Font(None, 36)

def show_text(text, x, y):
    rendered_text = font.render(text, True, WHITE)
    screen.blit(rendered_text, (x, y))

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and x > 0:  
        x -= speed
    if keys[pygame.K_d] and x < 800 - car_width:  
        x += speed

    fuel -= fuel_decrease

    for f in fuels[:]:
        if x < f[0] + fuel_width and x + car_width > f[0] and y < f[1] + fuel_height and y + car_height > f[1]:
            fuels.remove(f)
            fuel = min(fuel + fuel_increase, 100) 
            score += 1 

    if random.randint(1, 100) < 5:
        obstacle_x = random.randint(0, 800 - obstacle_width)
        obstacles.append([obstacle_x, 0])  
    for obs in obstacles[:]:
        obs[1] += 10 
        if obs[1] > 600:
            obstacles.remove(obs)  

    if random.randint(1, 100) < 5:
        fuel_x = random.randint(0, 800 - fuel_width)
        fuels.append([fuel_x, 0])

    for f in fuels[:]:
        f[1] += 5  
        if f[1] > 600:
            fuels.remove(f)  

    for obs in obstacles:
        if x < obs[0] + obstacle_width and x + car_width > obs[0] and y < obs[1] + obstacle_height and y + car_height > obs[1]:
            show_text("Game Over!", 320, 250)
            pygame.display.flip()
            pygame.time.wait(2000)
            running = False

    if fuel <= 0:
        show_text("Out of Fuel! Game Over!", 250, 250)
        pygame.display.flip()
        pygame.time.wait(2000)
        running = False

    screen.fill(BLACK)

    pygame.draw.rect(screen, RED, (x, y, car_width, car_height))

    for obs in obstacles:
        pygame.draw.rect(screen, WHITE, (obs[0], obs[1], obstacle_width, obstacle_height))

    for f in fuels:
        pygame.draw.rect(screen, GREEN, (f[0], f[1], fuel_width, fuel_height))

    show_text(f"Score: {score}", 10, 10)
    show_text(f"Fuel: {int(fuel)}", 10, 40)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()

