import pygame

def detect_collision(owl, obstacles):
    for obstacle in obstacles:
        if owl.rect.colliderect(obstacle.rect):
            return True
        
def game_over(surface):
    surface.fill((0, 0, 0))
    font = pygame.font.Font('assets/fonts/CutePixel.ttf', 50)
    text = font.render('GAME OVER!', True, (255, 255, 255))
    surface.blit(text, (surface.get_width() // 2, surface.get_height() // 2))