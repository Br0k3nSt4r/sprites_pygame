import pygame
import sys

# Definimos colores constantes (RGB)
COLOR_ROJO = (255, 0, 0)
COLOR_AZUL = (0, 0, 255)

# 1. DEFINICIÓN DE LA CLASE (EL MOLDE)
# La clase CUADRADO hereda de pygame.sprite.Sprite para obtener funciones de objetos gráficos[cite: 142, 179].
class CUADRADO(pygame.sprite.Sprite):
    def __init__(self):
        # Llamamos al inicializador de la clase padre (Sprite) para que funcione correctamente[cite: 147, 181].
        pygame.sprite.Sprite.__init__(self)
        
        # Atributo 'image': Define la apariencia (un cuadrado de 80x80 píxeles)[cite: 153, 182].
        self.image = pygame.Surface((80, 80))
        self.image.fill(COLOR_ROJO) # Pintamos el cuadrado de rojo[cite: 154, 183].
        
        # Atributo 'rect': Define la posición y dimensiones del objeto[cite: 155, 184].
        self.rect = self.image.get_rect()
        self.rect.x = 200 # Posición inicial en X[cite: 156, 185].
        self.rect.y = 200 # Posición inicial en Y[cite: 157, 186].
        
        # Atributo personalizado: Cuántos píxeles se mueve por cada iteración[cite: 158, 187].
        self.DESPLAZAMIENTO = 3

    # 2. MÉTODO UPDATE (EL COMPORTAMIENTO)
    # Este método se encarga de la lógica de movimiento y colisiones con los bordes[cite: 164, 188].
    def update(self):
        # Movemos el cuadrado sumando el desplazamiento a su posición X[cite: 168, 189].
        self.rect.x += self.DESPLAZAMIENTO
        
        # Gestión de colisiones: Si toca el borde derecho (320px + 80px de ancho = 400px)[cite: 165, 190].
        if self.rect.x >= 320:
            self.rect.x = 320
            self.DESPLAZAMIENTO = -3 # Cambia de dirección hacia la izquierda[cite: 170, 193].
            
        # Si toca el borde izquierdo (0px)[cite: 166, 194].
        elif self.rect.x <= 0:
            self.rect.x = 0
            self.DESPLAZAMIENTO = 3 # Cambia de dirección hacia la derecha[cite: 173, 196].

# 3. CONFIGURACIÓN DEL JUEGO
pygame.init()
screen = pygame.display.set_mode((400, 400)) # Creamos la ventana de 400x400[cite: 206, 241].
background = pygame.Surface(screen.get_size()) # Superficie de fondo[cite: 207, 241].
background.fill(COLOR_AZUL) # Pintamos el fondo de azul[cite: 208, 241].
pygame.display.set_caption("El cuadrado que rebota") # Título de la ventana[cite: 210].

# 4. INSTANCIACIÓN Y GRUPOS (MEMORIA)
# Creamos un grupo para manejar todos los sprites de forma eficiente[cite: 214, 226].
all_sprites = pygame.sprite.Group()
# Creamos la instancia (objeto real en memoria) a partir de la clase[cite: 215, 228].
cuadrado = CUADRADO()
# Añadimos el objeto al grupo[cite: 216, 230].
all_sprites.add(cuadrado)

# 5. BUCLE PRINCIPAL
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Limpia la pantalla usando el fondo[cite: 220, 234].
    all_sprites.clear(screen, background)
    
    # Llama automáticamente al método update() de todos los sprites del grupo[cite: 220, 237].
    all_sprites.update()
    
    # Dibuja todos los sprites en su nueva posición[cite: 221, 239].
    all_sprites.draw(screen)
    
    # Actualiza la pantalla completa[cite: 222].
    pygame.display.flip()
    pygame.time.Clock().tick(60) # Controla la velocidad (60 cuadros por segundo).