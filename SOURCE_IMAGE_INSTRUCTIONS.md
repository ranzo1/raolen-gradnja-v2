# Source Floorplan Image

⚠️ **ACTION REQUIRED**: Please place the source architectural drawing here.

## What to do:

1. Download or obtain the architectural drawing that contains the apartment C71-C77 marked with a red outline
2. Save it as `source-floorplan.png` in this directory
3. Run the processing script:
   ```bash
   ./process-apartment-floorplan.sh
   ```

## Alternative:

If you have the image in a different location, you can specify it:
```bash
./process-apartment-floorplan.sh /path/to/your/floorplan-image.png
```

## Manual Processing:

If you prefer to use the Python script directly:
```bash
python3 scripts/process_floorplan.py source-floorplan.png public/objects/apartment-c71-c77.png
```

For manual cropping with specific coordinates:
```bash
python3 scripts/process_floorplan.py source-floorplan.png public/objects/apartment-c71-c77.png [left] [top] [right] [bottom]
```

---

**Note**: The source image is not committed to the repository as it may contain sensitive architectural information. Each developer should obtain it separately and place it here for processing.
