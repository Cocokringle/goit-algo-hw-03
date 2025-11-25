import sys
from pathlib import Path

from handlers import read_folder_recursively

def main():
    if len(sys.argv) < 2:
        print("Error: The output directory is not specified.")
        print("Usage: python main.py <source_path> [output_path]")
        sys.exit(1)

    source_path = Path(sys.argv[1])

    if len(sys.argv) > 2:
        output_path = Path(sys.argv[2])
    else:
        output_path = Path("dist")

    if not source_path.exists() or not source_path.is_dir():
        print(f"Error: Directory '{source_path}' does not exist or is a file.")
        sys.exit(1)

    print(f"We begin sorting with '{source_path}' in '{output_path}'...")
    
    read_folder_recursively(source_path, output_path)

if __name__ == "__main__":
    main()