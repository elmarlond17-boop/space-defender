import pygame

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = self.create_sprite()
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 8
    
    def create_sprite(self):
        """Función personalizada para crear el sprite del jugador"""
        surface = pygame.Surface((50, 50), pygame.SRCALPHA)
        
        # Dibujar nave espacial
        points = [
            (25, 0),    # Punta superior
            (0, 50),    # Esquina inferior izquierda
            (50, 50)    # Esquina inferior derecha
        ]
        
        pygame.draw.polygon(surface, (0, 255, 0), points)  # Cuerpo verde
        pygame.draw.polygon(surface, (255, 255, 255), points, 2)  # Borde blanco
        
        # Motor
        pygame.draw.rect(surface, (255, 100, 0), (20, 40, 10, 10))
        
        return surface
    
    def update(self, keys, screen_width):
        """Actualiza la posición del jugador"""
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        
        # Mantener dentro de pantalla
        self.rect.left = max(self.rect.left, 0)
        self.rect.right = min(self.rect.right, screen_width)
        