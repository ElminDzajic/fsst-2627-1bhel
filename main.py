import pygame

pygame.init() 

# 1. Fenster
resolution = (1024, 768)
screen = pygame.display.set_mode(resolution)

# Player
player = pygame.Surface((50, 50))
player.fill((255, 255, 255))
player_rect_x = 100
player_rect_y = 100
player_speed = 1

# 2. Game loop
clock = pygame.time.Clock()
FPS = 60
while True:

    # 3. Event Handler
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            exit()
    
    # PLAYER. Movement System
    keys = pygame.key.get_pressed()

    if keys[pygame.K_w] and player_rect_y > 0:
        player_rect_y -= player_speed

    if keys[pygame.K_a] and player_rect_x > 0:
        player_rect_x -= player_speed

    if keys[pygame.K_s] and player_rect_y < 768-50:
        player_rect_y += player_speed

    if keys[pygame.K_d] and player_rect_x < 1024-50:
        player_rect_x += player_speed
    
    # PLAYER. Spinting (Shift)
    if keys[pygame.K_LSHIFT]:
        if player_speed < 31:
            player_speed += 1
        player.fill((0, 255, 255))
    
    else:
        if player_speed > 2:
            player_speed -= 1
        player.fill((255, 255, 255))
    
    # 4. Frame zeichnen (rendering)
    screen.fill((0, 0, 0))
    
    screen.blit(player, (player_rect_x, player_rect_y))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()