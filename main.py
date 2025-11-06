import pygame
import sys
from menu import Menu
from game import Game

def main():
    pygame.init()
    
    # Configuración de la pantalla
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 600
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Space Defender")
    
    # Colores
    BACKGROUND = (10, 10, 40)
    
    # Instancias
    menu = Menu(screen)
    game = Game(screen)
    
    # Estado del juego
    game_state = "menu"
    
    # Bucle principal
    running = True
    clock = pygame.time.Clock()
    
    while running:
        screen.fill(BACKGROUND)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if game_state == "menu":
                game_state = menu.handle_events(event)
            elif game_state == "playing":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    game_state = "menu"
                game.handle_events(event)
            elif game_state == "game_over":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    game = Game(screen)  # Reiniciar juego
                    game_state = "playing"
        
        # Dibujar según el estado
        if game_state == "menu":
            menu.draw()
        elif game_state == "playing":
            game.update()
            game.draw()
        elif game_state == "game_over":
            game.draw_game_over()
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
    