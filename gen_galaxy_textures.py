#!/usr/bin/env python3
"""
Generate synthetic galaxy textures and output them as Base64 strings.
Uses standard libraries to avoid dependencies if possible, but PIL is standard in this env.
"""
import base64
import io
import math
import random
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
lmc_img = generate_galaxy_texture("Large Magellanic Cloud", color=(220, 230, 255))
lmc_b64 = image_to_base64(lmc_img)

# Generate SMC
smc_img = generate_galaxy_texture("Small Magellanic Cloud", color=(200, 210, 240))
smc_b64 = image_to_base64(smc_img)

# Print the data to be read by the agent
print("LMC_BASE64_START")
print(lmc_b64)
print("LMC_BASE64_END")

print("SMC_BASE64_START")
print(smc_b64)
print("SMC_BASE64_END")
