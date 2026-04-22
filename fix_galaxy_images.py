import base64
import re
import os

def fix_galaxy_images():
    html_path = 'index.html'
    andromeda_path = 'andromeda.png'
    triangulum_path = 'triangulum.png'
    
    if not os.path.exists(html_path):
        print(f"Error: {html_path} not found")
        return

    # Read the images and convert to base64 with JPEG mime type
    def get_jpeg_data_uri(file_path):
        if not os.path.exists(file_path):
            print(f"Warning: {file_path} not found")
            return None
        with open(file_path, 'rb') as img_file:
            encoded_string = base64.b64encode(img_file.read()).decode('utf-8')
        return f"data:image/jpeg;base64,{encoded_string}"

    andromeda_uri = get_jpeg_data_uri(andromeda_path)
    triangulum_uri = get_jpeg_data_uri(triangulum_path)

    if not andromeda_uri or not triangulum_uri:
        print("Failed to read image files")
        return

    try:
        with open(html_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # We need to replace the texture value for specific galaxies.
        # The structure is:
        # {
        #     name: "Andromeda Galaxy",
        #     ...
        #     texture: 'data:image/...'
        # }
        
        # Regex to match Andromeda's texture
        # We look for 'name: "Andromeda Galaxy"' then capture everything up to 'texture: ' and then the value
        # This is a bit complex with regex on a huge string. 
        # Alternatively, since we know the previous wrong URI starts with data:image/png and is huge,
        # and we know the location from previous views.
        
        # Let's try a safer approach using specific context.
        
        # Pattern for Andromeda
        # We assume the structure is consistent with what we viewed.
        # name: "Andromeda Galaxy", ... texture: '...'
        
        # We'll use a pattern that matches the name and then finds the next texture property
        
        pattern_andromeda = r'(name:\s*"Andromeda Galaxy"[^}]*?texture:\s*\')[^\']*(\')'
        replacement_andromeda = f'\\1{andromeda_uri}\\2'
        
        new_content = re.sub(pattern_andromeda, replacement_andromeda, content, flags=re.DOTALL)
        
        # Pattern for Triangulum
        pattern_triangulum = r'(name:\s*"Triangulum Galaxy"[^}]*?texture:\s*\')[^\']*(\')'
        replacement_triangulum = f'\\1{triangulum_uri}\\2'
        
        new_content = re.sub(pattern_triangulum, replacement_triangulum, new_content, flags=re.DOTALL)

        if content == new_content:
            print("No changes made. Patterns might not have matched.")
            # Debugging: print a snippet around Andromeda
            match = re.search(r'name:\s*"Andromeda Galaxy"', content)
            if match:
                print("Found Andromeda name at:", match.start())
                print("Context:", content[match.start():match.start()+200])
        else:
            with open(html_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print("Successfully fixed galaxy images in index.html")
            
    except Exception as e:
        print(f"Error updating file: {e}")

if __name__ == "__main__":
    fix_galaxy_images()
