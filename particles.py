import math

class Particle:
    def __init__(self, surface, home_x, home_y):
        self.surface = surface
        self.home_x = home_x
        self.home_y = home_y
        self.x = home_x
        self.y = home_y
        self.vx = 0
        self.vy = 0

    def update(self, cursor_x, cursor_y, radius, strength, spring, damping):
        dx = self.x-cursor_x
        dy = self.y-cursor_y

        distance = math.hypot(dx,dy) + 10**-99 # adds 1e-99 to ensure there is no division by zero

        if distance < radius:
            push = strength * (1-distance/radius)

            self.vx = self.vx + (dx/distance)*push
            self.vy = self.vy + (dy/distance)*push


        
        self.vx = (self.vx + (spring*(self.home_x-self.x)))*damping
        self.vy = (self.vy + (spring*(self.home_y-self.y)))*damping
        self.x = self.x + self.vx
        self.y = self.y + self.vy
        

    def draw(self, screen):
        screen.blit(self.surface, (self.x, self.y))
