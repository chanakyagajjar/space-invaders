import pygame 
from laser import Laser

#Spaceship class
class Spaceship(pygame.sprite.Sprite):
    def __init__(self, WIDTH, HEIGHT, OFFSET):
        super().__init__()
        #Defining spaceship attributes
        self.OFFSET = OFFSET
        self.WIDTH = WIDTH
        self.HEIGHT = HEIGHT
        self.image = pygame.image.load("Graphics/spaceship.png")
        self.rect = self.image.get_rect(midbottom = ((self.WIDTH + self.OFFSET)/2, self.HEIGHT))
        self.speed = 6
        self.lasers_group = pygame.sprite.Group()
        self.laser_ready = True
        self.laser_time = 0
        self.laser_delay = 300
        self.laser_sound = pygame.mixer.Sound("Sounds/laser.ogg")

    #Function to assign controls to user input
    def get_user_input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed

        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed

        if keys[pygame.K_SPACE] and self.laser_ready:
            laser = Laser(self.rect.center, 5, self.HEIGHT)
            self.lasers_group.add(laser)
            self.laser_ready = False
            self.laser_time = pygame.time.get_ticks()
            self.laser_sound.play()

    #Function to update spaceship state
    def update(self):
        self.get_user_input()
        self.constrain_movement()
        self.lasers_group.update()
        self.reacharge_laser()

    #Function to constrain spaceship movement
    def constrain_movement(self):
        if self.rect.right > self.WIDTH + self.OFFSET/2:
            self.rect.right = self.WIDTH + self.OFFSET/2
        
        if self.rect.left < self.OFFSET/2:
            self.rect.left = self.OFFSET/2

    #Function to recharge lasers
    def reacharge_laser(self):
        if not self.laser_ready:
            current_time = pygame.time.get_ticks()
            if current_time - self.laser_time >= self.laser_delay:
                self.laser_ready = True

    #Function to reset spaceship state when game resets
    def reset(self):
        self.rect = self.image.get_rect(midbottom = ((self.WIDTH + self.OFFSET)/2, self.HEIGHT))
        self.lasers_group.empty()