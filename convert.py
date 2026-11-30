import PIL
import numpy as np

def image_to_ascii(image_path, block_width, aspect_ratio, ramp):

    # opens and displays image
    from PIL import Image
    img = Image.open(image_path)
    img = img.convert("RGB")

    arr = np.array(img) # converts image to array

    # computing luminance array

    arr = arr.astype(float)

    red = arr[:,:,0]
    green = arr[:,:,1]
    blue = arr[:,:,2]

    luminance = 0.299*(red)+0.587*(green)+0.114*(blue)

    shape = luminance.shape
    height, width = shape

    block_width = block_width
    block_height = round(int(block_width/aspect_ratio))

    columns = width//block_width
    rows = height//block_height
    ramp = ramp

    # loops through each row of ASCII characters
    rowList = [] 
    for i in range(rows):
        row = ""
        # loops through each column of blocks in the row of characters
        for j in range(columns):
            # finds the starting pixel row and columns for the block  to translate ASCII position into pixel region to compute mean luminance.
            starting_pixel_row =  i*block_height
            starting_pixel_column =  j*block_width
            # each row represents block_height rows of pixels
            
            # extract the block of brightness values from the luminance array
            # the first slice selects rows and the second selects columns
            
            block = luminance[starting_pixel_row:(starting_pixel_row+block_height), starting_pixel_column:(starting_pixel_column+block_width)]
            
            brightness = block.mean()

            # index determines which character represents the block
            index = int((brightness/256)*len(ramp))
            row = row + ramp[index]
        rowList.append(row)

    return rowList