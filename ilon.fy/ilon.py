import pygame
import time
import random

# Pygame-ni ishga tushirish
pygame.init()

# Ranglar
oq = (255, 255, 255)
qora = (0, 0, 0)
qizil = (213, 50, 80)
yashil = (0, 255, 0)
moviy = (50, 153, 213)

# O'lchamlar
dis_width = 1000
dis_height = 800
block_size = 30
tezlik = 5

# Displeyni sozlash
dis = pygame.display.set_mode((dis_width, dis_height))
pygame.display.set_caption('Ilon O‘yini')

# Vaqtni sozlash
clock = pygame.time.Clock()

# Shriftlar
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

# Ballarni chiqarish
def your_score(score):
    value = score_font.render("Ballar: " + str(score), True, qora)
    dis.blit(value, [0, 0])

# Ilon chizish
def our_snake(block_size, snake_list):
    for x in snake_list:
        pygame.draw.rect(dis, yashil, [x[0], x[1], block_size, block_size])
        pygame.draw.rect(dis, qizil, [x[0], x[1], block_size, block_size], 3)

# Xabar chiqarish
def message(msg, color):
    mesg = font_style.render(msg, True, color)
    dis.blit(mesg, [dis_width / 6, dis_height / 3])

# O'yin sikli
def gameLoop():
    game_over = False
    game_close = False

    x1 = dis_width / 2
    y1 = dis_height / 2

    x1_change = 0
    y1_change = 0

    snake_List = []
    Length_of_snake = 1

    foodx = round(random.randrange(0, dis_width - block_size) / 10.0) * 10.0
    foody = round(random.randrange(0, dis_height - block_size) / 10.0) * 10.0

    while not game_over:

        while game_close:
            dis.fill(oq)
            message("Yutqazdingiz! Qayta boshlash uchun C, Chiqish uchun Q", qizil)
            your_score(Length_of_snake - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_change = -block_size
                    y1_change = 0
                elif event.key == pygame.K_RIGHT:
                    x1_change = block_size
                    y1_change = 0
                elif event.key == pygame.K_UP:
                    y1_change = -block_size
                    x1_change = 0
                elif event.key == pygame.K_DOWN:
                    y1_change = block_size
                    x1_change = 0

        if x1 >= dis_width or x1 < 0 or y1 >= dis_height or y1 < 0:
            game_close = True
        x1 += x1_change
        y1 += y1_change
        dis.fill(oq)
        pygame.draw.rect(dis, moviy, [foodx, foody, block_size, block_size])
        snake_Head = []
        snake_Head.append(x1)
        snake_Head.append(y1)
        snake_List.append(snake_Head)
        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        our_snake(block_size, snake_List)
        your_score(Length_of_snake - 1)

        pygame.display.update()

        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, dis_width - block_size) / 10.0) * 10.0
            foody = round(random.randrange(0, dis_height - block_size) / 10.0) * 10.0
            Length_of_snake += 1

        clock.tick(tezlik)

    pygame.quit()
    quit()

gameLoop()
