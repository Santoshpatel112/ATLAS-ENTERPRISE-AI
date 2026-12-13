from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent

FOLDERS = (
    "app",
    "app/templates",
    "app/static/css",
    "app/static/js",
    "worker",
    "infra",
    "scripts",
    "docs",
)

FILES = (
    ".env.example",
    ".gitignore",
    "app/__init__.py",
    "app/main.py",
    "app/config.py",
    "app/db.py",
    "app/aws.py",
    "app/vector.py",
    "app/rag.py",
    "app/memory.py",
    "app/guardrails.py",
    "app/graph.py",
    "app/observability.py",
    "app/templates/index.html",
    "app/static/css/styles.css",
    "app/static/js/app.js",
    "worker/__init__.py",
    "worker/ingest.py",
    "infra/schema.sql",
    "scripts/init_db.py",
    "docs/SETUP.md",
)

FILE_CONTENTS = {
    ".env.example": "# Copy this file to .env and set local configuration values.\n",
    ".gitignore": ".env\n.venv/\n__pycache__/\n*.py[cod]\n.DS_Store\n",
}


def create_structure() -> tuple[int, int]:
    created_folders = 0
    created_files = 0

    for relative_path in FOLDERS:
        path = PROJECT_ROOT / relative_path
        if path.exists() and not path.is_dir():
            raise NotADirectoryError(f"Expected a directory at {path}")
        if not path.exists():
            path.mkdir(parents=True)
            created_folders += 1

    for relative_path in FILES:
        path = PROJECT_ROOT / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            if not path.is_file():
                raise IsADirectoryError(f"Expected a file at {path}")
            continue
        with path.open("x", encoding="utf-8") as file:
            file.write(FILE_CONTENTS.get(relative_path, ""))
        created_files += 1

    missing_paths = [
        str(PROJECT_ROOT / relative_path)
        for relative_path in (*FOLDERS, *FILES)
        if not (PROJECT_ROOT / relative_path).exists()
    ]
    if missing_paths:
        raise RuntimeError(f"Scaffold verification failed: {', '.join(missing_paths)}")

    return created_folders, created_files


def main() -> None:
    created_folders, created_files = create_structure()
    print(
        "Project structure verified: "
        f"{len(FOLDERS)} folders and {len(FILES)} files present "
        f"({created_folders} folders and {created_files} files created)."
    )
    print("Dependency management remains in pyproject.toml and uv.lock.")
    print("Copy .env.example to .env and add local credentials there.")


if __name__ == "__main__":
    main()
