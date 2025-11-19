import pygame

class Button:
    def __init__(self, text, x, y, width, height, action):
        self.rect = pygame.Rect(x, y, width, height)
        self.text: str = text
        self.action = action

    def draw(self, surface, font, mouse_pos):
        if self.rect.collidepoint(mouse_pos):
            color = (125, 125, 125)
        else:
            color = (255, 255, 255)
        
        pygame.draw.rect(surface, color, self.rect)

        text_surf = font.render(self.text, True, (0, 0, 0))
        text_rect = text_surf.get_rect(center = self.rect.center)

        surface.blit(text_surf, text_rect)

    def is_clicked(self, mouse_pos, mouse_pressed):
        return self.rect.collidepoint(mouse_pos) and mouse_pressed[0]