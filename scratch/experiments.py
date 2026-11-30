import PIL
import numpy as np

# opens and displays image
from PIL import Image
rubiks = Image.open('./assets/rubiks-cube.jpeg')

circle = Image.open('./assets/gradient-circle.png')
circle = circle.convert("RGB")

arr = np.array(rubiks) # converts image to array

# computing luminance array

arr = arr.astype(float)

red = arr[:,:,0]
green = arr[:,:,1]
blue = arr[:,:,2]

luminance = 0.299*(red)+0.587*(green)+0.114*(blue)

print(luminance.shape) #(height, width), size of img. e.g (332, 249) for rubiks instead of (249,332))
print(luminance.min()) # 0 for cicle and rubiks because it has black
print(luminance.max()) #255 for circle because it has pure white 254.43 for rubiks as it doesn have pure white

shape = luminance.shape
height, width = shape

block_width = 4
block_height = 2*block_width # characters tend to be twice as tall as their width.


columns = width//block_width
rows = height//block_height
ramp = " .:-=+*#%@"

for i in range(rows):
    row = ""
    for j in range(columns):
        starting_pixel_row =  i*block_height
        starting_pixel_column =  j*block_width
        block = luminance[starting_pixel_row:(starting_pixel_row+8), starting_pixel_column:(starting_pixel_column+4)]
        brightness = block.mean()
        index = int((brightness/256)*10)
        row=row + ramp[index]
    print(row)


