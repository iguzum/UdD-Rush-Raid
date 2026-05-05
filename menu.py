import pygame


class Button:
    def __init__(self, surface, center_x, start_y, width, height):
        self.surface = surface
        self.center_x = center_x
        self.start_y = start_y
        self.width = width
        self.height = height
        self.gap = 25   

        self.buttons = []  # (image, rect)

        images = [
            "assets/pics/Start.png",
            "assets/pics/Quit.png"
        ]

        current_y = self.start_y

        for path in images:
            image = self.load_and_scale(path)

            rect = image.get_rect()
            rect.center = (self.center_x, current_y)

            self.buttons.append((image, rect))

            current_y += self.height + self.gap

    def load_and_scale(self, path):
        img = pygame.image.load(path).convert_alpha()
        img = pygame.transform.scale(img, (self.width, self.height))
        return img

    def draw(self):
        for image, rect in self.buttons:
            self.surface.blit(image, rect)

    def check_click(self, mouse_pos):
        for i, (_, rect) in enumerate(self.buttons):
            if rect.collidepoint(mouse_pos):
                return i  # return index instead of string
        return None


class Menu:
    def __init__(self, surface):
        self.surface = surface

        self.background = pygame.image.load("assets/pics/background s_lg.png").convert_alpha()
        self.background = pygame.transform.scale(self.background, self.surface.get_size())
        self.title = pygame.image.load("assets/pics/title logo.png").convert_alpha()
        self.title = pygame.transform.scale(self.title, (700, 400))

        center_x = self.surface.get_width() // 2
        self.buttons = Button(surface, center_x, 450, 200, 60)

    def draw(self):
        self.surface.blit(self.background, (0, 0))
        self.surface.blit(self.title, (self.surface.get_width() // 2 - self.title.get_width() // 2, self.surface.get_height()//2 - 300))
        self.buttons.draw()

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            return self.buttons.check_click(event.pos)
        return None