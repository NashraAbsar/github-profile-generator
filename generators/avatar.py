import requests
import os
from config import USERNAME
def download_avatar():
    print("Downloading avatar...")

    avatar_url = f"https://github.com/{USERNAME}.png"
    print(f"URL: {avatar_url}")

    response = requests.get(avatar_url)

    print(f"Status Code: {response.status_code}")
    print(f"Content Type: {response.headers.get('Content-Type')}")

    os.makedirs("assets", exist_ok=True)

    avatar_path = os.path.join("assets", "avatar.png")

    with open(avatar_path, "wb") as file:
        file.write(response.content)

    print(f"Saved to: {avatar_path}")