#!/usr/bin/env python3
"""
Decode a base64-encoded image and save it to a file.
Useful when the image is provided as base64 string.
"""

import sys
import base64

def decode_base64_image(base64_string, output_path):
    """Decode a base64 string and save as an image file."""
    try:
        # Remove data URI prefix if present
        if ',' in base64_string:
            base64_string = base64_string.split(',')[1]
        
        # Decode the base64 string
        image_data = base64.b64decode(base64_string)
        
        # Save to file
        with open(output_path, 'wb') as f:
            f.write(image_data)
        
        print(f"✓ Successfully decoded and saved to: {output_path}")
        print(f"  Size: {len(image_data)} bytes")
        return True
        
    except Exception as e:
        print(f"Error decoding base64 image: {e}")
        return False

def main():
    if len(sys.argv) < 2:
        print("Usage: python decode_base64_image.py <base64_string> [output_path]")
        print("   or: python decode_base64_image.py <base64_file> [output_path]")
        print("\nExample:")
        print("  python decode_base64_image.py 'iVBORw0KGgo...' output.png")
        print("  python decode_base64_image.py base64.txt output.png")
        sys.exit(1)
    
    input_data = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else "source-floorplan.png"
    
    # Check if input is a file
    try:
        with open(input_data, 'r') as f:
            base64_string = f.read().strip()
            print(f"Reading base64 data from file: {input_data}")
    except (FileNotFoundError, IOError, OSError):
        base64_string = input_data
        print(f"Using base64 string from command line")
    
    success = decode_base64_image(base64_string, output_path)
    
    if success:
        print("\nNext steps:")
        print(f"  1. Verify: display {output_path}")
        print(f"  2. Process: ./process-apartment-floorplan.sh {output_path}")
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
