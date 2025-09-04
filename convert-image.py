import os
from PIL import Image
import pillow_heif
import fnmatch

# Register HEIF/HEIC support for Pillow
pillow_heif.register_heif_opener()

def find_image(desktop_path, partial_name):
    """Find the first file on Desktop that matches the partial name."""
    for file in os.listdir(desktop_path):
        if fnmatch.fnmatch(file.lower(), f"{partial_name.lower()}*"):
            return file
    return None

def convert_image(partial_name, target_format):
    desktop_path = os.path.expanduser("~/Desktop")
    
    # Try to find the matching file
    filename = find_image(desktop_path, partial_name)
    if not filename:
        print(f"❌ No file found starting with '{partial_name}' on Desktop")
        return
    
    input_path = os.path.join(desktop_path, filename)
    
    # Remove extension and add new one
    base_name, _ = os.path.splitext(filename)
    output_path = os.path.join(desktop_path, f"{base_name}.{target_format.lower()}")
    
    # Map user-friendly formats to Pillow's expected format names
    format_map = {
        "jpg": "JPEG",
        "jpeg": "JPEG",
        "png": "PNG",
        "webp": "WEBP",
        "tiff": "TIFF",
        "bmp": "BMP",
        "gif": "GIF"
    }
    
    pillow_format = format_map.get(target_format.lower())
    if not pillow_format:
        print(f"❌ Unsupported format: {target_format}")
        return
    
    try:
        with Image.open(input_path) as img:
            # Convert to RGB if target format doesn't support transparency
            if pillow_format in ["JPEG", "BMP"]:
                img = img.convert("RGB")
            
            img.save(output_path, format=pillow_format)
        
        print(f"✅ Converted '{filename}' → '{output_path}'")
    
    except Exception as e:
        print(f"❌ Error converting image: {e}")

if __name__ == "__main__":
    partial_name = input("Enter part of the image name (e.g. 'violet'): ")
    target_format = input("Enter the desired format (e.g. jpg, png, webp): ")
    
    convert_image(partial_name, target_format)
