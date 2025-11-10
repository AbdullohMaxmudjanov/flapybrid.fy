import pygame
import sys
import random

pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 400, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

clock = pygame.time.Clock()
FPS = 60
gravity = 0.3  # Sekinlashtirilgan gravitatsiya
bird_jump = -8  # Sekinroq sakrash
pipe_speed = 2  # Sekinlashtirilgan quvurlar harakati

class Bird:
    def __init__(self):
        self.x = 50
        self.y = SCREEN_HEIGHT // 2
        self.width = 30
        self.height = 30
        self.velocity = 0
        self.lives = 3

    def draw(self):
        pygame.draw.rect(screen, RED, (self.x, self.y, self.width, self.height))

    def move(self):
        self.velocity += gravity
        self.y += self.velocity

class Pipe:
    def __init__(self, x):
        self.x = x
        self.width = 50
        self.height = random.randint(150, 300)
        self.gap = 180  # Og'iz kengaytirilgan

    def draw(self):
        pygame.draw.rect(screen, GREEN, (self.x, 0, self.width, self.height))
        pygame.draw.rect(screen, GREEN, (self.x, self.height + self.gap, self.width, SCREEN_HEIGHT - self.height - self.gap))

    def move(self):
        self.x -= pipe_speed

def check_collision(bird, pipes):
    for pipe in pipes:
        if bird.x + bird.width > pipe.x and bird.x < pipe.x + pipe.width:
            if bird.y < pipe.height or bird.y + bird.height > pipe.height + pipe.gap:
                return True
    if bird.y < 0 or bird.y + bird.height > SCREEN_HEIGHT:
        return True
    return False

bird = Bird()
pipes = [Pipe(400)]
score = 0

running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bird.velocity = bird_jump

    bird.move()
    bird.draw()

    for pipe in pipes:
        pipe.move() 
        pipe.draw()

    if pipes[-1].x < 250:
        pipes.append(Pipe(400))

    if pipes[0].x + pipes[0].width < bird.x and not hasattr(pipes[0], 'scored'):
        score += 1
        setattr(pipes[0], 'scored', True)

    if pipes[0].x + pipes[0].width < 0:
        pipes.pop(0)

    if check_collision(bird, pipes):
        bird.lives -= 1  
        if bird.lives <= 0:
            print("Game Over! Your score:", score)
            running = False
        else:
            print(f"Lives left: {bird.lives}")
            bird.y = SCREEN_HEIGHT // 2 
            bird.velocity = 0
  
    font = pygame.font.SysFont(None, 36)
    lives_text = font.render(f"Lives: {bird.lives}", True, BLACK)   
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(lives_text, (10, 10))
    screen.blit(score_text, (10, 50))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()
