# Processing the Apartment C71-C77 Floorplan

This guide explains how to process the architectural drawing to create a production-ready floorplan for apartment C71-C77.

## Quick Start

### Step 1: Place the Source Image

Save your source architectural drawing (the one with the red outline marking apartment C71-C77) as `source-floorplan.png` in the project root directory.

You can also place it in any location of your choice and specify the path in Step 2.

### Step 2: Run the Processing Script

**Option A: Automatic Detection (Recommended)**
If your source image has a red outline marking the apartment:
```bash
python3 scripts/process_floorplan.py source-floorplan.png public/objects/apartment-c71-c77.png
```

**Option B: Manual Cropping**
If you know the exact coordinates to crop:
```bash
python3 scripts/process_floorplan.py source-floorplan.png public/objects/apartment-c71-c77.png [left] [top] [right] [bottom]
```

### Step 3: Verify the Output

The script will generate two files:
- `public/objects/apartment-c71-c77.png` - High-resolution PNG (300 DPI)
- `public/objects/apartment-c71-c77.pdf` - PDF version for printing

## What the Script Does

1. **Detects the Red Outline**: Automatically finds the apartment area marked in red
2. **Crops the Image**: Extracts only the C71-C77 apartment section
3. **Enhances Quality**: Sharpens lines, improves contrast, and enhances readability
4. **Cleans Background**: Creates a clean white background for professional appearance
5. **Preserves Details**: Maintains all room labels, dimensions, fixtures, and critical information
6. **High-Resolution Output**: Generates both PNG and PDF at 300 DPI

## Example Output

The processed floorplan will include:
- ✅ All room labels (C71, C72, C73, C74, C75, C76, C77)
- ✅ All dimensions and measurements
- ✅ Door swing indicators
- ✅ Bathroom and kitchen fixtures
- ✅ Window placements
- ✅ Wall thicknesses
- ✅ Clean, professional appearance
- ❌ Construction marks removed
- ❌ Technical annotations for internal use removed

## Requirements

The following Python packages are required:
```bash
pip install Pillow opencv-python-headless numpy
```

These are already installed in the development environment.

## Troubleshooting

### Red Outline Not Detected
If the automatic detection doesn't work, you can:
1. Use manual crop coordinates
2. Check that the red outline is clearly visible in the source image
3. Adjust the color detection parameters in the script if needed

### Crop Area Too Small/Large
Use manual cropping with specific coordinates:
```bash
python3 scripts/process_floorplan.py source-floorplan.png public/objects/apartment-c71-c77.png 100 850 1100 1500
```

Adjust the numbers `[left top right bottom]` to match your desired crop area.

## For Developers

The processing script is located at `scripts/process_floorplan.py` and includes:
- Red color detection using HSV color space
- Morphological operations to improve outline detection
- PIL/Pillow for image enhancement
- OpenCV for advanced image processing
- High-quality output with configurable DPI

See `scripts/README.md` for more technical details.
