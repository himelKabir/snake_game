import pygame, sys, random
import time

pygame.init()
cell_size = 20
cols, rows = 30, 20
screen_width = cols * cell_size
screen_height = rows * cell_size + 50  # extra space for scoreboard
screen = pygame.display.set_mode((screen_width, screen_height))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# Load goat image
goat_img = pygame.image.load("goat.png")  # put goat.png in same folder
goat_img = pygame.transform.scale(goat_img, (cell_size, cell_size))

# Game variables
snake = [(5, 5)]
direction = (1, 0)
food = (10, 10)
score = 0
food_eaten = 0
goat = None
goat_appeared_time = 0
GOAT_DURATION = 5  # seconds

def draw():
    screen.fill((0, 0, 0))
    # Draw snake
    for x, y in snake:
        pygame.draw.rect(screen, (0, 255, 0), (x*cell_size, y*cell_size, cell_size-1, cell_size-1))
    # Draw food
    pygame.draw.rect(screen, (255, 0, 0), (food[0]*cell_size, food[1]*cell_size, cell_size-1, cell_size-1))
    # Draw goat treat if still active
    if goat:
        screen.blit(goat_img, (goat[0]*cell_size, goat[1]*cell_size))
    # Draw scoreboard separately at bottom
    pygame.draw.rect(screen, (50, 50, 50), (0, rows*cell_size, screen_width, 50))
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, rows*cell_size + 10))
    if goat:
        task_text = font.render("Hurry! Eat the goat within 5 sec!", True, (255, 255, 0))
        screen.blit(task_text, (200, rows*cell_size + 10))
    pygame.display.flip()

while True:
    current_time = time.time()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()

    # Mouse control
    head_x, head_y = snake[0]
    mouse_x, mouse_y = pygame.mouse.get_pos()
    mouse_col = mouse_x // cell_size
    mouse_row = mouse_y // cell_size

    dx = mouse_col - head_x
    dy = mouse_row - head_y

    if abs(dx) > abs(dy) and dx != 0:
        new_dir = (1 if dx > 0 else -1, 0)
    elif dy != 0:
        new_dir = (0, 1 if dy > 0 else -1)
    else:
        new_dir = direction

    if len(snake) <= 1 or (new_dir[0] != -direction[0] or new_dir[1] != -direction[1]):
        direction = new_dir

    # Move snake
    head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
    head = (head[0] % cols, head[1] % rows)

    if head in snake:
        pygame.quit()
        sys.exit()

    snake.insert(0, head)

    # Eat food
    if head == food:
        score += 1
        food_eaten += 1
        # place new food
        while True:
            food = (random.randint(0, cols-1), random.randint(0, rows-1))
            if food not in snake and food != goat:
                break
        # spawn goat treat every 5 foods
        if food_eaten % 5 == 0:
            while True:
                goat = (random.randint(0, cols-1), random.randint(0, rows-1))
                if goat not in snake and goat != food:
                    break
            goat_appeared_time = current_time
    # Eat goat treat
    elif goat and head == goat:
        score += 5  # bonus points
        for _ in range(2):  # extra growth
            snake.append(snake[-1])
        goat = None
    else:
        snake.pop()

    # Remove goat if 5 seconds passed
    if goat and (current_time - goat_appeared_time) > GOAT_DURATION:
        goat = None

    draw()

    # Dynamic speed
    if len(snake) < 5:
        speed = 15
    elif len(snake) < 10:
        speed = 12
    else:
        speed = 10

    clock.tick(speed)
