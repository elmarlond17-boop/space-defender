import pygame

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = self.create_sprite()
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 10
    
    def create_sprite(self):
        """Función personalizada para crear el sprite de la bala"""
        surface = pygame.Surface((4, 15), pygame.SRCALPHA)
        pygame.draw.rect(surface, (255, 255, 0), (0, 0, 4, 15))  # Bala amarilla
        pygame.draw.rect(surface, (255, 200, 0), (1, 1, 2, 13))  # Centro naranja
        return surface
    
    def update(self):
        """Actualiza posición de la bala"""
        self.rect.y -= self.speed
        