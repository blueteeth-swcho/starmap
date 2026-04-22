import re

input_file = 'astro_data.js'
output_file = 'astro_data_small.js'

try:
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Regex to find base64 strings and replace them
    # Pattern: texture: 'data:image/png;base64,[...]'
    # We'll replace it with texture: 'placeholder'
    
    # Be careful with the regex to match the quote correctly.
    # Assuming single quotes as seen in the file view.
    new_content = re.sub(r"texture:\s*'data:image/[^']+'", "texture: 'placeholder'", content)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print(f"Created {output_file} with size {len(new_content)} bytes")

except Exception as e:
    print(f"Error: {e}")
