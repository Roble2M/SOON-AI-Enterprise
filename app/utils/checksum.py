import hashlib
from pathlib import Path


def calculate_checksum(file_path: str) -> str:
    """
    Calculate SHA-256 checksum of a file.
    """

    sha256 = hashlib.sha256()

    with Path(file_path).open("rb") as f:
        while chunk := f.read(8192):
            sha256.update(chunk)

    return sha256.hexdigest()