import pygame, sys, random
from game import Game

pygame.init()

#Defining the screen dimensions
WIDTH, HEIGHT = 750, 700
OFFSET = 50

GREY = (29, 29, 27)
YELLOW = (246, 216, 63)


#Defining text surfaces for text on screen
font = pygame.font.Font("Font/monogram.ttf", 40)
level_surface = font.render("LEVEL 01", False, YELLOW)
game_over_surface = font.render("GAME OVER", False, YELLOW)
level_passed_surface = font.render("LEVEL PASSED", False, YELLOW)
score_text_surface = font.render("SCORE", False, YELLOW)
highscore_text_surface = font.render("HIGH-SCORE", False, YELLOW)

screen = pygame.display.set_mode((WIDTH + OFFSET, HEIGHT + 2*OFFSET))
pygame.display.set_caption("Python Space Invaders")

clock = pygame.time.Clock()

game = Game(WIDTH, HEIGHT, OFFSET)

#Custom user event to constain shooting
SHOOT_LASER = pygame.USEREVENT
pygame.time.set_timer(SHOOT_LASER, 300)

#Sutom user event to randomly spawn mystery ship
MYSTERYSHIP = pygame.USEREVENT + 1
pygame.time.set_timer(MYSTERYSHIP, random.randint(4000, 8000))

#Game loop
while True:
    for event in pygame.event.get():

        #Exiting game
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == SHOOT_LASER and game.run:
            game.alien_shoots()
        if event.type == MYSTERYSHIP and game.run:
            game.create_mystery_ship()
            pygame.time.set_timer(MYSTERYSHIP, random.randint(4000, 8000))

        #Allowing game to be restarted by pressing 'r'
        keys = pygame.key.get_pressed()
        if keys[pygame.K_r] and game.run == False:
            game.reset()
    
    #Updating
    if game.run:
        game.spaceship_group.update()
        game.move_aliens()
        game.alien_lasers_group.update()
        game.mystery_ship_group.update()
        game.check_for_collisions()

    screen.fill(GREY)

    #Drawing the yellow border and line
    pygame.draw.rect(screen, YELLOW, (10, 10, 780, 780), 2, 0, 60, 60, 60, 60)
    pygame.draw.line(screen, YELLOW, (25, 730), (775, 730), 3)

    #Displaying level if game is running
    if game.run:
        screen.blit(level_surface, (625, 740, 50, 50))

    #Displaying 'game over' if player loses
    elif game.aliens_group:
        screen.blit(game_over_surface, (600, 740, 50, 50))

    #Displaying 'level passed' if player kills all aliens
    else:
        screen.blit(level_passed_surface, (575, 740, 50, 50))


    #Displaying remaining lives
    x = 50
    for life in range(game.lives):
        screen.blit(game.spaceship_group.sprite.image, (x, 745))
        x += 50

    #Displaying score
    screen.blit(score_text_surface, (50, 15, 50, 50))
    formatted_score = str(game.score).zfill(5)
    score_surface = font.render(str(formatted_score), False, YELLOW)
    screen.blit(score_surface, (50, 40, 50, 50))

    #Displaying high-score
    screen.blit(highscore_text_surface, (600, 15, 50, 50))
    formatted_highscore = str(game.highscore).zfill(5)
    highscore_surface = font.render(str(formatted_highscore), False, YELLOW)
    screen.blit(highscore_surface, (600, 40, 50, 50))

    #Drawing all game elements
    game.spaceship_group.draw(screen)
    game.spaceship_group.sprite.lasers_group.draw(screen)
    for obstacle in game.obstacles:
        obstacle.blocks_group.draw(screen)
    game.aliens_group.draw(screen)
    game.alien_lasers_group.draw(screen)
    game.mystery_ship_group.draw(screen) 

    pygame.display.update()
    #Acts as FPS
    clock.tick(60)