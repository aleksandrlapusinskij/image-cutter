import os
from PIL import Image
from pathlib import Path


def split_image(image_path, output_folder, cols=4, rows=3):
    """
    Split an image into tiles (4 columns x 3 rows by default).
    
    Args:
        image_path: Path to the input image
        output_folder: Folder to save the split tiles
        cols: Number of columns (default 4)
        rows: Number of rows (default 3)
    """
    try:
        # Open the image
        img = Image.open(image_path)
        
        # Get image dimensions
        width, height = img.size
        
        # Calculate tile dimensions
        tile_width = width // cols
        tile_height = height // rows
        
        # Get the image name without extension
        image_name = Path(image_path).stem
        
        # Create output folder if it doesn't exist
        os.makedirs(output_folder, exist_ok=True)
        
        # Split the image into tiles
        tile_number = 1
        for row in range(rows):
            for col in range(cols):
                # Calculate tile boundaries
                left = col * tile_width
                top = row * tile_height
                right = left + tile_width
                bottom = top + tile_height
                
                # Crop the tile
                tile = img.crop((left, top, right, bottom))
                
                # Save the tile
                output_filename = f"{image_name}_tile_{tile_number:02d}.png"
                output_path = os.path.join(output_folder, output_filename)
                tile.save(output_path)
                
                tile_number += 1
        
        print(f"✓ Successfully split {Path(image_path).name} into {cols * rows} tiles")
        return True
        
    except Exception as e:
        print(f"✗ Error processing {image_path}: {str(e)}")
        return False


def main():
    """Main function to process all images in the 'In' folder."""
    input_folder = "in"
    output_folder = "out"
    
    # Create input folder if it doesn't exist
    os.makedirs(input_folder, exist_ok=True)
    
    # Check if input folder has any images
    image_extensions = {'.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff'}
    image_files = [f for f in os.listdir(input_folder) 
                   if os.path.splitext(f)[1].lower() in image_extensions]
    
    if not image_files:
        print(f"No images found in '{input_folder}' folder")
        return
    
    print(f"Found {len(image_files)} image(s) to process...")
    print("-" * 50)
    
    # Process each image
    successful = 0
    for image_file in image_files:
        image_path = os.path.join(input_folder, image_file)
        if split_image(image_path, output_folder):
            successful += 1
    
    print("-" * 50)
    print(f"Processing complete: {successful}/{len(image_files)} images processed successfully")
    print(f"Output saved to '{output_folder}' folder")


if __name__ == "__main__":
    main()
