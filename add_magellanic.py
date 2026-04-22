#!/usr/bin/env python3
"""
Generate synthetic galaxy textures and append them to astro_data.js
"""
import base64
import io
import math
import random
import re
from PIL import Image, ImageDraw, ImageFilter

def generate_galaxy_texture(name, width=256, height=256, color=(200, 220, 255)):
    # Create a new image with transparent background
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    center_x, center_y = width // 2, height // 2
    max_radius = min(width, height) // 2
    
    # Draw a radial gradient (simplified as concentric circles)
    for r in range(max_radius, 0, -1):
        alpha = int(255 * (1 - (r / max_radius)**0.5))
        # Add some noise/irregularity
        if random.random() > 0.9:
            alpha = max(0, alpha - 20)
            
        current_color = color + (alpha,)
        
        # Irregular shape for Magellanic clouds
        irregularity = 0
        if "Magellanic" in name:
            irregularity = random.randint(-5, 5)
            
        draw.ellipse((center_x - r + irregularity, center_y - r + irregularity, 
                      center_x + r + irregularity, center_y + r + irregularity), 
                     fill=current_color)

    # Apply blur to soften
    img = img.filter(ImageFilter.GaussianBlur(radius=10))
    
    # Add some bright stars/clusters
    for _ in range(20):
        x = random.randint(center_x - 50, center_x + 50)
        y = random.randint(center_y - 50, center_y + 50)
        draw.ellipse((x-2, y-2, x+2, y+2), fill=(255, 255, 255, 200))
        
    return img

def image_to_base64(img):
    buffered = io.BytesIO()
    img.save(buffered, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buffered.getvalue()).decode()

# Generate LMC
print("Generating LMC texture...")
lmc_img = generate_galaxy_texture("Large Magellanic Cloud", color=(220, 230, 255))
lmc_b64 = image_to_base64(lmc_img)

# Generate SMC
print("Generating SMC texture...")
smc_img = generate_galaxy_texture("Small Magellanic Cloud", color=(200, 210, 240))
smc_b64 = image_to_base64(smc_img)

# Read astro_data.js
astro_file = "/Users/swcho/Documents/ 별자리/astro_data.js"
with open(astro_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Prepare new entries
new_entries = f"""
            {{
                name: "Large Magellanic Cloud",
                ra: 5.39,
                dec: -69.75,
                mag: 0.9,
                size: 5.0,
                texture: '{lmc_b64}'
            }},
            {{
                name: "Small Magellanic Cloud",
                ra: 0.88,
                dec: -72.8,
                mag: 2.7,
                size: 3.0,
                texture: '{smc_b64}'
            }},
"""

# Insert into GALAXIES_DATA array
# We look for the closing bracket of the array
if "const GALAXIES_DATA = [" in content:
    # Find the last closing bracket of the array
    # This is a bit tricky with regex, so let's find the last occurrence of "texture:" and then the closing brace and comma
    
    # Simpler approach: Find the end of the array definition
    # The file ends with export { ... }; so we can look for that
    
    split_point = content.rfind("];")
    if split_point != -1:
        new_content = content[:split_point] + new_entries + content[split_point:]
        
        with open(astro_file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print("✅ Successfully added LMC and SMC to astro_data.js")
    else:
        print("❌ Could not find closing bracket of GALAXIES_DATA")
else:
    print("❌ GALAXIES_DATA not found in file")
