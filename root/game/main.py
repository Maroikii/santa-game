import os
import sys

import pygame

if __package__ in (None, ""):
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

from root.game.background import Background
from root.game.gifts import Gift
from root.game.grinch import Grinch
from root.game.hud import HUD
from root.game.mainmenu import MainMenu
from root.game.player import Player
from root.game.powerup import PowerUp

pygame.init()

WIDTH = 1000
HEIGHT = 600
FPS = 60

score = 0
lives = 3
level = 1

last_hit = -1500
hit_cooldown = 1500

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Santa Game")
clock = pygame.time.Clock()
background = Background(WIDTH, HEIGHT)
gift = Gift(WIDTH, HEIGHT)
player = Player(470, 300)
grinch = Grinch(200, 200)
powerup = PowerUp(WIDTH, HEIGHT)
powerup.spawn()
last_spawn = pygame.time.get_ticks()
spawn = type('spawn', (), {})()
spawn.interval = 10000  # spawn every 10 seconds
current_time = pygame.time.get_ticks()
boost_until = 0
player.base_speed = player.speed


menu = MainMenu(pygame.display.set_mode((WIDTH, HEIGHT)))
menu.run()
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
        score += 1
        gift.respawn()
        if score % 5 == 0:
            level += 1
            grinch.speed += 0.2

    powerup.draw(screen)
    if player.rect.colliderect(powerup.rect):
        boost_until = pygame.time.get_ticks() + 5000
        last_spawn = current_time
        powerup.active = False

    if current_time - last_spawn >= spawn.interval and not powerup.active:
        powerup.spawn()
        last_spawn = current_time

    if current_time < boost_until:
        player.speed = player.base_speed * 2
    else:
        player.speed = player.base_speed
    grinch.update(player)
    current_time = pygame.time.get_ticks()
    grinch.draw(screen)
    if player.rect.colliderect(grinch.rect):
        if current_time - last_hit > hit_cooldown:
            lives -= 1
            last_hit = current_time
        if lives <= 0:
            running = False

    player.rect.clamp_ip(screen.get_rect())

    HUD.draw(screen, score, lives, level)
    if current_time < boost_until:
        turbo_text = pygame.font.SysFont(None, 36).render("BOOST ACTIVE!", True, (255, 0, 0))
        screen.blit(turbo_text, (WIDTH // 2 - turbo_text.get_width() // 2, 10))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
