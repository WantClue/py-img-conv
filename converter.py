import numpy as np
from PIL import Image

def rgb565_to_rgb888(value):
    r = (value & 0xF800) >> 11
    g = (value & 0x07E0) >> 5
    b = value & 0x001F
    
    r = (r * 255 // 31)
    g = (g * 255 // 63)
    b = (b * 255 // 31)
    
    return (r, g, b)

# Function to parse the data from the file
def parse_data(filename):
    with open(filename, 'r') as file:
        data = []
        for line in file:
            # Remove comments and split the line into individual values
            values = line.split('//')[0].strip().rstrip(',').split(', ')
            # Convert each value from hex string to integer
            data.extend([int(v, 16) for v in values if v])
    return data

# Parse the data from a file
data = parse_data('screen.txt')

# Set the dimensions of your image
width = 536  # Replace with actual width
height = 240  # Replace with actual height

# Convert RGB565 to RGB888
rgb_data = [rgb565_to_rgb888(pixel) for pixel in data]

# Create numpy array
arr = np.array(rgb_data, dtype=np.uint8).reshape((height, width, 3))

# Create image from array
img = Image.fromarray(arr)

# Save as PNG
img.save('output.png')

print("Image saved as output.png")
