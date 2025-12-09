import pygame
from sys import exit
import random

SCREEN_WIDTH = 1120
SCREEN_HEIGHT = 630


class Paddle(pygame.sprite.Sprite):
    def __init__(self, position, player_keys):
        super().__init__()
        surface = pygame.Surface((10, 70))
        surface.fill((255, 255, 255))
        self.image = surface
        self.rect = self.image.get_rect(center=(position))
        self.player_keys = player_keys

    def player_movement(self):
        if self.player_keys == 'arrows':
            self.upKey = pygame.K_UP
            self.downKey = pygame.K_DOWN
        if self.player_keys == 'letters':
            self.upKey = pygame.K_w
            self.downKey = pygame.K_s

        keys = pygame.key.get_pressed()
        if keys[self.upKey]:
            self.rect.y -= 10
        elif keys[self.downKey]:
            self.rect.y += 10

    def border(self):
        if self.rect.bottom > 630:
            self.rect.bottom = 630
        if self.rect.top < 0:
            self.rect.top = 0

    def update(self):
        self.player_movement()
        self.border()


class Ball(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        surface = pygame.Surface((25, 25))
        surface.fill((255, 255, 255))
        self.image = surface
        self.rect = self.image.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2))

        #Starting speed of ball
        x_speed = random.randint(-5, 5)
        y_speed = random.randint(-5, 5)
        zero_speed = x_speed == 0 and y_speed == 0
        vertical_speed = x_speed == 0 and y_speed != 0
        while zero_speed or vertical_speed:
            x_speed = random.randint(-5, 5)
            y_speed = random.randint(-5, 5)
        self.speed = [x_speed, y_speed]

    #Enables ball to move and bounce from top/bottom walls
    def movement(self):
        self.rect = self.rect.move(self.speed)
        if self.rect.top < 0 or self.rect.bottom > SCREEN_HEIGHT:
            self.speed[1] = -self.speed[1]

    #Ball bounces off paddles when collided with and speed increases
    def collision(self):
        collided = pygame.sprite.groupcollide(ball, player_group, False, False)

        #Changes direction
        if collided:

            self.speed[0] = -self.speed[0]

            if self.speed[0] < 10 or self.speed[0] > -10:
                if self.speed[0] < 0:
                    self.speed[0] -= 0.5
                else:
                    self.speed[0] += 0.5
            if self.speed[1] < 10 or self.speed[1] > -10:
                if self.speed[1] < 0:
                    self.speed[1] -= 0.5
                else:
                    self.speed[1] += 0.5

    #Increases score, recenters ball, and changes directon/speed of ball
    def score(self):
        global score_1, score_2

        if self.rect.left <= -200:
            score_1 += 1
            self.rect.center = (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
            self.speed = [random.choice([-5, -4, -3, 3, 4, 5]), random.choice([-5, -4, -3, 3, 4, 5])]
        if self.rect.right >= SCREEN_WIDTH + 200:
            score_2 += 1
            self.rect.center = (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
            self.speed = [random.choice([-5, -4, -3, 3, 4, 5]), random.choice([-5, -4, -3, 3, 4, 5])]

    def update(self):
        self.movement()
        self.collision()
        self.score()


#Parameters: message, color, size, position
class Text():
    def __init__(self, message, color, size, position):
        super().__init__()
        self.message = message
        self.color = color
        self.size = size
        self.position = position
        self.font = pygame.font.Font('freesansbold.ttf', self.size)

    def text_surface(self):
        self.surface = self.font.render(self.message, False, self.color)
        return self.surface

    def text_rect(self):
        self.rect = self.surface.get_rect(center=(self.position))
        return self.rect


pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pong")
clock = pygame.time.Clock()
score_1 = 0
score_2 = 0
running = True
home_screen = True
game_active = False
pause_screen = False

#Text
font = pygame.font.Font('freesansbold.ttf', 100)
#Home Screen
game_title = Text('Pong', (255, 255, 255), 100, (SCREEN_WIDTH / 2, 100))
play_button = Text('play', (255, 255, 255), 50, (SCREEN_WIDTH / 2, 350))
quit_button = Text('quit', (255, 255, 255), 50, (SCREEN_WIDTH / 2, 420))
#Game Active
pause_button = Text('pause', (255, 255, 255), 15, (30, 20))
#Pause Screen
continue_button = Text('continue', (255, 255, 255), 50, (SCREEN_WIDTH / 2, 350))
quit_game_button = Text('quit game', (255, 255, 255), 50, (SCREEN_WIDTH / 2, 420))

#Players
player_group = pygame.sprite.Group()
player_group.add(Paddle((50, 315), 'letters'))
player_group.add(Paddle((1070, 315), 'arrows'))

#PingPong Ball
ball = pygame.sprite.GroupSingle()
ball.add(Ball())

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    if home_screen:
        screen.fill((0, 0, 0))

        screen.blit(game_title.text_surface(), game_title.text_rect())
        screen.blit(play_button.text_surface(), play_button.text_rect())
        screen.blit(quit_button.text_surface(), quit_button.text_rect())

        #If user clicks play button, game starts
        if pygame.mouse.get_pressed(3)[0] and play_button.text_rect().collidepoint(pygame.mouse.get_pos()):
            game_active = True
            home_screen = False

        #If user clicks quit button, window closes
        if pygame.mouse.get_pressed(3)[0] and quit_button.text_rect().collidepoint(pygame.mouse.get_pos()):
            pygame.quit()
            exit()

    if game_active:
        screen.fill((0, 0, 0))

        #Score
        score_1_text = Text(f'Player 1: {score_2}', (255, 255, 255), 20, (100, 50))
        score_2_text = Text(f'Player 2: {score_1}', (255, 255, 255), 20, (SCREEN_WIDTH - 100, 50))
        screen.blit(score_1_text.text_surface(), score_1_text.text_rect())
        screen.blit(score_2_text.text_surface(), score_2_text.text_rect())

        #Players
        player_group.update()
        player_group.draw(screen)

        #Ball
        ball.update()
        ball.draw(screen)

        #Pause
        screen.blit(pause_button.text_surface(), pause_button.text_rect())
        if pygame.mouse.get_pressed(3)[0] and pause_button.text_rect().collidepoint(pygame.mouse.get_pos()):
            game_active = False
            pause_screen = True

    if pause_screen:
        screen.fill((0, 0, 0))
        score_1_text = Text(f'Player 1 Score: {score_2}', (255, 255, 255), 50, (300, 200))
        score_2_text = Text(f'Player 2 Score: {score_1}', (255, 255, 255), 50, (800, 200))
        screen.blit(score_1_text.text_surface(), score_1_text.text_rect())
        screen.blit(score_2_text.text_surface(), score_2_text.text_rect())

        #continue game
        screen.blit(continue_button.text_surface(), continue_button.text_rect())
        if pygame.mouse.get_pressed(3)[0] and continue_button.text_rect().collidepoint(pygame.mouse.get_pos()):
            game_active = True
            pause_screen = False

        #quit game -> go back to home screen
        screen.blit(quit_game_button.text_surface(), quit_game_button.text_rect())
        if pygame.mouse.get_pressed(3)[0] and quit_game_button.text_rect().collidepoint(pygame.mouse.get_pos()):
            score_1 = 0
            score_2 = 0
            pause_screen = False
            home_screen = True

    pygame.display.update()
    clock.tick(60)
