# Floorplan Processing Scripts

This directory contains scripts for processing architectural drawings and creating production-ready floorplans for client presentations.

## process_floorplan.py

A Python script that processes architectural drawings to extract and clean floorplans for specific apartments.

### Features

- **Automatic Detection**: Detects red outlines marking apartment areas
- **Manual Cropping**: Supports manual crop coordinates when automatic detection isn't available
- **Image Enhancement**: Sharpens lines, improves contrast, and enhances readability
- **Background Cleaning**: Creates clean white/light backgrounds for professional appearance
- **High-Resolution Output**: Generates both PNG and PDF formats suitable for client presentations
- **Maintains Essential Information**: Preserves room labels, dimensions, fixtures, and other critical details

### Requirements

```bash
pip install Pillow opencv-python-headless numpy
```

### Usage

#### Automatic Processing (with red outline detection)
```bash
python scripts/process_floorplan.py input.png output.png
```

#### Manual Cropping
```bash
python scripts/process_floorplan.py input.png output.png [left] [top] [right] [bottom]
```

### Examples

Process apartment C71-C77 floorplan with automatic detection:
```bash
python scripts/process_floorplan.py source-floorplan.png public/objects/apartment-c71-c77.png
```

Process with manual crop coordinates:
```bash
python scripts/process_floorplan.py source-floorplan.png public/objects/apartment-c71-c77.png 100 500 900 1000
```

### Output

The script generates two files:
1. **PNG file**: High-resolution image (300 DPI) for digital use
2. **PDF file**: Professional format for printing and presentations

### Current Use Case

This script is currently configured to process the architectural drawing for apartment C71-C77:
- Source: Architectural drawing with red outline marking the lower apartment area
- Target: Production-ready floorplan showing rooms C71 through C77
- Output: Clean floorplan suitable for client presentations
