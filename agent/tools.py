
import logging
import pathlib
import subprocess
from typing import Tuple

from langchain_core.tools import tool


logger = logging.getLogger(__name__)

PROJECT_ROOT = pathlib.Path.cwd() / "generated_project"


def safe_path_for_project(path: str) -> pathlib.Path:
    p = (PROJECT_ROOT / path).resolve()

    if (
        PROJECT_ROOT.resolve() not in p.parents
        and PROJECT_ROOT.resolve() != p.parent
        and PROJECT_ROOT.resolve() != p
    ):
        logger.warning("Blocked access outside project root: %s", path)
        raise ValueError("Attempt to write outside project root")

    return p


@tool
def write_file(path: str, content: str) -> str:
    """Writes content to a file at the specified path within the project root.
        Write plain text content to file.
        Content must be valid escaped text.
        When calling write_file:
        - Escape all quotes correctly
        - Return valid JSON only
        - Do not include markdown
    """

    p = safe_path_for_project(path)
    p.parent.mkdir(parents=True, exist_ok=True)

    with open(p, "w", encoding="utf-8") as f:
        f.write(content)

    logger.info("File created or updated: %s", path)

    return f"WROTE:{p}"


@tool
def read_file(path: str) -> str:
    """Reads content from a file at the specified path within the project root."""

    p = safe_path_for_project(path)

    if not p.exists():
        logger.warning("File not found: %s", path)
        return ""

    with open(p, "r", encoding="utf-8") as f:
        content = f.read()

    logger.info("File read successfully: %s", path)

    return content


@tool
def get_current_directory() -> str:
    """Returns the current working directory."""

    logger.info("Current project directory requested")

    return str(PROJECT_ROOT)


@tool
def list_file(directory: str = ".") -> str:
    """Lists all files in the specified directory within the project root."""

    p = safe_path_for_project(directory)

    if not p.is_dir():
        logger.warning("Directory does not exist: %s", directory)
        return f"ERROR: {p} is not a directory"

    files = [
        str(f.relative_to(PROJECT_ROOT))
        for f in p.glob("**/*")
        if f.is_file()
    ]

    logger.info("Listed files in directory: %s", directory)

    return "\n".join(files) if files else "No files found."


@tool
def run_cmd(cmd: str, cwd: str = None, timeout: int = 30) -> Tuple[int, str, str]:
    """Runs a shell command in the specified directory and returns the result."""

    cwd_dir = safe_path_for_project(cwd) if cwd else PROJECT_ROOT

    logger.info("Executing command in project directory")

    res = subprocess.run(
        cmd,
        shell=True,
        cwd=str(cwd_dir),
        capture_output=True,
        text=True,
        timeout=timeout
    )

    if res.returncode == 0:
        logger.info("Command executed successfully")
    else:
        logger.warning("Command failed with exit code: %s", res.returncode)

    return res.returncode, res.stdout, res.stderr


def init_project_root():
    PROJECT_ROOT.mkdir(parents=True, exist_ok=True)

    logger.info("Project root initialized")

    return str(PROJECT_ROOT)
