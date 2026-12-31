from pathlib import Path

class DirectoryHandler:
    def __init__(self, dst: Path) -> None:
        self._dst = dst
