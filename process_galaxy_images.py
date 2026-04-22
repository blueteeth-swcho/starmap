from PIL import Image
import base64
import io
import re
import os

def process_and_embed():
    images = {
        'Andromeda Galaxy': 'andromeda.png',
        'Triangulum Galaxy': 'triangulum.png'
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
            
        print(f"Processing {filename}...")
        # Open image and convert to RGBA
        try:
            img = Image.open(filename).convert("RGBA")
        except Exception as e:
            print(f"Failed to open {filename}: {e}")
            continue

        datas = img.getdata()
        
        newData = []
        for item in datas:
            # Calculate brightness
            brightness = (item[0] + item[1] + item[2]) / 3.0
            
            # Set alpha based on brightness. 
            # Darker pixels become more transparent.
            # We boost the alpha slightly so the galaxy itself remains visible.
            # If brightness is 0 (black), alpha is 0.
            # If brightness is 255 (white), alpha is 255.
            
            # Simple linear mapping with a threshold to ensure pure black is transparent
            if brightness < 10:
                alpha = 0
            else:
                # Smooth transition
                alpha = min(255, int(brightness * 1.2))
                
            newData.append((item[0], item[1], item[2], alpha))
            
        img.putdata(newData)
        
        # Save to buffer as PNG (required for transparency)
        buffered = io.BytesIO()
        img.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
        new_uri = f"data:image/png;base64,{img_str}"
        
        # Replace in HTML
        # Regex to find the specific galaxy's texture line
        # We look for the name, then follow until we hit texture: '...'
        # Note: The previous step might have changed it to data:image/jpeg, so we match any data URI
        
        pattern = r'(name:\s*"' + re.escape(name) + r'"[^}]*?texture:\s*\')[^\']*(\')'
        
        # Check if pattern exists first
        if re.search(pattern, content, flags=re.DOTALL):
            content = re.sub(pattern, f'\\1{new_uri}\\2', content, flags=re.DOTALL)
            print(f"Embedded processed {name} into index.html")
        else:
            print(f"Could not find data entry for {name} in index.html")

    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Finished updating index.html")

if __name__ == "__main__":
    process_and_embed()
