import numpy as np
import random
import sys

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# Decoration symbols - colorful ornaments and lights
ornaments = ['O', 'o', '@', '#', '$', '%', '&', 'Q', 'Q']
lights = ['+', '.', '^']
garland = ['-', '=', '~']

def create_tree_layer(width, indent, layer_num):
    """Create a single layer of the tree with decorations"""
    layer = ''
    
    # Add garland every few layers
    is_garland_layer = (layer_num % 4 == 2) and layer_num > 3
    
    for i in range(width):
        if i == 0 or i == width - 1:
            layer += '*'
        elif is_garland_layer and i % 3 == 0:
            layer += random.choice(garland)
        elif random.random() < 0.28:  # 28% chance of ornament
            layer += random.choice(ornaments)
        elif random.random() < 0.18:  # 18% chance of light
            layer += random.choice(lights)
        else:
            layer += '*'
    return ' ' * indent + layer

# Tree parameters
tree_height = 25
base_width = 1

# Create tree layers with decorations
for layer in range(tree_height):
    width = base_width + layer * 2
    indent = tree_height - layer
    print(create_tree_layer(width, indent, layer))

# Trunk using ' ||| ' format
trunk_height = 4
trunk_indent = tree_height - 1  # Center the ' || ' trunk
for _ in range(trunk_height):
    print(' ' * trunk_indent + ' ||| ')

# Supporting tray '\=====/'
tray_indent = tree_height - 4
print(' ' * tray_indent + '\\=========/')
tray_indent = tree_height - 8
print(' ' * tray_indent + '\\=================/')

# Decorative message with extra flair
print('\n' + ' ' * (tree_height - 8) + '=' * 18)
print(' ' * (tree_height - 9) + '  Merry Christmas!  ')
print(' ' * (tree_height - 8) + '=' * 18)