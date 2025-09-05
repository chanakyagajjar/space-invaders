import pygame

#Laser Class
class Laser(pygame.sprite.Sprite):
    def __init__(self, position, speed, HEIGHT):
        super().__init__()
        #Defining laser attributes
        self.image = pygame.Surface((4, 15))
        self.image.fill((243, 216, 63))
        self.rect = self.image.get_rect(center = position)
        self.speed = speed
        self.HEIGHT = HEIGHT

    #Updating laser state
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y > self.HEIGHT + 15 or self.rect.y < 0:
            self.kill()