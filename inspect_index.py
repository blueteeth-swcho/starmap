
def inspect_line():
    with open('index.html', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    # Look around line 1338 (0-indexed 1337)
    # Since I modified the file with previous scripts (adding galaxies), line numbers might have shifted.
    # I'll search for "intersectObjects" first.
    
    target_idx = -1
    for i, line in enumerate(lines):
        if "intersectObjects" in line:
            target_idx = i
            break
            
    if target_idx != -1:
        print(f"Found at line {target_idx+1}")
        for i in range(target_idx-2, target_idx+5):
            if 0 <= i < len(lines):
                print(f"{i+1}: {repr(lines[i])}")
    else:
        print("Could not find 'intersectObjects'")

if __name__ == "__main__":
    inspect_line()
