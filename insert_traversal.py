
def insert_traversal_logic():
    with open('index.html', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    target_idx = -1
    for i, line in enumerate(lines):
        if "const obj = intersects[0].object;" in line:
            target_idx = i
            break
            
    if target_idx == -1:
        print("Could not find 'const obj = intersects[0].object;'")
        return

    # Check if logic is already there
    if "while (obj && !obj.userData.type" in lines[target_idx+1]:
        print("Traversal logic seems to be already present")
        return

    # Replace const with let
    lines[target_idx] = lines[target_idx].replace("const obj", "let obj")
    
    # Insert traversal logic
    traversal_code = """                
                // Traverse up to find the main object with userData.type
                while (obj && !obj.userData.type && obj.parent) {
                    obj = obj.parent;
                }
                
                if (obj && !obj.userData.type && obj.parent && obj.parent.userData.type) {
                    obj = obj.parent;
                }
                
                if (!obj || !obj.userData.type) return;
"""
    lines.insert(target_idx + 1, traversal_code)
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print("Successfully inserted traversal logic")

if __name__ == "__main__":
    insert_traversal_logic()
