import numpy as np
from PIL import Image

def rgb888_to_rgb565(r, g, b):
    r = (r >> 3) & 0x1F
    g = (g >> 2) & 0x3F
    b = (b >> 3) & 0x1F
    return (r << 11) | (g << 5) | b

def convert_png_to_rgb565(input_png, output_txt):
    # Open the PNG image
    img = Image.open(input_png)
    width, height = img.size

    # Convert image to RGB if it's not already
    if img.mode != 'RGB':
        img = img.convert('RGB')

    # Convert to numpy array
    img_array = np.array(img)

    # Convert RGB888 to RGB565
    rgb565_data = []
    for row in img_array:
        for pixel in row:
            r, g, b = pixel
            rgb565 = rgb888_to_rgb565(r, g, b)
            rgb565_data.append(rgb565)

    # Write the data to a text file
    with open(output_txt, 'w') as f:
        for i, value in enumerate(rgb565_data):
            if i % 16 == 0:
                f.write('    ')
            f.write(f'0x{value:04X}')
            if i < len(rgb565_data) - 1:
                f.write(', ')
            if (i + 1) % 16 == 0:
                f.write(f'   // 0x{i+1:04X} ({i+1}) pixels\n')
        
        # If the last line is not complete, add a newline
        if len(rgb565_data) % 16 != 0:
            f.write(f'   // 0x{len(rgb565_data):04X} ({len(rgb565_data)}) pixels\n')

    print(f"Conversion complete! Output saved to: {output_txt}")
    print(f"Image dimensions: {width}x{height}")

# Usage
input_png = 'screen.png'  # Replace with your input PNG file
output_txt = 'screen.txt'  # Replace with desired output file name

convert_png_to_rgb565(input_png, output_txt)
