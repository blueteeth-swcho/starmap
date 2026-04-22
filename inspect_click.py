
def inspect_around_click():
    with open('index.html', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    start_idx = -1
    for i, line in enumerate(lines):
        if "if (intersects.length > 0)" in line:
            start_idx = i
            break
            
    if start_idx != -1:
        for i in range(start_idx, start_idx + 5):
            print(f"{i+1}: {repr(lines[i])}")
    else:
        print("Could not find 'if (intersects.length > 0)'")

if __name__ == "__main__":
    inspect_around_click()
