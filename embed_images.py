import base64
import os

def embed_images():
    html_path = 'index.html'
    andromeda_path = 'andromeda.png'
    triangulum_path = 'triangulum.png'

    if not os.path.exists(html_path):
        print(f"Error: {html_path} not found")
        return

    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Function to get base64 data uri
    def get_data_uri(file_path):
        if not os.path.exists(file_path):
            print(f"Warning: {file_path} not found")
            return None
        with open(file_path, 'rb') as img_file:
            encoded_string = base64.b64encode(img_file.read()).decode('utf-8')
        return f"data:image/png;base64,{encoded_string}"

    # Embed Andromeda
    andromeda_uri = get_data_uri(andromeda_path)
    if andromeda_uri:
        content = content.replace("'andromeda.png'", f"'{andromeda_uri}'")
        print("Embedded Andromeda image")

    # Embed Triangulum
    triangulum_uri = get_data_uri(triangulum_path)
    if triangulum_uri:
        content = content.replace("'triangulum.png'", f"'{triangulum_uri}'")
        print("Embedded Triangulum image")

    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Updated index.html")

if __name__ == "__main__":
    embed_images()
