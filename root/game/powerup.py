import random

import pygame as pg


class PowerUp:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.size = 28
        self.active = False

        self.rect = pg.Rect(0, 0, self.size, self.size)

    def spawn(self):
        self.rect.x = random.randint(0, self.width - self.size)
        self.rect.y = random.randint(0, self.height - self.size)

        self.active = True

    def draw(self, screen):
        if not self.active:
            return

        x, y, = self.rect.center

        pg.draw.circle(screen, (170, 95, 40), (x, y), 14)  # cookie
        pg.draw.circle(screen, (255, 255, 255), (x, y), 11, 2)  # cookie outline
        for dx in [-5, 0, 5]:
            for dy in [-5, 0, 5]:
                if dx == 0 and dy == 0:
                    continue
                pg.draw.circle(
                    screen, (255, 255, 255), (x + dx, y + dy), 2
                )  # chocolate chips
