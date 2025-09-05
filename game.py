import pygame, random
from spaceship import Spaceship
from obstacle import Obstacle
from obstacle import grid
from alien import Alien
from alien import MysteryShip
from laser import Laser


#Game class to organize all game functionalities
class Game:
    def __init__(self, WIDTH, HEIGHT, OFFSET):
        #Defining game attributies
        self.OFFSET = OFFSET
        self.WIDTH = WIDTH
        self.HEIGHT = HEIGHT
        self.spaceship_group = pygame.sprite.GroupSingle()
        self.spaceship_group.add(Spaceship(self.WIDTH, self.HEIGHT, self.OFFSET))
        self.obstacles = self.create_obstacles()
        self.aliens_group = pygame.sprite.Group()
        self.create_aliens()
        self.aliens_direction = 1
        self.alien_lasers_group = pygame.sprite.Group()
        self.mystery_ship_group = pygame.sprite.GroupSingle()
        self.lives = 3
        self.run = True
        self.score = 0
        self.highscore = 0
        self.load_highscore()
        self.explosion_sound = pygame.mixer.Sound("Sounds/explosion.ogg")

        #Playing game music
        pygame.mixer.music.load("Sounds/music.ogg")
        pygame.mixer.music.play(-1)


    #Function to create obstacles for the spaceship to protect itself
    def create_obstacles(self):
        obstacle_width = len(grid[0]) * 3
        gap = (self.WIDTH + self.OFFSET - (4 * obstacle_width)) / 5
        obstacles = []
        for i in range(4):
            offset_x = (i + 1) * gap + i * obstacle_width
            obstacle = Obstacle(offset_x, self.HEIGHT - 100)
            obstacles.append(obstacle)
        return obstacles
    
    #Function to create aliens
    def create_aliens(self):
        for row in range(5):
            for column in range(11):
                x = 75 + column * 55
                y = 110 + row * 55

                if row == 0:
                    alien_type = 3
                elif row in (1, 2):
                    alien_type = 2
                else:
                    alien_type = 1

                alien = Alien(alien_type, x + self.OFFSET/2, y)
                self.aliens_group.add(alien)

    #Function to make aliens move horizontally
    def move_aliens(self):
        self.aliens_group.update(self.aliens_direction)

        alien_sprites = self.aliens_group.sprites()
        for alien in alien_sprites:
            if alien.rect.right >= self.WIDTH + self.OFFSET/2:
                self.aliens_direction = -1
                self.aliens_press(2)
            elif alien.rect.left <= self.OFFSET/2:
                self.aliens_direction = 1
                self.aliens_press(2)

    #Function to make alients move closer to the spaceship
    def aliens_press(self, distance):
        if self.aliens_group:
            for alien in self.aliens_group.sprites():
                alien.rect.y += distance


    #Function to make random aliens shoot
    def alien_shoots(self):
        if self.aliens_group.sprites():
            random_alien = random.choice(self.aliens_group.sprites())
            laser_sprite = Laser(random_alien.rect.center, -6, self.HEIGHT)
            self.alien_lasers_group.add(laser_sprite)
    
    #Function to create mystery ship
    def create_mystery_ship(self):
        self.mystery_ship_group.add(MysteryShip(self.WIDTH, self.OFFSET))


    #Function to check for collisions
    def check_for_collisions(self):
        #Spaceship laser collisions
        if self.spaceship_group.sprite.lasers_group:
            for laser_sprite in self.spaceship_group.sprite.lasers_group:
                
                aliens_hit = pygame.sprite.spritecollide(laser_sprite, self.aliens_group, True)
                if aliens_hit:
                    self.explosion_sound.play()
                    for alien in aliens_hit:
                        self.score += alien.type * 100
                        self.check_for_highscore()
                    laser_sprite.kill()
                
                if pygame.sprite.spritecollide(laser_sprite, self.mystery_ship_group, True):
                    self.explosion_sound.play()
                    self.score += 500
                    self.check_for_collisions()
                    laser_sprite.kill()
                
                for obstacle in self.obstacles:
                    if pygame.sprite.spritecollide(laser_sprite, obstacle.blocks_group, True):
                        laser_sprite.kill()

        #Aliens collisions
        if self.alien_lasers_group:
            for laser_sprite in self.alien_lasers_group:
                if pygame.sprite.spritecollide(laser_sprite, self.spaceship_group, False):
                    laser_sprite.kill()
                    self.lives -= 1
                    if self.lives == 0:
                        self.explosion_sound.play()
                        self.end_game()

                for obstacle in self.obstacles:
                    if pygame.sprite.spritecollide(laser_sprite, obstacle.blocks_group, True):
                        laser_sprite.kill()
        
        if self.aliens_group:
            for alien in self.aliens_group:
                for obstacle in self.obstacles:
                    pygame.sprite.spritecollide(alien, obstacle.blocks_group, True)

                if pygame.sprite.spritecollide(alien, self.spaceship_group, False):
                    self.end_game()
        
        #No aliens remaining, user wins
        else:
            self.end_game()

    #Function to end game
    def end_game(self):
        self.run = False

    #Function to reset game
    def reset(self):
        self.run = True
        self.lives = 3
        self.spaceship_group.sprite.reset()
        self.aliens_group.empty()
        self.alien_lasers_group.empty()
        self.create_aliens()
        self.mystery_ship_group.empty()
        self.obstacles = self.create_obstacles()

    #Function to update highscore
    def check_for_highscore(self):
        if self.score > self.highscore:
            self.highscore = self.score

            with open("highscore.txt", "w") as file:
                file.write(str(self.highscore))

    #Function to read highscore
    def load_highscore(self):
        try:
            with open("highscore.txt", "r") as file:
                self.highscore = int(file.read())
        except FileNotFoundError:
            self.highscore = 0