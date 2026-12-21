
import os
from pathlib import Path

def analyze_project(directory="."):
    root = Path(directory)

    if not root.exists():
        print("Error: Project directory not found.")
        return

    files = []
    folders = []

    for item in root.iterdir():
        if item.is_file():
            files.append(item.name)
        elif item.is_dir():
            folders.append(item.name)

    print("\n=== Project File Checker ===")
    print(f"Directory: {root.resolve()}")
    print(f"Files found: {len(files)}")
    print(f"Folders found: {len(folders)}")

    print("\nFiles:")
    for file in sorted(files):
        print(f"  [FILE] {file}")

    print("\nFolders:")
    for folder in sorted(folders):
        print(f"  [DIR]  {folder}")

    print("\nAnalysis completed successfully.")

if __name__ == "__main__":
    analyze_project()
