# Raolen Gradnja v2

Real estate and construction project website built with Next.js.

## Project Overview

This is a Next.js-based website for the Raolen Gradnja construction and real estate project, featuring property listings, location information, and client contact capabilities.

## Getting Started

### Development Server

```bash
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) to view the website.

### Build for Production

```bash
npm run build
npm start
```

## Floorplan Processing

This project includes tools for processing architectural drawings to create production-ready floorplans.

### Quick Start: Process Apartment C71-C77

1. Obtain the source floorplan image (see [OBTAINING_SOURCE_IMAGE.md](OBTAINING_SOURCE_IMAGE.md))
2. Place it as `source-floorplan.png` in the project root
3. Run the processing script:

```bash
./process-apartment-floorplan.sh
```

This will generate:
- `public/objects/apartment-c71-c77.png` (High-resolution PNG)
- `public/objects/apartment-c71-c77.pdf` (Print-ready PDF)

### Documentation

- **[FLOORPLAN_PROCESSING.md](FLOORPLAN_PROCESSING.md)** - Complete guide for floorplan processing
- **[OBTAINING_SOURCE_IMAGE.md](OBTAINING_SOURCE_IMAGE.md)** - How to obtain the source image
- **[SOURCE_IMAGE_INSTRUCTIONS.md](SOURCE_IMAGE_INSTRUCTIONS.md)** - Quick instructions
- **[scripts/README.md](scripts/README.md)** - Technical documentation for scripts

## Project Structure

```
├── app/                    # Next.js app directory
│   ├── api/               # API routes
│   ├── details/           # Details pages
│   └── page.jsx           # Main homepage
├── components/            # React components
│   ├── home/             # Homepage sections
│   └── header/           # Header and navigation
├── public/               # Static assets
│   ├── objects/          # Building/apartment images
│   ├── location/         # Location images
│   └── hero/             # Hero section images
├── scripts/              # Processing scripts
│   ├── process_floorplan.py      # Main processing script
│   ├── download_source_image.py  # Image downloader
│   ├── decode_base64_image.py    # Base64 decoder
│   └── process_assistant.py      # Interactive assistant
└── process-apartment-floorplan.sh # Quick processing wrapper
```

## Technologies

- **Framework**: Next.js 14
- **Styling**: Tailwind CSS
- **Animations**: Framer Motion
- **Forms**: Formik with Zod validation
- **Email**: Nodemailer
- **Maps**: React Leaflet
- **Image Processing**: Python (Pillow, OpenCV)

## Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm start` - Start production server
- `npm run watch` - Watch Tailwind CSS changes

## Image Processing Requirements

For floorplan processing, ensure Python 3 and the following packages are installed:

```bash
pip3 install Pillow opencv-python-headless numpy
```

These are used by the floorplan processing scripts.

## Contributing

When adding new floorplans or architectural drawings:

1. Use the processing scripts in `scripts/` directory
2. Follow the guidelines in `FLOORPLAN_PROCESSING.md`
3. Ensure output images are production-ready (300 DPI, clean background)
4. Place processed images in `public/objects/`

## License

ISC

## Contact

For project inquiries, use the contact form on the website or open an issue.
