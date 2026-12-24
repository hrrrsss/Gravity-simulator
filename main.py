import pygame

pygame.init()

width_of_window = int(input("width of window: "))
height_of_window = int(input("height of window: "))

screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    pygame.display.set_caption("Grabity Simulator")

    # rect = pygame.Surface.get_rect(center=(100, 100))

    first_planet = pygame.draw.circle(screen, "white", (640, 360), 30)


    pygame.display.flip()

    clock.tick(60)

pygame.quit()