#!/usr/bin/env python3
"""
Floorplan Processing Script for Apartment C71-C77

This script processes the architectural drawing to extract and clean the floorplan
for apartment C71-C77 (lower portion of the building plan).

Requirements:
- Input: Source architectural drawing with apartment marked in red
- Output: Clean, production-ready floorplan suitable for client presentations

Features:
- Crops to the specific apartment area
- Enhances image quality and readability
- Maintains all essential information (room labels, dimensions, fixtures)
- Outputs high-resolution PNG file
"""

import sys
import os
from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
import cv2

def load_image(image_path):
    """Load the source floorplan image."""
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Source image not found: {image_path}")
    
    img = Image.open(image_path)
    print(f"Loaded image: {image_path}")
    print(f"Original size: {img.size}")
    print(f"Mode: {img.mode}")
    return img

def detect_red_outline(img):
    """
    Detect the red outline marking the apartment C71-C77 area.
    Returns the bounding box coordinates (left, top, right, bottom).
    """
    # Convert PIL Image to numpy array for OpenCV processing
    img_array = np.array(img.convert('RGB'))
    
    # Convert RGB to HSV for better red detection
    hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
    
    # Define range for red color (red appears in two ranges in HSV)
    # Lower red range (more permissive for various shades of red)
    lower_red1 = np.array([0, 50, 50])
    upper_red1 = np.array([10, 255, 255])
    # Upper red range
    lower_red2 = np.array([170, 50, 50])
    upper_red2 = np.array([180, 255, 255])
    
    # Create masks for red color
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask = cv2.bitwise_or(mask1, mask2)
    
    # Morphological operations to connect red lines
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.dilate(mask, kernel, iterations=2)
    mask = cv2.erode(mask, kernel, iterations=1)
    
    # Find contours
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    if not contours:
        print("Warning: No red outline detected. Using manual crop coordinates.")
        return None
    
    # Find the largest contour (assuming it's the apartment outline)
    largest_contour = max(contours, key=cv2.contourArea)
    x, y, w, h = cv2.boundingRect(largest_contour)
    
    # Add some padding around the detected area
    padding = 30
    left = max(0, x - padding)
    top = max(0, y - padding)
    right = min(img.width, x + w + padding)
    bottom = min(img.height, y + h + padding)
    
    print(f"Detected apartment area: ({left}, {top}, {right}, {bottom})")
    print(f"Crop size: {right - left}x{bottom - top} pixels")
    
    return (left, top, right, bottom)

def crop_apartment_area(img, bbox=None):
    """
    Crop the image to show only the apartment C71-C77 area.
    If bbox is None, uses default coordinates for lower portion.
    """
    if bbox is None:
        # Default: Assume lower half of the image
        # This is a fallback if red detection fails
        width, height = img.size
        bbox = (0, height // 2, width, height)
        print("Using default crop for lower portion")
    
    cropped = img.crop(bbox)
    print(f"Cropped to: {cropped.size}")
    return cropped

def enhance_image(img):
    """
    Enhance the floorplan image for better readability.
    - Sharpen lines and text
    - Improve contrast
    - Clean background
    """
    # Convert to RGB if necessary
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    # Enhance sharpness for crisp lines
    sharpness_enhancer = ImageEnhance.Sharpness(img)
    img = sharpness_enhancer.enhance(1.5)
    
    # Enhance contrast for better visibility
    contrast_enhancer = ImageEnhance.Contrast(img)
    img = contrast_enhancer.enhance(1.2)
    
    # Slight brightness adjustment
    brightness_enhancer = ImageEnhance.Brightness(img)
    img = brightness_enhancer.enhance(1.1)
    
    return img

def clean_background(img):
    """
    Clean the background to white/light color for professional appearance.
    """
    # Convert to numpy array
    img_array = np.array(img)
    
    # Convert to grayscale to detect light areas
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    
    # Threshold to separate background from content
    # Values close to white (>200) become pure white
    _, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY)
    
    # Apply the mask to make light areas white
    img_array[thresh == 255] = [255, 255, 255]
    
    return Image.fromarray(img_array)

def save_high_res_output(img, output_path, dpi=300):
    """
    Save the processed floorplan as a high-resolution image.
    """
    # Ensure output directory exists
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    
    # Save as PNG with high quality
    img.save(output_path, 'PNG', dpi=(dpi, dpi), optimize=False)
    print(f"Saved high-resolution output to: {output_path}")
    print(f"Output size: {img.size}")
    
    # Also create a PDF version for professional use
    pdf_path = output_path.replace('.png', '.pdf')
    img.save(pdf_path, 'PDF', resolution=dpi)
    print(f"Saved PDF version to: {pdf_path}")

def process_floorplan(input_path, output_path, manual_crop=None):
    """
    Main processing pipeline for the floorplan.
    
    Args:
        input_path: Path to source architectural drawing
        output_path: Path for the output processed floorplan
        manual_crop: Optional tuple (left, top, right, bottom) for manual cropping
    """
    print("=" * 60)
    print("Floorplan Processing - Apartment C71-C77")
    print("=" * 60)
    
    # Step 1: Load image
    img = load_image(input_path)
    
    # Step 2: Detect and crop apartment area
    if manual_crop:
        print(f"Using manual crop coordinates: {manual_crop}")
        bbox = manual_crop
    else:
        print("Detecting red outline for apartment area...")
        bbox = detect_red_outline(img)
    
    cropped_img = crop_apartment_area(img, bbox)
    
    # Step 3: Enhance image quality
    print("Enhancing image quality...")
    enhanced_img = enhance_image(cropped_img)
    
    # Step 4: Clean background
    print("Cleaning background...")
    cleaned_img = clean_background(enhanced_img)
    
    # Step 5: Save high-resolution output
    print("Saving output files...")
    save_high_res_output(cleaned_img, output_path)
    
    print("=" * 60)
    print("Processing complete!")
    print("=" * 60)
    
    return cleaned_img

def main():
    """Main entry point for the script."""
    if len(sys.argv) < 3:
        print("Usage: python process_floorplan.py <input_image> <output_image> [left top right bottom]")
        print("\nExample:")
        print("  python process_floorplan.py source.png output.png")
        print("  python process_floorplan.py source.png output.png 100 500 900 1000")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    
    manual_crop = None
    if len(sys.argv) == 7:
        # Manual crop coordinates provided
        left = int(sys.argv[3])
        top = int(sys.argv[4])
        right = int(sys.argv[5])
        bottom = int(sys.argv[6])
        manual_crop = (left, top, right, bottom)
    
    try:
        process_floorplan(input_path, output_path, manual_crop)
    except Exception as e:
        print(f"Error processing floorplan: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
