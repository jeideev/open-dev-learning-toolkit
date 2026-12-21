
from pathlib import Path
import ast

EXTENSIONS = {".py", ".js", ".ts", ".html", ".css"}
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv"}

def check_project(directory="."):
    root = Path(directory)
    issues = []
    checked = 0

    if not root.is_dir():
        print("Error: Directory not found.")
        return

    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue

        if not path.is_file() or path.suffix not in EXTENSIONS:
            continue

        checked += 1

        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            issues.append((path, "Cannot read as UTF-8"))
            continue

        if not content.strip():
            issues.append((path, "Empty file"))
            continue

        for number, line in enumerate(content.splitlines(), 1):
            if line.rstrip() != line:
                issues.append((path, f"Line {number}: Trailing whitespace"))

            if len(line) > 120:
                issues.append((path, f"Line {number}: Exceeds 120 characters"))

        if path.suffix == ".py":
            try:
                ast.parse(content)
            except SyntaxError as error:
                issues.append(
                    (path, f"Syntax error at line {error.lineno}")
                )

    print("\n=== Code Quality Report ===")
    print(f"Files checked: {checked}")
    print(f"Issues found: {len(issues)}")

    for path, issue in issues:
        print(f"[WARNING] {path}: {issue}")

    if not issues:
        print("No issues detected!")

if __name__ == "__main__":
    check_project()
