import os
import sys
import shutil

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Determine the source directory for PREDICTED.json
# First check if MAKEFUN_BOT_DIR is set, otherwise use script directory
source_dir = os.getenv("MAKEFUN_BOT_DIR", script_dir)

# Get the output directory
output_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")

# Ensure output directory exists
os.makedirs(output_dir, exist_ok=True)

# Copy PREDICTED.json from source to output
source_file = os.path.join(source_dir, "PREDICTED.json")
output_file = os.path.join(output_dir, "PREDICTED.json")

if os.path.exists(source_file):
    shutil.copy2(source_file, output_file)
    print(f"Copied {source_file} to {output_file}")
else:
    print(f"Warning: {source_file} not found. Creating empty PREDICTED.json in output.")
    # Create empty PREDICTED.json file
    with open(output_file, 'w') as f:
        json.dump({}, f)
    print(f"Created empty {output_file}")