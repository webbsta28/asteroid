from circleshape import CircleShape
from constants import *
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super(). __init__(x, y, radius)


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    
    def update(self, dt):
        self.position += (self.velocity * dt)


    def split(self):
        pygame.sprite.Sprite.kill(self)
        if ASTEROID_MIN_RADIUS == self.radius:
            return
        log_event("asteroid_split")
        random_direction = random.uniform(20, 50)
        asteroid1_vec = self.velocity.rotate(random_direction)
        asteroid2_vec = self.velocity.rotate(-random_direction)
        self.radius -= ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, self.radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, self.radius)
        asteroid1.velocity = asteroid1_vec * 1.2
        asteroid2.velocity = asteroid2_vec * 1.2