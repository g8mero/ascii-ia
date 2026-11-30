from convert import image_to_ascii

import pygame
pygame.init()



imagePath = "assets/gradient-circle.png"
blockWidth = 4
aspectRatio = 2
ramp = " .:-=+*#%@"
fontSize = 12

font = pygame.font.SysFont("consolas", fontSize)
cell_width, cell_height = font.size("@")

aspectRatio = cell_height / cell_width

ascii_image = image_to_ascii(imagePath, blockWidth, aspectRatio, ramp)

window_width = len(ascii_image[0]) * cell_width
window_height = len(ascii_image) * cell_height

screen = pygame.display.set_mode((window_width, window_height))

pygame.display.set_caption("Image to ASCII")

clock = pygame.time.Clock()

while True: 
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            quit(0)
    
    # clears screen
    screen.fill((0,0,0))
    
    pygame.display.flip()
    clock.tick(60)
        
for i in range(len(ascii_art)):
    print(ascii_art[i])