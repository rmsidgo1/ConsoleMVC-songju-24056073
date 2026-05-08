from model.item import Item


class ItemService:
    def __init__(self):
        self._items: list[Item] = []
        self._next_id = 1

    def list_items(self) -> list[Item]:
        return list(self._items)

    def create_item(self, name: str) -> Item:
        item = Item(item_id=f"I-{self._next_id:03d}", name=name)
        self._items.append(item)
        self._next_id += 1
        return item
