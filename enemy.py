import pygame
import random

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, enemy_type):
        super().__init__()
        self.enemy_type = enemy_type
        self.image = self.create_sprite()
        self.rect = self.image.get_rect(center=(x, y))
        
        # Configuración según tipo
        self.setup_enemy_stats()
    
    def setup_enemy_stats(self):
        """Función personalizada para configurar stats según tipo"""
        if self.enemy_type == "normal":
            self.speed = 3
            self.health = 1
            self.points = 10
            self.color = (255, 0, 0)  # Rojo
        elif self.enemy_type == "fast":
            self.speed = 6
            self.health = 1
            self.points = 20
            self.color = (255, 255, 0)  # Amarillo
        elif self.enemy_type == "tank":
            self.speed = 2
            self.health = 3
            self.points = 30
            self.color = (139, 0, 0)  # Rojo oscuro
    
    def create_sprite(self):
        """Crea el sprite del enemigo"""
        size = 40
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        # Dibujar enemigo según tipo
        if self.enemy_type == "normal":
            pygame.draw.circle(surface, (255, 0, 0), (20, 20), 18)
        elif self.enemy_type == "fast":
            points = [(20, 0), (0, 40), (40, 40)]
            pygame.draw.polygon(surface, (255, 255, 0), points)
        elif self.enemy_type == "tank":
            pygame.draw.rect(surface, (139, 0, 0), (5, 5, 30, 30))
        
        pygame.draw.circle(surface, (100, 100, 100), (15, 15), 5)  # Ojos
        pygame.draw.circle(surface, (100, 100, 100), (25, 15), 5)
        
        return surface
    
    def take_damage(self):
        """Función personalizada para recibir daño"""
        self.health -= 1
    
    def update(self, screen_width):
        """Actualiza posición del enemigo"""
        self.rect.y += self.speed
        
        # Movimiento lateral aleatorio
        if random.random() < 0.02:  # 2% de probabilidad cada frame
            self.rect.x += random.choice([-10, 10])
            self.rect.left = max(self.rect.left, 0)
            self.rect.right = min(self.rect.right, screen_width)
        
        # Si sale por abajo, reaparece arriba
        if self.rect.top > 600:
            self.rect.bottom = 0
            self.rect.x = random.randint(50, screen_width - 50)
            