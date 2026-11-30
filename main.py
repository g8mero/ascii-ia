from convert import image_to_ascii

import pygame
pygame.init()



imagePath = "assets/gradient-circle.png"
blockWidth = 4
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

char_cache = []

for i in range(len(ramp)):
    char_cache.append(font.render(ramp[i], True, (255, 255, 255)))

while True: 
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            quit(0)
    
    # clears screen
    screen.fill((0,0,0))

    for i in range(len(ascii_image)):
        for j in range(len(ascii_image[i])):
            
            character = ascii_image[i][j]

            index = ramp.index(character)
            rendered_character = char_cache[index]

            x = j * cell_width
            y = i * cell_height

            screen.blit(rendered_character, (x, y))
        
    pygame.display.flip()
    clock.tick(60)