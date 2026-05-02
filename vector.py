import os
import vtracer

input_folder = "C:\\Users\\hp\\Desktop\\Fontaneous\\Handwritten-Glyph-Extractor\\best_chars"
output_folder = "C:\\Users\\hp\\Desktop\\Fontaneous\\Handwritten-Glyph-Extractor\\best_vectors"

for root, dirs, files in os.walk(input_folder):
    
    # Create corresponding output folder
    relative_path = os.path.relpath(root, input_folder)
    output_dir = os.path.join(output_folder, relative_path)
    os.makedirs(output_dir, exist_ok=True)

    for file in files:
        if file.endswith(".png"):
            
            input_path = os.path.join(root, file)
            output_path = os.path.join(output_dir, file.replace(".png", ".svg"))

            vtracer.convert_image_to_svg_py(
                input_path,
                output_path
            )

            print("Converted:", input_path)

print("All images converted successfully!")