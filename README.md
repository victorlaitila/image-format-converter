# convert-image.py

A Python script to quickly convert images on your Desktop to another format using Pillow and pillow-heif.

## Features

- Finds the first image file on your Desktop matching a partial name.
- Converts images to formats: JPG, PNG, WEBP, TIFF, BMP, GIF.
- Supports HEIC/HEIF images.

## Requirements

- Python 3.x
- [Pillow](https://pypi.org/project/Pillow/)
- [pillow-heif](https://pypi.org/project/pillow-heif/)

Install dependencies:

```sh
pip install Pillow pillow-heif
```

## Usage

From the project root, run the script:

```sh
python convert-image.py
```

You will be prompted for:
- Part of the image name (e.g. `violet`)
- Desired format (e.g. `jpg`, `png`, `webp`)

The converted image will be saved to your Desktop.