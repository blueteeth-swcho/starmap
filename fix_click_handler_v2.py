
def fix_click_handler_v2():
    with open('index.html', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    target_line_idx = -1
    for i, line in enumerate(lines):
        if "raycaster.intersectObjects(clickableObjects, false)" in line:
            target_line_idx = i
            break
            
    if target_line_idx == -1:
        print("Could not find target line 'raycaster.intersectObjects(clickableObjects, false)'")
        return

    # Replace false with true for recursive raycasting
    lines[target_line_idx] = lines[target_line_idx].replace("false", "true")
    
    # Now find "const obj = intersects[0].object;"
    obj_line_idx = -1
    for i in range(target_line_idx, target_line_idx + 20):
        if "const obj = intersects[0].object;" in lines[i]:
            obj_line_idx = i
            break
            
    if obj_line_idx != -1:
        # Replace "const obj" with "let obj"
        lines[obj_line_idx] = lines[obj_line_idx].replace("const obj", "let obj")
        
        # Insert the traversal logic after this line
        traversal_code = """                
                // Traverse up to find the main object with userData.type
                while (obj && !obj.userData.type && obj.parent) {
                    obj = obj.parent;
                }
                
                if (!obj || !obj.userData.type) return;
"""
        lines.insert(obj_line_idx + 1, traversal_code)
        
        with open('index.html', 'w', encoding='utf-8') as f:
            f.writelines(lines)
        print("Successfully updated click handler logic v2")
    else:
        print("Could not find 'const obj = intersects[0].object;'")

if __name__ == "__main__":
    fix_click_handler_v2()
