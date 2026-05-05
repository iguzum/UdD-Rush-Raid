import pygame

class Timer:
    def __init__(self, surface):
        self.surface = surface
        self.font = pygame.font.Font('assets/fonts/CutePixel.ttf', 60)
        self.image_indicator = pygame.image.load('assets/pics/high score.png').convert_alpha()
        self.image_indicator = pygame.transform.scale(self.image_indicator, (60, 60))

        self.running = False
        self.start_time = 0
        self.elapsed_time = 0

        self.round_num = 1
        self.times = []

    def start(self):
        if not self.running:
            self.running = True
            self.start_time = pygame.time.get_ticks() - self.elapsed_time

    def pause(self):
        if self.running:
            self.running = False
            self.elapsed_time = pygame.time.get_ticks() - self.start_time

            seconds = self.elapsed_time / 1000
            self.times.append(f"Round {self.round_num}: {seconds:.2f}s")
            self.round_num += 1

    def restart(self):
        self.running = False
        self.start_time = 0
        self.elapsed_time = 0
        self.times = []
        self.round_num = 1

    def update(self):
        if self.running:
            self.elapsed_time = pygame.time.get_ticks() - self.start_time

    def draw(self):
        # Convert to seconds
        seconds = self.elapsed_time / 1000

        # Main timer text
        timer_text = self.font.render(f"{int(seconds)}", True, (0, 0, 0))
        self.surface.blit(self.image_indicator, (self.surface.get_width() - 330, 20))
        self.surface.blit(timer_text, (self.surface.get_width() - 250, 20))

        # Draw previous rounds
        for time in self.times[-1:]:  # Show the current round only
            small_text = self.font.render(time, True, (255, 255, 255))
            self.surface.blit(small_text, (self.surface.get_width() - 250, 35))
