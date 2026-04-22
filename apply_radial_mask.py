from PIL import Image, ImageDraw
import base64
import io
import re
import os
import math

def apply_radial_mask_and_embed():
    # Map galaxy names to their new image files
    images = {
        'Andromeda Galaxy': 'andromeda_full.png',
        'Triangulum Galaxy': 'triangulum_full.jpg'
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
        # Center of the gradient
        cx, cy = width / 2, height / 2
        # Max radius (distance to corner is too far, let's use min dimension to ensure circle fits)
        # Or better, use distance to edge to ensure fading happens within the image
        max_radius = min(width, height) / 2
        
        mask = Image.new('L', (width, height), 0)
        draw = ImageDraw.Draw(mask)
        
        # Draw radial gradient
        # We want center to be 255 (opaque) and edge to be 0 (transparent)
        # To optimize, we can iterate pixels or draw concentric circles. 
        # For better quality/performance on large images, let's use pixel access or a radial gradient generator.
        # Given these are galaxy images, a simple radial falloff from center is good.
        
        # Let's use a more efficient way for gradient:
        # Create a mesh of coordinates
        
        # Simple pixel iteration for the mask (might be slow for huge images, but fine for these)
        mask_data = []
        for y in range(height):
            for x in range(width):
                # Distance from center
                dx = x - cx
                dy = y - cy
                dist = math.sqrt(dx*dx + dy*dy)
                
                # Normalize distance: 0 at center, 1 at max_radius
                norm_dist = dist / max_radius
                
                if norm_dist < 0.5:
                    # Inner circle is fully opaque
                    alpha = 255
                elif norm_dist > 1.0:
                    # Outside circle is fully transparent
                    alpha = 0
                else:
                    # Fade out from 0.5 to 1.0
                    # Linear fade: (1.0 - norm_dist) / 0.5 * 255
                    # Smoothstep or power curve looks better
                    factor = (1.0 - norm_dist) / 0.5
                    alpha = int(factor * 255)
                
                mask_data.append(alpha)
        
        mask.putdata(mask_data)
        
        # Apply mask to image alpha channel
        # If image already has alpha, we multiply? Or just replace?
        # For these galaxy images, replacing alpha is usually what we want to hide the rectangular frame.
        # But if the source was transparent PNG (Andromeda), we should combine.
        
        source_r, source_g, source_b, source_a = img.split()
        
        # Combine existing alpha with new mask
        # Result alpha = (source_a * mask) / 255
        from PIL import ImageChops
        # ImageChops.multiply requires same mode. mask is L. source_a is L.
        final_alpha = ImageChops.multiply(source_a, mask)
        
        # Recombine
        img.putalpha(final_alpha)
        
        # Save to buffer as PNG
        buffered = io.BytesIO()
        img.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
        new_uri = f"data:image/png;base64,{img_str}"
        
        # Replace in HTML
        pattern = r'(name:\s*"' + re.escape(name) + r'"[^}]*?texture:\s*\')[^\']*(\')'
        
        if re.search(pattern, content, flags=re.DOTALL):
            content = re.sub(pattern, f'\\1{new_uri}\\2', content, flags=re.DOTALL)
            print(f"Embedded processed {name} into index.html")
        else:
            print(f"Could not find data entry for {name} in index.html")

    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Finished updating index.html")

if __name__ == "__main__":
    apply_radial_mask_and_embed()
