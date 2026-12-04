import random

import pygame as pg


class Gift:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.size = random.randint(20, 40)

        self.rect = pg.Rect(0, 0, self.size, self.size)

        self.respawn()

    def respawn(self):
        self.size = random.randint(20, 40)
        self.rect.width = self.size
        self.rect.height = self.size
        self.rect.x = random.randint(0, self.width - self.size)
        self.rect.y = random.randint(0, self.height - self.size)

    def draw(self, screen):
        x, y = self.rect.topleft
        pg.draw.rect(screen, (0, 255, 0), self.rect)
        pg.draw.rect(screen, (255, 215, 0), (x + self.size // 2 - 3, y, 6, self.size))
        pg.draw.rect(screen, (255, 0, 0), (x, y + self.size // 2 - 3, self.size, 6))
