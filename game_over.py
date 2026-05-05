import pygame

class GameOver:
    def __init__(self, surface, score):
        self.surface = surface
        self.score =  score
        self.background = pygame.image.load("assets/pics/game over.png").convert_alpha()
        self.background = pygame.transform.scale(self.background, (self.surface.get_width(), self.surface.get_height()))
        self.score_background = pygame.image.load("assets/pics/score_background.png").convert_alpha()
        self.score_background = pygame.transform.scale(self.score_background, (350, 150))

        self.btn = pygame.image.load("assets/pics/Restart.png").convert_alpha()
        self.btn = pygame.transform.scale(self.btn, (200, 70))

        self.btn_rect = self.btn.get_rect(
            center=(self.surface.get_width() // 2, self.surface.get_height() // 2 + 230)
        )
        
        self.font = pygame.font.Font("assets/fonts/CutePixel.ttf", 100)  # default font, size 100
        self.score_text = self.font.render(f"{self.score}", True, (255,255,255))


    def draw(self):
        self.surface.blit(self.background, (0, 0))
        self.surface.blit(self.btn, self.btn_rect)
        self.surface.blit(self.score_background, ((self.surface.get_width()// 2 - self.score_background.get_width() // 2    ), self.surface.get_height() //2))
        self.surface.blit(self.score_text, (675, 385))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # left click
                if self.btn_rect.collidepoint(event.pos):
                    return True  # button clicked
        return False