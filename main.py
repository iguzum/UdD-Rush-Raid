import pygame
import sys
from player import Player
from obstacle import Spawner
from timer import Timer
from sound_effects import SoundEffects
import collision
from menu import Menu
from game_over import GameOver

class Game:
    # Game states (used to switch screens)
    MENU = 0
    GAME = 1
    GAME_OVER = 2

    def __init__(self):
        pygame.init()
        # Screen setup
        self.WIDTH = 1200
        self.HEIGHT = 700
        self.high_score = 0
        self.score = 0
        
    
        self.bg_x = 0
        self.score = 0
        self.bg_x = 0
        self.bg_speed = 5
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        # 1. Screen setup FIRST
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        
        # 2. Load the High Score image AFTER screen setup
        self.hs_img = pygame.image.load('assets/pics/high score.png').convert_alpha()
        self.hs_img = pygame.transform.scale(self.hs_img, (200, 80))


        # Background image
        self.background = pygame.image.load('assets/pics/background.png').convert_alpha()
        self.background = pygame.transform.scale(self.background, (self.WIDTH, self.HEIGHT))

        pygame.display.set_caption("UDD RUSH RAID")
        self.clock = pygame.time.Clock()
        self.running = True

        # Start at MENU screen
        self.state = Game.MENU

        # Game objects (created later when game starts)
        self.owl = None
        self.obstacle = None
        self.timer = None
        
        # Game over
        # self.game_over = GameOver(self.screen, self.timer.elapse_time)

        # Menu system
        self.menu = Menu(self.screen)

        # Background music
        self.background_music = SoundEffects('assets/music/background-music.mp3', volume=1.0)
        self.background_music.play(loop=True)

    # Create/reset all game objects when starting game
    def start_game(self):
        self.owl = Player(50, 450, 150, 220)
        self.obstacle = Spawner(1200, 570)
        self.timer = Timer(self.screen)

        # start timer when game begins
        self.timer.start()
        
        self.score = 0

    # Handle all inputs/events
    def handle_events(self):
        for event in pygame.event.get():

            # Quit game window
            if event.type == pygame.QUIT:
                self.running = False

            # GAME state input (player controls)
            if self.state == Game.GAME:
                self.owl.handle_input(event)

            # MENU state input (button clicks)
            elif self.state == Game.MENU:
                result = self.menu.handle_event(event)

                # Start game button
                if result == 0:
                    self.start_game()
                    self.state = Game.GAME

                # Quit button
                elif result == 1:
                    self.running = False

            # GAME OVER state (future use)
            elif self.state == Game.GAME_OVER:
                if self.game_over.handle_event(event):
                    self.start_game()
                    self.state = Game.GAME
                    print("restart pressed") # Debugging only

    # Update game logic (movement, collisions, timer)
    def update(self):
        if self.state == Game.GAME:

            # Update position and logic for all game objects
            self.owl.update()       # This makes the character move
            self.obstacle.update()  # This makes the obstacles move

            # Update obstacles movement/spawn
            self.obstacle.update()

            # Update timer
            self.timer.update()

            # Check collision between player and obstacles
            # Check if the current score is the new high score
            if self.score > self.high_score:
                self.high_score = self.score
            if collision.detect_collision(self.owl, self.obstacle.obstacles):

                final_score = int(self.timer.elapsed_time / 1000)  # or use self.score if you prefer
                self.game_over = GameOver(self.screen, final_score)
                self.state = Game.GAME_OVER

    # Draw everything on screen
    def draw(self):
        # Draw background first
        # Update background position
        self.bg_x -= self.bg_speed
        
        # Reset position to create a seamless loop
        if self.bg_x <= -1200:
            self.bg_x = 0
            # Render the current score and high score to the screen

        # Draw two copies of the background to fill the screen
        self.screen.blit(self.background, (self.bg_x, 0))
        self.screen.blit(self.background, (self.bg_x + 1200, 0))

        # Draw GAME screen
        if self.state == Game.GAME:
            self.owl.draw(self.screen)
            self.obstacle.draw(self.screen)
            self.timer.draw()

        # Draw MENU screen
        elif self.state == Game.MENU:
            self.menu.draw()

        # Draw GAME OVER screen (empty for now)
        elif self.state == Game.GAME_OVER:
            self.game_over.draw()

        pygame.display.update()

    # Main game loop
    def run(self):
        while self.running:
            self.clock.tick(60)  # FPS limit

            self.handle_events()  # input
            self.update()         # logic
            self.draw()           # render

        pygame.quit()
        sys.exit()
        
# Run the game
if __name__ == '__main__':
    Game().run()