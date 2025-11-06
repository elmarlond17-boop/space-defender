import pygame

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.width, self.height = screen.get_size()
        
        # Fuentes
        self.title_font = pygame.font.Font(None, 72)
        self.option_font = pygame.font.Font(None, 48)
        
        # Opciones del menú
        self.options = ["Jugar", "Salir"]
        self.selected_option = 0
        
        # Colores
        self.title_color = (0, 255, 255)
        self.selected_color = (255, 255, 0)
        self.normal_color = (200, 200, 200)
    
    def handle_events(self, event):
        """Maneja eventos del menú"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_option = (self.selected_option - 1) % len(self.options)
            elif event.key == pygame.K_DOWN:
                self.selected_option = (self.selected_option + 1) % len(self.options)
            elif event.key == pygame.K_RETURN:
                if self.selected_option == 0:  # Jugar
                    return "playing"
                elif self.selected_option == 1:  # Salir
                    pygame.quit()
                    exit()
        return "menu"
    
    def draw(self):
        """Dibuja el menú"""
        # Título
        title_text = self.title_font.render("SPACE DEFENDER", True, self.title_color)
        title_rect = title_text.get_rect(center=(self.width//2, self.height//4))
        self.screen.blit(title_text, title_rect)
        
        # Opciones
        for i, option in enumerate(self.options):
            color = self.selected_color if i == self.selected_option else self.normal_color
            option_text = self.option_font.render(option, True, color)
            option_rect = option_text.get_rect(center=(self.width//2, self.height//2 + i * 60))
            self.screen.blit(option_text, option_rect)
        
        # Instrucciones
        inst_font = pygame.font.Font(None, 24)
        instructions = [
            "Controles: ← → para moverse, ESPACIO para disparar",
            "ESC para volver al menú"
        ]
        
        for i, instruction in enumerate(instructions):
            inst_text = inst_font.render(instruction, True, (150, 150, 150))
            self.screen.blit(inst_text, (self.width//2 - inst_text.get_width()//2, 
                                        self.height - 100 + i * 30))
            