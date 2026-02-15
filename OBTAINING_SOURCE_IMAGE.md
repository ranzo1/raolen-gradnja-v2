# Obtaining the Source Floorplan Image

## Methods to Provide the Source Image

Since direct URL download may not work due to authentication requirements, please use one of these methods:

### Method 1: Direct File Placement (Recommended)
1. Download the floorplan image from the GitHub issue/PR manually
2. Place it in the repository root as `source-floorplan.png`
3. Run: `./process-apartment-floorplan.sh`

### Method 2: Specify Custom Path
If you have the image in a different location:
```bash
./process-apartment-floorplan.sh /path/to/your/floorplan-image.png
```

### Method 3: GitHub Issue Attachment
If the image is attached to a GitHub issue:
1. Go to the issue URL
2. Right-click on the image
3. Save As `source-floorplan.png`
4. Place in repository root
5. Run: `./process-apartment-floorplan.sh`

### Method 4: Using curl with GitHub Token
If you have a GitHub token with appropriate permissions:
```bash
curl -H "Authorization: token YOUR_GITHUB_TOKEN" \
     -L "https://github.com/user-attachments/assets/..." \
     -o source-floorplan.png
```

### Method 5: Manual Upload to Repository
Add the source image directly to the repository:
```bash
git add source-floorplan.png
git commit -m "Add source floorplan for processing"
git push
```
(Note: The image is in .gitignore with pattern `source-floorplan.*`, so you may need to force add it if needed for temporary processing)

## Verification

After placing the image, verify it:
```bash
file source-floorplan.png
# Should show: PNG image data

python3 -c "from PIL import Image; img = Image.open('source-floorplan.png'); print(f'Size: {img.size}, Mode: {img.mode}')"
# Should show image dimensions and color mode
```

## Processing

Once verified, run:
```bash
./process-apartment-floorplan.sh
```

Or with manual coordinates if auto-detection doesn't work:
```bash
python3 scripts/process_floorplan.py source-floorplan.png public/objects/apartment-c71-c77.png 100 850 1100 1500
```

## Need Help?

If you continue having issues accessing the image, please:
1. Check if the image is accessible in your GitHub issue/PR
2. Try downloading it manually through your browser
3. Consider using a different hosting service (Imgur, Dropbox, etc.)
4. Or commit it temporarily to the repository for processing
