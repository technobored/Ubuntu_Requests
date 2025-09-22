import requests
import os
import hashlib
from urllib.parse import urlparse

def get_filename_from_url(url):
    """Extract filename from URL or generate one."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    return filename if filename else "downloaded_image.jpg"

def is_duplicate(filepath, content):
    """Check if the image already exists by comparing hashes."""
    if os.path.exists(filepath):
        with open(filepath, "rb") as f:
            existing_hash = hashlib.md5(f.read()).hexdigest()
        new_hash = hashlib.md5(content).hexdigest()
        return existing_hash == new_hash
    return False

def fetch_image(url, save_dir="Fetched_Images"):
    """Fetch and save image from a given URL."""
    try:
        os.makedirs(save_dir, exist_ok=True)

        # Fetch with timeout and user-agent for safety
        headers = {"User-Agent": "UbuntuFetcher/1.0"}
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()  # Raise for HTTP errors

        # Content-Type precaution (only save images)
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: {url} (not an image, Content-Type={content_type})")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)

        # Prevent duplicates
        if is_duplicate(filepath, response.content):
            print(f"✗ Duplicate skipped: {filename}")
            return

        # Save image
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter image URL(s), separated by commas: ").split(",")

    for url in urls:
        url = url.strip()
        if url:
            fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
