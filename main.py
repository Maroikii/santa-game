import pygame
from player import Player
from background import Background
from gifts import Gift

pygame.init()

WIDTH = 1000
HEIGHT = 600
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Santa Game")
clock = pygame.time.Clock()
player = Player(470, 300)
background = Background(WIDTH, HEIGHT)
gift = Gift(WIDTH, HEIGHT)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    
    background.draw(screen)
    background.update()


    player.update()
    player.draw(screen)
    
    gift.draw(screen)
    if player.rect.colliderect(gift.rect):
        gift.respawn()

    player.rect.clamp_ip(screen.get_rect())

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()