import pygame, random

#Alien class
class Alien(pygame.sprite.Sprite):
    def __init__(self, type, x, y):
        super().__init__()
        #Defining alien attributes
        path = f"Graphics/alien_{type}.png"
        self.type = type
        self.image = pygame.image.load(path)
        self.rect = self.image.get_rect(topleft = (x, y))
    
    #Updating alien position
    def update(self, direction):
        self.rect.x += direction

#Mystery ship class
class MysteryShip(pygame.sprite.Sprite):
    def __init__(self, WIDTH, OFFSET):
        super().__init__()
        #Defining mystery ship attributes
        self.image = pygame.image.load("Graphics/mystery.png")
        self.WIDTH = WIDTH
        self.OFFSET = OFFSET

        x = random.choice([self.OFFSET/2, WIDTH + self.OFFSET/2 - self.image.get_width()])
        if x == self.OFFSET/2:
            self.speed = 3
        else:
            self.speed = -3

        self.rect = self.image.get_rect(topleft = (x, 90)) 

    #Updating mystery ship state
    def update(self):
        self.rect.x += self.speed
        if self.rect.right > self.WIDTH + self.OFFSET/2:
            self.kill()
        elif self.rect.left < self.OFFSET/2:
            self.kill()