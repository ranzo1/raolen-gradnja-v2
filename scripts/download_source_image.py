#!/usr/bin/env python3
"""
Helper script to download the source floorplan image from a URL.
This can be used when the image is hosted on GitHub or another location.
"""

import sys
import urllib.request
import os

def download_image(url, output_path):
    """Download an image from a URL."""
    print(f"Downloading from: {url}")
    print(f"Saving to: {output_path}")
    
    try:
        # Add headers to mimic a browser request
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        req = urllib.request.Request(url, headers=headers)
        
        with urllib.request.urlopen(req) as response:
            if response.status != 200:
                print(f"Error: HTTP {response.status}")
                return False
            
            data = response.read()
            
            with open(output_path, 'wb') as f:
                f.write(data)
            
            print(f"✓ Successfully downloaded {len(data)} bytes")
            return True
            
    except Exception as e:
        print(f"Error downloading image: {e}")
        return False

def main():
    if len(sys.argv) < 2:
        print("Usage: python download_source_image.py <url> [output_path]")
        print("\nExample:")
        print("  python download_source_image.py https://example.com/floorplan.png")
        print("  python download_source_image.py https://example.com/floorplan.png source-floorplan.png")
        sys.exit(1)
    
    url = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else "source-floorplan.png"
    
    success = download_image(url, output_path)
    
    if success:
        print("\n✓ Image downloaded successfully!")
        print(f"\nNext steps:")
        print(f"  1. Verify the image: display {output_path}")
        print(f"  2. Process it: ./process-apartment-floorplan.sh {output_path}")
    else:
        print("\n✗ Failed to download image")
        sys.exit(1)

if __name__ == "__main__":
    main()
