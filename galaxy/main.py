import pygame
import random
import math

pygame.init()

WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Galaxy Particle Simulator")

clock = pygame.time.Clock()

BACKGROUND = (10, 10, 25)
STAR_COLOR = (210, 220, 255)
LINE_COLOR = (120, 150, 255)

MAX_DISTANCE = 120


class Particle:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.radius = random.randint(2, 4)
        self.speed_x = random.uniform(-1, 1)
        self.speed_y = random.uniform(-1, 1)

    def move(self):
        self.x += self.speed_x
        self.y += self.speed_y

        if self.x <= 0 or self.x >= WIDTH:
            self.speed_x *= -1

        if self.y <= 0 or self.y >= HEIGHT:
            self.speed_y *= -1

    def attract_to_mouse(self, mouse_pos):
        mouse_x, mouse_y = mouse_pos

        dx = mouse_x - self.x
        dy = mouse_y - self.y

        distance = math.sqrt(dx ** 2 + dy ** 2)

        if distance < 180 and distance != 0:
            self.x += dx * 0.01
            self.y += dy * 0.01

    def draw(self):
        pygame.draw.circle(
            screen,
            STAR_COLOR,
            (int(self.x), int(self.y)),
            self.radius
        )


def draw_connections(particles):
    for i in range(len(particles)):
        for j in range(i + 1, len(particles)):
            p1 = particles[i]
            p2 = particles[j]

            distance = math.sqrt((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2)

            if distance < MAX_DISTANCE:
                pygame.draw.line(
                    screen,
                    LINE_COLOR,
                    (p1.x, p1.y),
                    (p2.x, p2.y),
                    1
                )


def draw_mouse_glow(position):
    glow_surface = pygame.Surface((300, 300), pygame.SRCALPHA)

    pygame.draw.circle(
        glow_surface,
        (120, 150, 255, 40),
        (150, 150),
        100
    )

    screen.blit(
        glow_surface,
        (position[0] - 150, position[1] - 150)
    )


particles = []

for i in range(80):
    particles.append(Particle())


running = True

while running:
    screen.fill(BACKGROUND)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            for i in range(15):
                new_particle = Particle()
                new_particle.x, new_particle.y = pygame.mouse.get_pos()
                new_particle.speed_x = random.uniform(-3, 3)
                new_particle.speed_y = random.uniform(-3, 3)
                particles.append(new_particle)

    mouse_pos = pygame.mouse.get_pos()

    draw_mouse_glow(mouse_pos)
    draw_connections(particles)

    for particle in particles:
        particle.attract_to_mouse(mouse_pos)
        particle.move()
        particle.draw()

    pygame.display.update()
    clock.tick(60)

pygame.quit()