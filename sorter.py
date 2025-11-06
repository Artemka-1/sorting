import os
import shutil
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import sys

def copy_file(file_path: Path, dest_dir: Path):
    ext = file_path.suffix.lower().strip(".")
    if not ext:
        ext = "no_ext"
    target_folder = dest_dir / ext
    target_folder.mkdir(parents=True, exist_ok=True)
    shutil.copy2(file_path, target_folder / file_path.name)

def process_directory(source_dir: Path, dest_dir: Path, executor: ThreadPoolExecutor):
    for item in source_dir.iterdir():
        if item.is_file():
            executor.submit(copy_file, item, dest_dir)
        elif item.is_dir():
            executor.submit(process_directory, item, dest_dir, executor)

def main():
    if len(sys.argv) < 2:
        print("Використання: python sorter.py <source_dir> [dest_dir]")
        sys.exit(1)

    source = Path(sys.argv[1])
    dest = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("dist")

    if not source.exists():
        print(f"Помилка: директорії {source} не існує.")
        sys.exit(1)

    dest.mkdir(parents=True, exist_ok=True)

    with ThreadPoolExecutor(max_workers=8) as executor:
        process_directory(source, dest, executor)

    print(f"Все скопійовано до {dest}")

if __name__ == "__main__":
    main()
