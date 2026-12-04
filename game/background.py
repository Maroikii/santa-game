import random

import pygame as pg


class Background:
    def __init__(self, width, height):
        self.width = width
        self.height = height

        self.snowflakes = []

        for _ in range(150):
            self.snowflakes.append(
                [
                    random.randint(0, width),
                    random.randint(0, height),
                    random.uniform(1, 3),
                    random.randint(1, 3),
                ]
            )

    def update(self):
        for snow in self.snowflakes:
            snow[1] += snow[2]
            if snow[1] > self.height:
                snow[1] = 0
                snow[0] = random.randint(0, self.width)

    def draw(self, screen):
        screen.fill((15, 25, 45))

        pg.draw.circle(screen, (255, 255, 200), (850, 100), 45)

        pg.draw.rect(screen, (255, 255, 255), (0, self.height - 80, self.width, 80))

        for x, y, speed, size in self.snowflakes:
            pg.draw.circle(screen, (255, 255, 255), (int(x), int(y)), size)
