import pygame as pg

class MainMenu:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pg.time.Clock()
        self.running = True

    def run(self):
        while self.running:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    self.running = False

            self.screen.fill((0, 0, 0))
            font = pg.font.SysFont("arial", 48, bold=True)
            title_text = font.render("Santa Game", True, (255, 255, 255))
            start_text = font.render("Press ENTER to Start", True, (255, 255, 255))
            self.screen.blit(title_text, (1000 // 2 - title_text.get_width() // 2, 200))
            self.screen.blit(start_text, (1000 // 2 - start_text.get_width() // 2, 300))
            pg.display.flip()
            self.clock.tick(60)

            keys = pg.key.get_pressed()
            if keys[pg.K_RETURN]:
                self.running = False
                import main
                return