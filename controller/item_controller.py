from service.item_service import ItemService
from view.item_view import ItemView


class ItemController:
    def __init__(self, service: ItemService, view: ItemView):
        self._service = service
        self._view = view

    def handle_menu(self, choice: str):
        """메뉴 선택 처리. 종료 시 True 반환."""
        if choice == "0":
            return True
        elif choice == "1":
            items = self._service.list_items()
            self._view.show_items(items)
        elif choice == "2":
            name = self._view.input_item_name()
            item = self._service.create_item(name)
            self._view.show_success(f"아이템 등록 완료: {item.item_id}")
        else:
            self._view.show_error("존재하지 않는 메뉴입니다.")
        return None

    def run(self) -> None:
        while True:
            self._view.show_menu()
            choice = self._view.input_menu_choice()
            if self.handle_menu(choice) is True:
                print("종료합니다.")
                break
