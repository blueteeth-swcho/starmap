import os

input_file = 'astro_data.js'
output_file = 'astro_data.js'

# New GALAXIES_DATA content
new_galaxies_data = """const GALAXIES_DATA = [
    {
        name: "Large Magellanic Cloud",
        ra: 5.39,
        dec: -69.75,
        mag: 0.9,
        size: 4.0,
        texture: './lmc.png'
    },
    {
        name: "Small Magellanic Cloud",
        ra: 0.88,
        dec: -72.8,
        mag: 2.7,
        size: 2.0,
        texture: './smc.png'
    },
    {
        name: "Andromeda Galaxy",
        ra: 0.71,
        dec: 41.26,
        mag: 3.44,
        size: 3.0,
        texture: './andromeda.png'
    },
    {
        name: "Triangulum Galaxy",
        ra: 1.56,
        dec: 30.66,
        mag: 5.72,
        size: 1.5,
        texture: './triangulum.png'
    }
];

// Export for module use
export { STARS_DATA, PLANETS_DATA, GALAXIES_DATA };
"""

try:
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Find the start of GALAXIES_DATA
    start_index = -1
    for i, line in enumerate(lines):
        if 'const GALAXIES_DATA = [' in line:
            start_index = i
            break
    
    if start_index != -1:
        # Keep everything before GALAXIES_DATA
        new_content = "".join(lines[:start_index]) + new_galaxies_data
        
        # Write to file (overwriting)
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"Successfully regenerated {output_file}")
    else:
        print("Could not find GALAXIES_DATA start")

except Exception as e:
    print(f"Error: {e}")
