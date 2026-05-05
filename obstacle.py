import pygame
import random


# =======================
# OBSTACLE CLASS
# =======================
class Obstacle:
    def __init__(self, img_path, x, y):
        self.chosen_pic = img_path

        try:
            self.image = pygame.image.load(img_path).convert_alpha()
        except:
            self.image = pygame.image.load('assets/pics/obstacle.png').convert_alpha()

        # SIZE RULES
        if "cane" in img_path:
            self.image = pygame.transform.scale(self.image, (150, 50))
        else:
            self.image = pygame.transform.scale(self.image, (100, 100))

        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        self.speed = 7

    def update(self):
        self.rect.x -= self.speed

    def draw(self, surface):
        surface.blit(self.image, self.rect)


# =======================
# SPAWNER CLASS
# =======================
class Spawner:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        self.obstacles = []
        self.max_objects = 3
        self.gap = random.randint(500, 800)

        self.pics = [
            'assets/pics/obstacle.png',  # book
            'assets/pics/cane.png'       # cane
        ]

    def update(self):
        # spawn logic
        if len(self.obstacles) < self.max_objects:
            if not self.obstacles:
                self.spawn()
            else:
                last = self.obstacles[-1]
                if self.x - last.rect.x >= self.gap:
                    self.spawn()

        # update obstacles
        for obstacle in self.obstacles:
            obstacle.update()

        # remove off-screen
        self.obstacles = [o for o in self.obstacles if o.rect.right > 0]

    def spawn(self):
        img = random.choice(self.pics)

        # DEFAULT Y
        spawn_y = self.y

        # CANE ALWAYS AT 400px Y
        if "cane" in img:
            spawn_y = 300

        obstacle = Obstacle(img, self.x, spawn_y)
        self.obstacles.append(obstacle)

        # new gap
        self.gap = random.randint(500, 800)

    def draw(self, surface):
        for obstacle in self.obstacles:
            obstacle.draw(surface)