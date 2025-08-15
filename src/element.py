

import pygame

class Element:

    def __init__(self, image: str, spawing_x, spawing_y) -> None:

        self.status = True # True -> Active, False -> Disabled 

        self.width, self.height = 50, 50 # DO IT DINAMICALLY! --------------------------------------
        self.image = pygame.transform.scale(pygame.image.load(image).convert_alpha(), (self.width, self.height))
        self.current_direction = None 
        self.rect = self.image.get_rect(topleft=(spawing_x, spawing_y))

        self.hitbox = spawing_x + self.width, spawing_y + self.height

        


    def spawn(self, screen):
        screen.blit(self.image, self.rect)

    def get_current_position(self):
        return self.rect.x, self.rect.y
   
    def set_current_position(self, x, y):
        self.rect.x = x
        self.rect.y = y
    
    def get_current_direction(self):
        return self.current_direction

    def set_current_direction(self, x,y):
        self.current_direction = x,y

    def set_status(self, status: bool):
        self.status = status

    def get_status(self):
        return self.status
