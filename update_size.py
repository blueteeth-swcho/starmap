import re

def update_galaxy_size():
    html_path = 'index.html'
    
    try:
        with open(html_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace size: 3.0 with size: 9.0 for galaxies
        # We look for the specific pattern in the GALAXIES_DATA section
        new_content = re.sub(r'size:\s*3\.0,', 'size: 9.0,', content)
        
        if content == new_content:
            print("No changes made. 'size: 3.0' might not be found or already updated.")
        else:
            with open(html_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print("Successfully updated galaxy size to 9.0 in index.html")
            
    except Exception as e:
        print(f"Error updating file: {e}")

if __name__ == "__main__":
    update_galaxy_size()
