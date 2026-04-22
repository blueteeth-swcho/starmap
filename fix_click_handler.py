
def fix_click_handler():
    target_block = """            raycaster.setFromCamera(mouse, camera);
            const intersects = raycaster.intersectObjects(clickableObjects, false); // Only check clickable, not children

            console.log('Click detected:', intersects.length, 'intersections');

            if (intersects.length > 0) {
                const obj = intersects[0].object;
                const infoDiv = document.getElementById('details');"""

    replacement_block = """            raycaster.setFromCamera(mouse, camera);
            const intersects = raycaster.intersectObjects(clickableObjects, true); // Recursive to hit children like glow

            console.log('Click detected:', intersects.length, 'intersections');

            if (intersects.length > 0) {
                let obj = intersects[0].object;
                
                // Traverse up to find the main object with userData.type
                while (obj && !obj.userData.type && obj.parent) {
                    obj = obj.parent;
                }
                
                if (!obj || !obj.userData.type) return;

                const infoDiv = document.getElementById('details');"""

    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Normalize line endings and whitespace for matching
    # Since exact matching might be tricky with indentation, let's try to be flexible
    # or just use the exact string from the view_file output
    
    if target_block in content:
        new_content = content.replace(target_block, replacement_block)
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(new_content)
        print("Successfully updated click handler logic")
    else:
        print("Could not find target block")
        # Try to find it with less context
        short_target = "const intersects = raycaster.intersectObjects(clickableObjects, false);"
        if short_target in content:
            print("Found short target, but full block mismatch. Attempting partial replace.")
            # This is risky, but let's try to construct the replacement manually if needed
            # For now, let's just report failure to match
        else:
            print("Could not find even the short target")

if __name__ == "__main__":
    fix_click_handler()
