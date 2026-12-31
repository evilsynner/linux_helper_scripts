from pathlib import Path
from item_list_readers.json_item_list_reader import JSONItemListReader

class App:
    def start(self):
        item_list_path = Path(__file__).parent / "filelist.json"
        file_reader = JSONItemListReader(file=item_list_path)
        item_list = file_reader.get_item_list()
        breakpoint()


if __name__ == "__main__":
    app: App = App()
    app.start()
