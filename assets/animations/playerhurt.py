import pygame as pg

class PlayerHurtAnimation:
    def __init__(self, frames, frame_rate):
        self.frames = frames
        self.frame_rate = frame_rate
        self.current_frame = 0
        self.time_since_last_frame = 0

    def update(self, dt):
        self.time_since_last_frame += dt
        if self.time_since_last_frame >= self.frame_rate:
            self.time_since_last_frame = 0
            self.current_frame = (self.current_frame + 1) % len(self.frames)

    def get_current_frame(self):
        return self.frames[self.current_frame]

    def draw(self, surface, x, y):
        surface.blit(self.get_current_frame(), (x, y))
        
def create_hurt_frames(player, num_frames):
    frames = []
    for i in range(num_frames):
        frame_surface = pg.Surface((player.width, player.height))
        frame_surface.fill((0, 0, 0, 0))
        frame_surface.set_colorkey((0, 0, 0))
        
        if i % 2 == 0:
            player.draw(frame_surface)
            red_overlay = pg.Surface((player.width, player.height))
            red_overlay.fill((255, 0, 0))
            red_overlay.set_alpha(100)
            frame_surface.blit(red_overlay, (0, 0))
        else:
            player.draw(frame_surface)
        frames.append(frame_surface)
    return frames
        