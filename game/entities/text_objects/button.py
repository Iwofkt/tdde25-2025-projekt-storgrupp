import pygame

class Button:
    def __init__(self, text, x, y, width, height, action):
        self.rect = pygame.Rect(x, y, width, height)
        self.font: pygame.font.Font = pygame.font.SysFont("Garamond", 18)
        self.text: str = text
        self.text_obj: pygame.Surface = self.font.render(
            self.text, True, self.color
            )
        self.position: tuple[int, int] = (x, y)

        def draw(self, surface, font, mouse_pos):
            if self.rect.collidepoint(mouse_pos):
                color = (125, 125, 125)
            else:
                color = (255, 255, 255)
            
            pygame.draw.rect(surface, color, self.rect)

            text_surf = font.render(self.text, True, (0, 0, 0))
            text_rect = text_surf.get_rect(center = self.rect.center)

            surface.blit(text_surf, text_rect)

        #def om_klickad():
