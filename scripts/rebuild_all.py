import os
import shutil
import subprocess
import sys

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))

STATIC_GENERATORS = [
    "generate_banner.py",
    "generate_about.py",
    "generate_projects.py",
    "generate_stack.py",
    "generate_credentials.py",
    "generate_footer.py",
]

DYNAMIC_GENERATORS = [
    "generate_stats.py",
    "generate_projects_grid.py",
]


def run_script(script_name: str) -> None:
    path = os.path.join(SCRIPTS_DIR, script_name)
    subprocess.run([sys.executable, "-B", path], check=True)


def main() -> None:
    for script in STATIC_GENERATORS:
        run_script(script)

    has_auth = bool(
        os.getenv("GITHUB_TOKEN", "").strip()
        or os.getenv("GRAPHQL_JSON_PATH", "").strip()
        or shutil.which("gh")
    )
    if has_auth:
        for script in DYNAMIC_GENERATORS:
            try:
                run_script(script)
            except subprocess.CalledProcessError as exc:
                print(f"Skipped/failed dynamic generator {script}: {exc}")
    else:
        print("Skipping dynamic generators (no GITHUB_TOKEN, GRAPHQL_JSON_PATH, or gh CLI).")


if __name__ == "__main__":
    main()
