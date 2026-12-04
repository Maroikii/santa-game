import pygame as pg


class Grinch:
    def __init__(self, x, y):
        self.width = 45
        self.height = 65
        self.speed = 2
        self.color = (110, 190, 35)
        self.rect = pg.Rect(x, y, self.width, self.height)
        self.position = pg.Vector2(x, y)

    def update(self, player):
        direction = pg.Vector2(player.rect.center) - pg.Vector2(self.rect.center)

        if direction.length() > 0:
            direction = direction.normalize()
            self.position += direction * self.speed
            self.rect.topleft = self.position

    def draw(self, screen):
        pg.draw.rect(screen, self.color, self.rect)
