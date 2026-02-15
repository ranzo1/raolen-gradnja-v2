#!/usr/bin/env python3
"""
Interactive script to help process the floorplan.
This script guides the user through the processing steps.
"""

import os
import sys
from pathlib import Path

def print_header(text):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(text)
    print("=" * 60 + "\n")

def check_source_image():
    """Check if source image exists."""
    possible_paths = [
        "source-floorplan.png",
        "source-floorplan.jpg",
        "source-floorplan.jpeg",
        "public/source-floorplan.png",
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return path
    
    return None

def main():
    print_header("Apartment C71-C77 Floorplan Processing Assistant")
    
    # Check for source image
    source_path = check_source_image()
    
    if source_path:
        print(f"✓ Found source image: {source_path}")
        print(f"\nProcessing this image...")
        
        # Run the processing script
        output_path = "public/objects/apartment-c71-c77.png"
        cmd = f"python3 scripts/process_floorplan.py {source_path} {output_path}"
        
        print(f"Command: {cmd}\n")
        os.system(cmd)
        
    else:
        print("✗ No source floorplan image found.")
        print("\nPlease provide the source image in one of the following ways:")
        print("\n1. Download from URL:")
        print("   python3 scripts/download_source_image.py <url>")
        print("\n2. Copy manually:")
        print("   cp /path/to/your/floorplan.png source-floorplan.png")
        print("\n3. Specify path directly:")
        print("   python3 scripts/process_floorplan.py /path/to/source.png public/objects/apartment-c71-c77.png")
        print("\nFor more information, see:")
        print("  - FLOORPLAN_PROCESSING.md")
        print("  - SOURCE_IMAGE_INSTRUCTIONS.md")
        print("  - scripts/README.md")
        
        sys.exit(1)

if __name__ == "__main__":
    main()
