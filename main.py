import pygame
pygame.init()
pygame.font.init()

WIDTH, HEIGHT = 1000, 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Escape that!")

clock = pygame.time.Clock()

last_framerate = clock.tick_busy_loop()


running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()
