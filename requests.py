#!/usr/bin/env python3

import requests
import os
from urllib.parse import urlparse, unquote
from pathlib import Path

def create_directory(directory_name="Fetched_Images"):
    """
    Create directory for storing fetched images with Ubuntu spirit.
    Respects existing community resources.
    """
    try:
        os.makedirs(directory_name, exist_ok=True)
        print(f"✓ Community space '{directory_name}' is ready for sharing")
        return True
    except Exception as e:
        print(f"✗ Could not create community space: {e}")
        return False

def extract_filename(url, content_type=None):
    """
    Extract or generate a respectful filename from the URL.
    Honors the original naming when possible.
    """
    parsed_url = urlparse(url)
    path = unquote(parsed_url.path)
    
    # Extract filename from URL path
    if path and '/' in path:
        filename = path.split('/')[-1]
        if filename and '.' in filename:
            return filename
    
    # Generate meaningful filename based on content type
    if content_type:
        extension = content_type.split('/')[-1]
        if extension in ['jpeg', 'png', 'gif', 'bmp', 'webp']:
            return f"community_image.{extension}"
    
    # Default fallback
    return "shared_image.jpg"

def fetch_image_from_community(url):
    """
    Respectfully connect to the global community and fetch shared resources.
    """
    print(f"\n🌍 Connecting to the community at: {url}")
    
    try:
        # Introduce ourselves respectfully to the community
        headers = {
            'User-Agent': 'Ubuntu-Image-Fetcher/1.0 (Community Minded Tool)'
        }
        
        # Make a respectful request to the community
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()  # Respect HTTP status codes
        
        # Acknowledge the community's response
        content_type = response.headers.get('content-type', '')
        if not content_type.startswith('image/'):
            print("✗ The community shared something that's not an image")
            return None
        
        print("✓ Community shared an image with us!")
        return response.content, content_type
        
    except requests.exceptions.HTTPError as e:
        print(f"✗ Community responded with: {e}")
    except requests.exceptions.ConnectionError:
        print("✗ Could not reach the community (connection failed)")
    except requests.exceptions.Timeout:
        print("✗ Community took too long to respond")
    except requests.exceptions.RequestException as e:
        print(f"✗ Unexpected issue connecting to community: {e}")
    except Exception as e:
        print(f"✗ Something unexpected happened: {e}")
    
    return None, None

def save_community_image(image_data, filename, directory="Fetched_Images"):
    """
    Save the community's gift for later appreciation and sharing.
    """
    try:
        filepath = Path(directory) / filename
        
        # Ensure we don't overwrite community contributions
        counter = 1
        original_filepath = filepath
        while filepath.exists():
            name_parts = original_filepath.stem, counter, original_filepath.suffix
            filepath = original_filepath.parent / f"{name_parts[0]}_{name_parts[1]}{name_parts[2]}"
            counter += 1
        
        # Save the community's contribution
        with open(filepath, 'wb') as f:
            f.write(image_data)
        
        file_size = len(image_data) / 1024  # Convert to KB
        print(f"✓ Saved community gift as: {filepath.name} ({file_size:.1f} KB)")
        return str(filepath)
        
    except Exception as e:
        print(f"✗ Could not preserve community gift: {e}")
        return None

def display_ubuntu_wisdom():
    """
    Share the wisdom of Ubuntu with the user.
    """
    wisdom = [
        "Ubuntu: I am because we are",
        "A person is a person through other people",
        "Community shapes our identity",
        "Sharing strengthens us all",
        "Respect connects us to the global family"
    ]
    
    print("\n" + "="*50)
    print("🦒 WISDOM OF UBUNTU 🦒")
    print("="*50)
    for i, message in enumerate(wisdom, 1):
        print(f"{i}. {message}")
    print("="*50)

def main():
    """
    Main community gathering function.
    """
    print("🦒 Welcome to Ubuntu Image Fetcher 🦒")
    print("Connecting our community to the global web community...")
    
    # Share Ubuntu wisdom
    display_ubuntu_wisdom()
    
    # Create our community space
    if not create_directory():
        return
    
    while True:
        print("\n" + "-"*40)
        url = input("\nPlease share a URL to an image (or 'quit' to exit): ").strip()
        
        if url.lower() in ['quit', 'exit', '']:
            print("\n🙏 Thank you for participating in our community!")
            print("The images are waiting in 'Fetched_Images' for sharing and appreciation.")
            break
        
        if not url.startswith(('http://', 'https://')):
            print("Please provide a complete URL (starting with http:// or https://)")
            continue
        
        # Connect to the community and fetch the image
        image_data, content_type = fetch_image_from_community(url)
        
        if image_data:
            # Prepare to save the community's gift
            filename = extract_filename(url, content_type)
            saved_path = save_community_image(image_data, filename)
            
            if saved_path:
                print(f"🎉 Success! The community's gift is preserved at: {saved_path}")
            else:
                print("😔 We couldn't preserve the community's gift properly")
        else:
            print("💔 The connection to the community didn't succeed this time")
        
        print("\n" + "~"*40)
        continue_choice = input("Would you like to fetch another image? (y/n): ").lower()
        if continue_choice not in ['y', 'yes']:
            print("\n🙏 Thank you for strengthening our community through sharing!")
            break

if __name__ == "__main__":
    main()