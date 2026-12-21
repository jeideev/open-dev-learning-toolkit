
import json
import argparse
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone

SKIP_DIRS = {
    ".git", "__pycache__", "node_modules",
    ".venv", "venv", "dist", "build"
}

def analyze_project(directory):
    root = Path(directory).resolve()

    if not root.is_dir():
        raise ValueError("Invalid project directory")

    files = []
    folders = []
    extensions = Counter()
    total_size = 0

    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue

        if path.is_dir():
            folders.append(str(path.relative_to(root)))
        elif path.is_file():
            size = path.stat().st_size
            total_size += size

            files.append({
                "path": str(path.relative_to(root)),
                "size_bytes": size,
                "extension": path.suffix or "no_extension"
            })

            extensions[path.suffix or "no_extension"] += 1

    return {
        "project": root.name,
        "analyzed_at": datetime.now(timezone.utc).isoformat(),
        "summary": {
            "total_files": len(files),
            "total_folders": len(folders),
            "total_size_bytes": total_size
        },
        "file_types": dict(extensions),
        "files": files,
        "folders": folders
    }

def main():
    parser = argparse.ArgumentParser(
        description="Analyze project structure and generate JSON reports."
    )

    parser.add_argument(
        "directory",
        nargs="?",
        default=".",
        help="Project directory to analyze"
    )

    parser.add_argument(
        "--output",
        default="project_report.json",
        help="Output JSON report filename"
    )

    args = parser.parse_args()

    try:
        report = analyze_project(args.directory)

        output = Path(args.output)
        output.write_text(
            json.dumps(report, indent=4),
            encoding="utf-8"
        )

        print("=== Project Analyzer ===")
        print(f"Project: {report['project']}")
        print(f"Files: {report['summary']['total_files']}")
        print(f"Folders: {report['summary']['total_folders']}")
        print(f"Size: {report['summary']['total_size_bytes']} bytes")
        print(f"Report saved to: {output.resolve()}")

    except (ValueError, OSError) as error:
        print(f"Error: {error}")

if __name__ == "__main__":
    main()
