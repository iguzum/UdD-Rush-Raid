import pygame


class Player:
    def __init__(self, x, y, width, height):
        self.width = width
        self.height = height

        # Position
        self.rect = pygame.Rect(x, y, width, height)

        # 🔥 LOAD FRAMES
        self.frames = [
            pygame.image.load('assets/pics/owl1.png').convert_alpha(),
            pygame.image.load('assets/pics/owl2.png').convert_alpha(),
            pygame.image.load('assets/pics/owl3.png').convert_alpha(),
            pygame.image.load('assets/pics/owl4.png').convert_alpha()
        ]

        # Resize all frames
        self.frames = [pygame.transform.scale(img, (width, height)) for img in self.frames]

        # Animation control
        self.frame_index = 0
        self.animation_speed = 0.2   # lower = slower animation

        self.image = self.frames[self.frame_index]

        # Physics
        self.gravity = 1.3
        self.jump_power = 25
        self.velocity_y = 0

        self.ground_y = y

    def draw(self, surface):
        surface.blit(self.image, self.rect)

    def update(self):
        # =======================
        # ANIMATION LOOP
        # =======================
        self.frame_index += self.animation_speed

        if self.frame_index >= len(self.frames):
            self.frame_index = 0

        self.image = self.frames[int(self.frame_index)]

        # =======================
        # GRAVITY
        # =======================
        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y

        if self.rect.y >= self.ground_y:
            self.rect.y = self.ground_y
            self.velocity_y = 0

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and self.rect.y == self.ground_y:
                self.velocity_y = -self.jump_power