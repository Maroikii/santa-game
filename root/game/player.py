import pygame as pg


class Player:
    def __init__(self, x, y):
        self.width = 50
        self.height = 70
        self.speed = 5
        self.rect = pg.Rect(x, y, self.width, self.height)

    def update(self):
        keys = pg.key.get_pressed()
        if keys[pg.K_a] or keys[pg.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pg.K_d] or keys[pg.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pg.K_w] or keys[pg.K_UP]:
            self.rect.y -= self.speed
        if keys[pg.K_s] or keys[pg.K_DOWN]:
            self.rect.y += self.speed

    def draw(self, surface):
        pg.draw.rect(
            surface, (190, 25, 35), (self.rect.x, self.rect.y + 28, self.width, 42)
        )
        pg.draw.rect(
            surface, (150, 20, 30), (self.rect.x + 5, self.rect.y + 57, 15, 13)
        )
        pg.draw.rect(
            surface, (150, 20, 30), (self.rect.x + 30, self.rect.y + 57, 15, 13)
        )

        pg.draw.circle(
            surface, (245, 195, 150), (self.rect.centerx, self.rect.y + 25), 13
        )
        pg.draw.circle(
            surface, (245, 245, 235), (self.rect.centerx, self.rect.y + 31), 10
        )
        pg.draw.polygon(
            surface,
            (190, 25, 35),
            [
                (self.rect.x + 10, self.rect.y + 17),
                (self.rect.x + 25, self.rect.y),
                (self.rect.x + 40, self.rect.y + 17),
            ],
        )
        pg.draw.rect(
            surface, (245, 245, 235), (self.rect.x + 8, self.rect.y + 15, 34, 6)
        )
        pg.draw.circle(surface, (245, 245, 235), (self.rect.x + 25, self.rect.y + 2), 5)

        pg.draw.rect(
            surface, (45, 30, 20), (self.rect.x, self.rect.y + 49, self.width, 5)
        )
        pg.draw.rect(
            surface, (235, 190, 55), (self.rect.x + 20, self.rect.y + 48, 10, 7)
        )
        pg.draw.rect(
            surface, (235, 190, 55), (self.rect.x + 35, self.rect.y + 48, 10, 7)
        )
