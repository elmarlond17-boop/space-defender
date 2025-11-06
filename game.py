import pygame
import random
from player import Player
from enemy import Enemy
from bullet import Bullet

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.width, self.height = screen.get_size()
        self.clock = pygame.time.Clock()
        
        # Jugador
        self.player = Player(self.width // 2, self.height - 100)
        
        # Grupos de sprites
        self.enemies = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        self.all_sprites = pygame.sprite.Group()
        
        self.all_sprites.add(self.player)
        
        # Puntuación y vidas
        self.score = 0
        self.lives = 3
        self.wave = 1
        
        # Tiempo
        self.last_enemy_spawn = 0
        self.enemy_spawn_delay = 1000  # ms
        
        # Fuente
        self.font = pygame.font.Font(None, 36)
        
        self.spawn_enemy_wave()
    
    def spawn_enemy_wave(self):
        """Función personalizada para generar una oleada de enemigos"""
        enemy_count = 5 + self.wave * 2
        for i in range(enemy_count):
            x = random.randint(50, self.width - 50)
            y = random.randint(-200, -50)
            enemy_type = random.choice(["normal", "fast", "tank"])
            enemy = Enemy(x, y, enemy_type)
            self.enemies.add(enemy)
            self.all_sprites.add(enemy)
    
    def handle_events(self, event):
        """Maneja los eventos del juego"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.shoot_bullet()
    
    def shoot_bullet(self):
        """Función personalizada para disparar"""
        bullet = Bullet(self.player.rect.centerx, self.player.rect.top)
        self.bullets.add(bullet)
        self.all_sprites.add(bullet)
    
    def check_collisions(self):
        """Función personalizada para detectar colisiones"""
        # Colisión balas-enemigos
        hits = pygame.sprite.groupcollide(self.enemies, self.bullets, False, True)
        for enemy, bullets in hits.items():
            enemy.take_damage()
            if enemy.health <= 0:
                self.score += enemy.points
                enemy.kill()
        
        # Colisión jugador-enemigos
        hits = pygame.sprite.spritecollide(self.player, self.enemies, True)
        for hit in hits:
            self.lives -= 1
            if self.lives <= 0:
                return "game_over"
        
        return "playing"
    
    def update(self):
        """Actualiza el estado del juego"""
        keys = pygame.key.get_pressed()
        self.player.update(keys, self.width)
        
        # Generar enemigos
        current_time = pygame.time.get_ticks()
        if current_time - self.last_enemy_spawn > self.enemy_spawn_delay and len(self.enemies) < 10:
            x = random.randint(50, self.width - 50)
            y = -50
            enemy_type = random.choice(["normal", "fast", "tank"])
            enemy = Enemy(x, y, enemy_type)
            self.enemies.add(enemy)
            self.all_sprites.add(enemy)
            self.last_enemy_spawn = current_time
        
        # Actualizar sprites
        self.enemies.update(self.width)
        self.bullets.update()
        
        # Verificar si necesitamos nueva oleada
        if len(self.enemies) == 0:
            self.wave += 1
            self.spawn_enemy_wave()
        
        # Verificar colisiones
        game_state = self.check_collisions()
        
        # Eliminar balas que salen de pantalla
        for bullet in self.bullets.copy():
            if bullet.rect.bottom < 0:
                bullet.kill()
    
    def draw(self):
        """Dibuja todos los elementos del juego"""
        self.all_sprites.draw(self.screen)
        
        # UI
        score_text = self.font.render(f"Puntuación: {self.score}", True, (255, 255, 255))
        lives_text = self.font.render(f"Vidas: {self.lives}", True, (255, 255, 255))
        wave_text = self.font.render(f"Oleada: {self.wave}", True, (255, 255, 255))
        
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(lives_text, (10, 50))
        self.screen.blit(wave_text, (10, 90))
    
    def draw_game_over(self):
        """Dibuja pantalla de game over"""
        game_over_font = pygame.font.Font(None, 72)
        restart_font = pygame.font.Font(None, 36)
        
        game_over_text = game_over_font.render("GAME OVER", True, (255, 0, 0))
        score_text = self.font.render(f"Puntuación Final: {self.score}", True, (255, 255, 255))
        restart_text = restart_font.render("Presiona R para reiniciar", True, (255, 255, 255))
        
        self.screen.blit(game_over_text, (self.width//2 - game_over_text.get_width()//2, self.height//2 - 50))
        self.screen.blit(score_text, (self.width//2 - score_text.get_width()//2, self.height//2 + 20))
        self.screen.blit(restart_text, (self.width//2 - restart_text.get_width()//2, self.height//2 + 70))

        