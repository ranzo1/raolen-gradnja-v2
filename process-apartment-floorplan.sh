#!/bin/bash
# Convenience script to process the apartment C71-C77 floorplan
# Usage: ./process-apartment-floorplan.sh [source_image_path]

set -e

# Default paths
SOURCE_IMAGE="${1:-source-floorplan.png}"
OUTPUT_PNG="public/objects/apartment-c71-c77.png"

# Check if source image exists
if [ ! -f "$SOURCE_IMAGE" ]; then
    echo "Error: Source floorplan not found at: $SOURCE_IMAGE"
    echo ""
    echo "Please provide the source floorplan image:"
    echo "  1. Save your architectural drawing as 'source-floorplan.png' in this directory, OR"
    echo "  2. Run: ./process-apartment-floorplan.sh /path/to/your/floorplan.png"
    echo ""
    exit 1
fi

echo "=========================================="
echo "Apartment C71-C77 Floorplan Processing"
echo "=========================================="
echo ""
echo "Source: $SOURCE_IMAGE"
echo "Output: $OUTPUT_PNG"
echo ""

# Check if Python dependencies are installed
if ! python3 -c "import PIL, cv2, numpy" 2>/dev/null; then
    echo "Installing required Python packages..."
    pip3 install Pillow opencv-python-headless numpy
    echo ""
fi

# Run the processing script
python3 scripts/process_floorplan.py "$SOURCE_IMAGE" "$OUTPUT_PNG"

echo ""
echo "✓ Processing complete!"
echo ""
echo "Generated files:"
echo "  - $OUTPUT_PNG (PNG format)"
echo "  - ${OUTPUT_PNG%.png}.pdf (PDF format)"
echo ""
