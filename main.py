import pygame

pygame.init() 

# 1. Fenster
resolution = (1024, 768)
screen = pygame.display.set_mode(resolution)

# Player
player = pygame.Rect((20, 20), (100, 100))

# 2. Game loop
while True:

    # 3. Event Handler
    events = pygame.event.get()
    for event in events:
        if event.type == 256:
            exit()
    
    # 4. Frame zeichnen (rendering)
    