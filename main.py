
from pathlib import Path
from datetime import date

def setup_project(project_name):

    if not isinstance(project_name, str) or not project_name.strip():
        raise ValueError("Project name cannot be empty")

    root = Path(project_name)

    folders = ['src', 'data', 'docs', 'tests']

    root.mkdir(parents=True, exist_ok=True)

    for folder in folders:
        path = root / folder
        path.mkdir(parents=True, exist_ok=True)
        print("[CREATED]", path)

    readme = root / 'README.md'

    if not readme.exists():
        readme.write_text(
            f"# {project_name}\n"
            f"Created on: {date.today()}\n",
            encoding="utf-8"
        )

    print("Project setup completed successfully!")


if __name__ == "__main__":
    setup_project("MyPythonProject")
