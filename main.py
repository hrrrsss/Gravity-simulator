import pygame


WIDTH = 1280
HEIGHT = 720
FPS = 60
PLANET_RADIUS = 30


pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
rect = screen.get_rect()
clock = pygame.time.Clock()
running = True

pygame.display.set_caption("Gravity Simulator")


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    first_planet = pygame.draw.circle(screen, "white", (rect.center[0], rect.center[1]), PLANET_RADIUS)

    pygame.display.flip()

    clock.tick(FPS)

pygame.quit()