from pathlib import Path

class FileHandler:
    def __init__(self, dst: Path) -> None:
        self._dst = dst
