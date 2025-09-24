#python3 txt_file_dataset.py -i "/PATH/TO/DATASET/DSEC_MOD/images/train"  -e '.png'
#python3 txt_file_dataset.py -i "/PATH/TO/DATASET/DSEC_MOD_Events/images/val"  -e '.png'

import os
import argparse

parser = argparse.ArgumentParser(description='List all files in a text file')
parser.add_argument('-i', '--input_dir', type=str, required=True, help='Path to directory containing images')
parser.add_argument('-e', '--extension', type=str, required=True, help='Image file extension (e.g., .png)')
args = parser.parse_args()

full_path_images = args.input_dir
ext = args.extension
original_cwd = os.getcwd()

# Normalize path
original_cwd = original_cwd.replace('\\', '/')

# Change to input directory to walk through files
os.chdir(full_path_images)

# Collect matching file paths
collected_paths = []
for current_dir, dirs, files in os.walk('.'):
    for f in files:
        if f.endswith(ext):
            full_file_path = os.path.join(full_path_images, f)
            print(full_file_path)
            collected_paths.append(full_file_path + '\n')

# Define output path as "day_night.txt" two levels up
output_file_path = os.path.abspath(os.path.join(full_path_images, '../../day_night.txt'))
print(f"Saving to: {output_file_path}")

# Write to file
with open(output_file_path, 'w') as output_file:
    output_file.writelines(collected_paths)

# Return to original directory
os.chdir(original_cwd)
