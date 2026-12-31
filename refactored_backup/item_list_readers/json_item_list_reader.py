from .item_list_reader import ItemListReader
from pathlib import Path
from json import load as json_load

class JSONItemListReader(ItemListReader):
    def __init__(self, file: Path):
        self._file = file
        super().__init__()

    def get_item_list(self) -> list[str]:
        with self._file.open("r", encoding="utf-8") as file:
            data = json_load(file)
            return data
