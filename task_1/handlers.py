import shutil
from pathlib import Path

from errors_handler import errors_handler

@errors_handler
def copy_file(file_path: Path, output_folder: Path):
    extension = file_path.suffix[1:] if file_path.suffix else "others"

    target_folder = output_folder / extension

    target_folder.mkdir(parents=True, exist_ok=True)
        
    target_file = target_folder / file_path.name
        
    shutil.copy2(file_path, target_file)
    print(f"[Success] Copied: {file_path} -> {target_file}")


@errors_handler
def read_folder_recursively(path: Path, output_folder: Path):
    for element in path.iterdir():
        if element.is_dir():
            if element.resolve() == output_folder.resolve():
                continue
            read_folder_recursively(element, output_folder)
        else:
            copy_file(element, output_folder)