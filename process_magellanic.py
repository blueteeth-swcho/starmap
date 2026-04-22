from PIL import Image, ImageDraw, ImageChops
import base64
import io
import re
import os
import math

def apply_radial_mask_and_embed():
    # Map galaxy names to their image files
    images = {
        'Large Magellanic Cloud': 'lmc.png',
        'Small Magellanic Cloud': 'smc.png'
    }
    
    html_path = 'index.html'
    
    if not os.path.exists(html_path):
        print("index.html not found")
        return

    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()

    for name, filename in images.items():
        if not os.path.exists(filename):
            print(f"File not found: {filename}")
            continue
            
        print(f"Processing {filename} for {name}...")
        try:
            img = Image.open(filename).convert("RGBA")
        except Exception as e:
            print(f"Failed to open {filename}: {e}")
            continue

        width, height = img.size
        
        # Create a radial gradient mask
        cx, cy = width / 2, height / 2
        max_radius = min(width, height) / 2
        
        mask = Image.new('L', (width, height), 0)
        
        mask_data = []
        for y in range(height):
            for x in range(width):
                dx = x - cx
                dy = y - cy
                dist = math.sqrt(dx*dx + dy*dy)
                
                norm_dist = dist / max_radius
                
                if norm_dist < 0.4:
                    alpha = 255
                elif norm_dist > 0.9:
                    alpha = 0
                else:
                    # Fade out
                    factor = (0.9 - norm_dist) / 0.5
                    alpha = int(factor * 255)
                
                mask_data.append(alpha)
        
        mask.putdata(mask_data)
        
        source_r, source_g, source_b, source_a = img.split()
        final_alpha = ImageChops.multiply(source_a, mask)
        img.putalpha(final_alpha)
        
        buffered = io.BytesIO()
        img.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
        new_uri = f"data:image/png;base64,{img_str}"
        
        # Replace in HTML
        # We look for the specific galaxy entry and replace its texture
        # The pattern needs to be robust to match the multiline structure
        # We'll search for name: "Galaxy Name" ... texture: '...'
        
        # Construct a regex that finds the specific galaxy block
        # We assume the structure is name: "Name", ... texture: '...'
        
        # A safer approach might be to find the name, then find the next texture: '...'
        
        pattern = r'(name:\s*"' + re.escape(name) + r'"[^}]*?texture:\s*\')[^\']*(\')'
        
        match = re.search(pattern, content, flags=re.DOTALL)
        if match:
            content = re.sub(pattern, f'\\1{new_uri}\\2', content, flags=re.DOTALL)
            print(f"Embedded processed {name} into index.html")
        else:
            print(f"Could not find data entry for {name} in index.html")
            # Debug print
            # print(content[content.find(name):content.find(name)+500])

    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Finished updating index.html")

if __name__ == "__main__":
    apply_radial_mask_and_embed()
