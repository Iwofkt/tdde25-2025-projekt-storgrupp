import pygame
from game.utils import image_loader


class Renderer:
    def __init__(self, screen, current_map):
        self.screen = screen
        self.current_map = current_map
        self.background = self.create_background()

    # -- Generate the background
    def create_background(self):
        background = pygame.Surface(self.screen.get_size())

        #   Copy the grass tile all over the level area
        for x in range(0, self.current_map.width):
            for y in range(0, self.current_map.height):
                # The call to the function "blit" will copy the image
                # contained in "images.grass" into the "background"
                # image at the coordinates given as the second argument
                background.blit(
                    image_loader.get_grass(),
                    (x * image_loader.TILE_SIZE, y * image_loader.TILE_SIZE)
                )

        return background

    # -- Update Display

    # Display the background on the screen
    def render(self, game_objects, lights_list, text_list, particle_list, boxes_list, tanks_list):
        self.screen.blit(self.background, (0, 0))

        # Update the display of the game objects on the screen
        for obj in game_objects:
            if obj in tanks_list:
                if obj.show:
                    obj.update_screen(self.screen)
            else:
                obj.update_screen(self.screen)
        
        # Update the display of the particles on the screen
        for particle in particle_list:
            particle.update_screen(self.screen)

        # Update the display of the boxes on the screen
        for box in boxes_list:
            box.update_screen(self.screen)

        # Update the display of the lights on the screen
        for light in lights_list:
            light.update_screen(self.screen)

        # Update the display of the text on the screen
        for text in text_list:
            text.update_screen(self.screen)

        


        # Redisplay the entire screen (see double buffer technique)
        pygame.display.flip()
