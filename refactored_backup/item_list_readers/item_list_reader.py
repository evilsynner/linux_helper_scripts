from abc import ABC, abstractmethod

class ItemListReader(ABC):
    @abstractmethod
    def get_item_list(self) -> list[str]:
        pass
