import pygame


class HUD:
    font = None
    color = (255, 255, 255)

    @staticmethod
    def get_font():
        if HUD.font is None:
            pygame.init()
            HUD.font = pygame.font.SysFont("arial", 24, bold=True)
        return HUD.font

    @staticmethod
    def draw(screen, score, lives, level, grinch_speed=0.0):
        font = HUD.get_font()
        score_text = font.render(f"Score: {score}", True, HUD.color)
        lives_text = font.render(f"Lives: {lives}", True, HUD.color)
        level_text = font.render(f"Level: {level}", True, HUD.color)

        screen.blit(score_text, (10, 10))
        screen.blit(lives_text, (10, 50))
        screen.blit(level_text, (10, 90))
