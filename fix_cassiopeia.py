
def add_gamma_cassiopeiae():
    html_path = 'index.html'
    
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if Gamma Cassiopeiae is already there
    if 'Gamma Cassiopeiae' in content or 'Navi' in content:
        print("Gamma Cassiopeiae already exists")
        return

    # We want to insert it after "Schedar" or before "Caph" to keep it grouped
    # Let's find Schedar entry
    target_star = 'name: "Schedar"'
    
    if target_star not in content:
        print("Could not find Schedar to insert after")
        return
        
    # Define Gamma Cassiopeiae data
    # Gamma Cas: RA 0.93h, Dec 60.72, Mag 2.15, Const Cassiopeia
    gamma_cas = """
            { name: "Navi", ra: 0.93, dec: 60.72, mag: 2.15, const: "Cassiopeia", color: 0xaaccff, distance: 550, spectral: "B0.5IVe", lum: 40000, radius: 10, temp: 25000, desc: "카시오페이아자리의 감마별로, 'Navi'라는 별칭을 가지고 있습니다. 변광성으로 밝기가 변합니다." },"""
    
    # Insert after the line containing Schedar
    lines = content.splitlines()
    new_lines = []
    inserted = False
    
    for line in lines:
        new_lines.append(line)
        if target_star in line and not inserted:
            new_lines.append(gamma_cas)
            inserted = True
            
    if inserted:
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(new_lines))
        print("Added Gamma Cassiopeiae (Navi) to index.html")
    else:
        print("Failed to insert Gamma Cassiopeiae")

if __name__ == "__main__":
    add_gamma_cassiopeiae()
