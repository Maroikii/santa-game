import os
import sys

import pygame

if __package__ in (None, ""):
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

from assets.animations.playerhurt import PlayerHurtAnimation, create_hurt_frames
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

# Hurt animation state
player_hurt_animation = None
hurt_animation_duration = 500  # milliseconds
hurt_animation_start = None

menu = MainMenu(pygame.display.set_mode((WIDTH, HEIGHT)))
menu.run()
running = True

while running:
    dt = clock.get_time()
    current_time = pygame.time.get_ticks()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    background.draw(screen)
    background.update()

    player.update()

    # Check collision with grinch
    if player.rect.colliderect(grinch.rect) and current_time - last_hit > hit_cooldown:
        # Start hurt animation
        frames = create_hurt_frames(player, num_frames=4)
        player_hurt_animation = PlayerHurtAnimation(frames, 100)
        hurt_animation_start = current_time
        lives -= 1
        last_hit = current_time

    # Update and draw hurt animation if active
    if player_hurt_animation is not None:
        player_hurt_animation.update(dt)
        player_hurt_animation.draw(screen, player.rect.x, player.rect.y)
        
        # Stop animation after duration
        if current_time - hurt_animation_start > hurt_animation_duration:
            player_hurt_animation = None
    else:
        # Draw player normally when not hurt
        player.draw(screen)

    # Check collision with gift
    if player.rect.colliderect(gift.rect):
        score += 10
        gift.respawn()

    # Check collision with grinch for powerup
    if player.rect.colliderect(powerup.rect):
        player.speed = player.base_speed * 2  # Boost speed
        boost_until = current_time + 5000
        powerup.spawn()

    # Apply speed boost
    if current_time < boost_until:
        player.speed = player.base_speed * 2
    else:
        player.speed = player.base_speed

    grinch.update(player)
    grinch.draw(screen)
    gift.draw(screen)
    powerup.draw(screen)

    # Respawn logic
    if current_time - last_spawn > spawn.interval:
        gift.respawn()
        grinch.rect.x = 200
        grinch.rect.y = 200
        last_spawn = current_time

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