from convert import image_to_ascii
from particles import Particle

import pygame
pygame.init()

radius = 60
strength = 3
spring = 0.05
damping = 0.65
imagePath = "assets/rubiks-cube.jpeg"
blockWidth = 4
ramp = " .:-=+*#%@"
fontSize = 12

font = pygame.font.SysFont("consolas", fontSize)
cell_width, cell_height = font.size("@")
aspectRatio = cell_height / cell_width

char_cache = []

for i in range(len(ramp)):
    char_cache.append(font.render(ramp[i], True, (255, 255, 255)))

def buildImage():   

    ascii_image = image_to_ascii(imagePath, blockWidth, aspectRatio, ramp)

    window_width = len(ascii_image[0]) * cell_width
    window_height = len(ascii_image) * cell_height

    screen = pygame.display.set_mode((window_width, window_height))

    pygame.display.set_caption("Image to ASCII")

    particles = []

    for i in range(len(ascii_image)):
        for j in range(len(ascii_image[i])):
            if ascii_image[i][j] != " ":
                character = ascii_image[i][j]
                index = ramp.index(character)
                rendered_character = char_cache[index]
                
                x = j * cell_width
                y = i * cell_height
                
                particle = Particle(rendered_character,x,y)
                particles.append(particle)
    return (screen, particles)

screen, particles = buildImage()


clock = pygame.time.Clock()
while True: 
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            quit(0)
        elif event.type == pygame.DROPFILE:
            imagePath = event.file
            screen, particles = buildImage()
    
    # clears screen
    screen.fill((0,0,0))

    cursor = pygame.mouse.get_pos()
    cursor_x, cursor_y = cursor

    for i in range(len(particles)):
        particles[i].update(cursor_x, cursor_y, radius, strength, spring, damping)
        particles[i].draw(screen)
        
    pygame.display.flip()
    clock.tick(60)