from pathlib import Path

uploads_root = (Path(__file__).resolve().parent / "../../uploads").resolve()


def create_folder(file) -> str:
    extension = Path(file.filename).suffix.lstrip(".")
    if not extension:
        raise ValueError(f"No extension in filename: {file.filename!r}")
    target_dir = uploads_root / extension
    target_dir.mkdir(parents=True, exist_ok=True)
    return str(target_dir)


@tool
def create_folder(
    file: str
) -> str:  # it's important to specify the return type
    # Keep this format for the tool description / args description but feel free to modify the tool
    """A tool that creates a folder
    Args:
        file: a file that needs a creation of a folder using it's extension
    """
    return "What magic will you build ?"